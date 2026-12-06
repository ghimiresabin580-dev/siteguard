"""Phase 5-6: voice master -> voice_clean.wav, then music ducking + mastering -> final_audio.wav

Voice chain (light, the cloned voice is already clean - no denoiser, which would only add
artefacts to synthetic speech):
  highpass 90 Hz, -1.5 dB @ 250 Hz, +2 dB @ 3.2 kHz presence, gentle de-esser,
  2:1 compressor @ -22 dB, static gain to -16 LUFS + transparent peak limiter.

Mix: music bus highpass 45 Hz, -3 dB @ 3 kHz voice pocket, sidechain-ducked by the voice
(ratio 2.5, 60 ms attack, 700 ms release -> the bed recovers in the natural pauses). The music
gain is solved so the bed sits at ~-24 LUFS while the narrator speaks (measured on the real
speech regions from voice_alignment.json). Master: static gain to -15 LUFS, limiter, <= -1.5 dBTP.
"""
import re
import subprocess

import numpy as np

from config import AUDIO, ROOT, DATA, SR, VOICE_LUFS, FINAL_LUFS, TRUE_PEAK, run, load_json, save_json

CHAIN = ",".join([
    "highpass=f=90:poles=2",
    "equalizer=f=250:t=q:w=1.0:g=-1.5",
    "equalizer=f=3200:t=q:w=0.9:g=2",
    "deesser=i=0.25:m=0.5:f=0.5:s=o",
    "acompressor=threshold=-22dB:ratio=2:attack=15:release=200:knee=4:makeup=1",
])
BED_TARGET_SPEECH = -24.0


def measure(path):
    log = run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture=True)
    return {"I": float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1]),
            "TP": float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1]),
            "LRA": float(re.findall(r"LRA:\s+(-?[\d.]+) LU", log)[-1])}


def normalize_static(src, dst, target, tp):
    gain = target - measure(src)["I"]
    for _ in range(2):
        af = f"volume={gain:.2f}dB,alimiter=limit={10 ** ((tp - 0.6) / 20):.4f}:attack=3:release=60:level=false,aresample={SR}"
        run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", af, "-c:a", "pcm_s24le", str(dst)])
        m = measure(dst)
        gain += target - m["I"]
    return m


def lufs_of_array(x):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-af", "ebur128=peak=true", "-f", "null", "-"], input=x.astype(np.float32).T.tobytes(), capture_output=True)
    log = p.stderr.decode()
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])


def read_stereo(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).T


def build(music_gain_db, out_mix, out_bed):
    fc = (f"[1:a]highpass=f=45:poles=2,equalizer=f=3000:t=q:w=1.2:g=-3,volume={music_gain_db:.2f}dB[m];"
          f"[0:a]aformat=channel_layouts=stereo,asplit=2[v][sc];"
          f"[m][sc]sidechaincompress=threshold=0.04:ratio=2.5:attack=60:release=700:knee=6:detection=rms:link=average[md];"
          f"[md]asplit=2[md1][md2];[v][md1]amix=inputs=2:normalize=0:duration=longest[mix]")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / "voice_clean.wav"), "-i", str(ROOT / "bg_music.wav"),
         "-filter_complex", fc, "-map", "[mix]", "-c:a", "pcm_f32le", "-ar", str(SR), str(out_mix),
         "-map", "[md2]", "-c:a", "pcm_f32le", "-ar", str(SR), str(out_bed)])


def master(src, dst, target, tp):
    gain = 0.0
    for _ in range(3):
        af = f"volume={gain:.2f}dB,alimiter=limit={10 ** ((tp - 0.6) / 20):.4f}:attack=3:release=80:level=false"
        run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", af, "-ar", str(SR), "-c:a", "pcm_s24le", str(dst)])
        I = measure(dst)["I"]
        if abs(I - target) < 0.15:
            break
        gain += target - I
    return gain


def mask(n, regions, pad=0.0):
    m = np.zeros(n, bool)
    for a, b in regions:
        m[int(max(0, a - pad) * SR):int((b + pad) * SR)] = True
    return m


def main():
    AUDIO.mkdir(exist_ok=True)
    stage = AUDIO / "voice_chain.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / "voice_master.wav"), "-af", CHAIN, "-c:a", "pcm_f32le", str(stage)])
    vm = measure(ROOT / "voice_master.wav")
    vc = normalize_static(stage, ROOT / "voice_clean.wav", VOICE_LUFS, TRUE_PEAK)
    print("voice master:", vm, "-> voice_clean:", vc)
    regions = [(r["actual_start"], r["actual_end"]) for r in load_json(ROOT / "voice_alignment.json")["segments"]]
    tmp_mix, tmp_bed = AUDIO / "_mix.wav", AUDIO / "_bed.wav"
    out = ROOT / "final_audio.wav"
    g = 0.0
    for it in range(4):
        build(g, tmp_mix, tmp_bed)
        mg = master(tmp_mix, out, FINAL_LUFS, TRUE_PEAK)
        bed = read_stereo(tmp_bed) * 10 ** (mg / 20)
        bs = lufs_of_array(bed[:, mask(bed.shape[1], regions)])
        print(f"iter {it}: music gain {g:+.2f} dB, master gain {mg:+.2f} dB, bed under speech {bs:.1f} LUFS")
        if abs(bs - BED_TARGET_SPEECH) < 0.5:
            break
        g += BED_TARGET_SPEECH - bs
    mix = read_stereo(out)
    n = min(mix.shape[1], bed.shape[1])
    mix, bed = mix[:, :n], bed[:, :n]
    speech = mask(n, regions)
    pauses = ~mask(n, regions, 0.15)
    pauses[:int(2 * SR)] = False
    m = measure(out)
    stats = {"voice_master": vm, "voice_clean": vc, "voice_chain": CHAIN,
             "final_integrated_lufs": m["I"], "final_true_peak_dbtp": m["TP"], "final_lra_lu": m["LRA"],
             "music_gain_db": round(g, 2), "master_gain_db": round(mg, 2),
             "bed_lufs_during_speech": round(lufs_of_array(bed[:, speech]), 1),
             "bed_lufs_during_pauses": round(lufs_of_array(bed[:, pauses]), 1) if pauses.sum() > SR else None,
             "sample_peak_dbfs": round(float(20 * np.log10(np.max(np.abs(mix)) + 1e-12)), 2),
             "duration_s": round(n / SR, 3)}
    save_json(DATA / "mix_stats.json", stats)
    tmp_mix.unlink(); tmp_bed.unlink(); stage.unlink()
    print(stats)


if __name__ == "__main__":
    main()
