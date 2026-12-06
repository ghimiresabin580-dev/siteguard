"""Stage 6: duck the music under the narration and master -> final_audio.wav

  music bus : highpass 45 Hz, -3 dB @ 3 kHz "voice pocket", gain G (auto-calibrated)
  ducking   : sidechaincompress keyed by the cleaned voice (ratio 2.5, thr 0.04, 60 ms attack,
              700 ms release -> the bed swells back naturally in narration pauses)
  master    : voice + ducked bed, static gain to -15 LUFS, peak limiter, <= -1.5 dBTP

G is solved so the bed sits at ~-24 LUFS *while the narrator speaks* (measured on the
VAD speech regions of the final mix, not guessed).
"""
import re
import subprocess
import numpy as np
from config import AUDIO, ROOT, DATA, SR, FINAL_LUFS, TRUE_PEAK, run, load_json, save_json

BED_TARGET_SPEECH = -24.0


def lufs_of_array(x):
    """Integrated loudness of a float32 stereo array via ffmpeg ebur128."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       input=x.astype(np.float32).T.tobytes(), capture_output=True)
    log = p.stderr.decode()
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])


def read_stereo(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).T


def build(music_gain_db, out_mix, out_bed):
    fc = (f"[1:a]highpass=f=45:poles=2,equalizer=f=3000:t=q:w=1.2:g=-3,volume={music_gain_db:.2f}dB[m];"
          f"[0:a]aformat=channel_layouts=stereo,asplit=2[v][sc];"
          f"[m][sc]sidechaincompress=threshold=0.04:ratio=2.5:attack=60:release=700:knee=6:"
          f"detection=rms:link=average[md];"
          f"[md]asplit=2[md1][md2];"
          f"[v][md1]amix=inputs=2:normalize=0:duration=first[mix]")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / "voice_clean.wav"), "-i", str(ROOT / "bg_music.wav"),
         "-filter_complex", fc, "-map", "[mix]", "-c:a", "pcm_f32le", "-ar", str(SR), str(out_mix),
         "-map", "[md2]", "-c:a", "pcm_f32le", "-ar", str(SR), str(out_bed)])


def master(src, dst, target, tp):
    gain = 0.0
    for _ in range(3):
        af = f"volume={gain:.2f}dB,alimiter=limit={10 ** ((tp - 0.6) / 20):.4f}:attack=3:release=80:level=false"
        run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", af, "-ar", str(SR), "-c:a", "pcm_s24le", str(dst)])
        log = run(["ffmpeg", "-hide_banner", "-i", str(dst), "-af", "ebur128=peak=true", "-f", "null", "-"], capture=True)
        I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
        if abs(I - target) < 0.15:
            break
        gain += target - I
    return gain


def regions_mask(n, regions, pad=0.0):
    m = np.zeros(n, bool)
    for a, b in regions:
        m[int(max(0, a - pad) * SR):int((b + pad) * SR)] = True
    return m


def main():
    regions = load_json(DATA / "vad_regions.json")
    tmp_mix, tmp_bed = AUDIO / "_mix.wav", AUDIO / "_bed.wav"
    out = ROOT / "final_audio.wav"
    g = 2.0
    for it in range(3):
        build(g, tmp_mix, tmp_bed)
        master_gain = master(tmp_mix, out, FINAL_LUFS, TRUE_PEAK)
        bed = read_stereo(tmp_bed) * 10 ** (master_gain / 20)
        speech = regions_mask(bed.shape[1], regions)
        bed_speech, _ = lufs_of_array(bed[:, speech])
        print(f"iter {it}: music gain {g:+.2f} dB, master gain {master_gain:+.2f} dB, bed during speech {bed_speech:.1f} LUFS")
        if abs(bed_speech - BED_TARGET_SPEECH) < 0.5:
            break
        g += BED_TARGET_SPEECH - bed_speech

    # final report numbers
    mix = read_stereo(out)
    speech = regions_mask(mix.shape[1], regions)
    pauses = ~regions_mask(mix.shape[1], regions, pad=0.15)
    pauses[: int(2.0 * SR)] = False                      # exclude fade-in
    bed = read_stereo(tmp_bed) * 10 ** (master_gain / 20)
    n = min(bed.shape[1], mix.shape[1])
    bed, mix, speech, pauses = bed[:, :n], mix[:, :n], speech[:n], pauses[:n]
    log = run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"], capture=True)
    stats = {
        "final_integrated_lufs": float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1]),
        "final_true_peak_dbtp": float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1]),
        "final_lra_lu": float(re.findall(r"LRA:\s+(-?[\d.]+) LU", log)[-1]),
        "music_gain_db": round(g, 2),
        "master_gain_db": round(master_gain, 2),
        "bed_lufs_during_speech": round(lufs_of_array(bed[:, speech])[0], 1),
        "bed_lufs_during_pauses": round(lufs_of_array(bed[:, pauses])[0], 1) if pauses.sum() > SR else None,
        "sample_peak_dbfs": round(float(20 * np.log10(np.max(np.abs(mix)) + 1e-12)), 2),
    }
    save_json(DATA / "mix_stats.json", stats)
    tmp_mix.unlink(); tmp_bed.unlink()
    print(stats)


if __name__ == "__main__":
    main()
