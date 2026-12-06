"""Stage 3: gentle broadcast voice chain -> voice_clean.wav

Chain (all FFmpeg, deliberately conservative so the voice stays natural):
  1. highpass 90 Hz (2-pole x2)   - removes the sub-80 Hz rumble visible in the spectrogram
  2. afftdn nr=8 nf=-58           - light spectral denoise; measured gap floor is -57..-68 dB RMS
  3. EQ: -2 dB @ 250 Hz (mud), +2.5 dB @ 3.2 kHz wide (intelligibility), +1.5 dB shelf @ 9 kHz (air)
  4. deesser                       - tames sibilance that the presence lift can expose
  5. acompressor 2.5:1 @ -21 dB    - subtle levelling (slow-ish attack keeps consonant transients)
  6. static gain to -16 LUFS + fast transparent peak limiter (< -1.5 dBTP); no AGC, so no pumping
"""
import re
from config import AUDIO, ROOT, VOICE_LUFS, TRUE_PEAK, SR, run

CHAIN = ",".join([
    "highpass=f=90:poles=2", "highpass=f=90:poles=2",
    "afftdn=nr=8:nf=-58:tn=1",
    "equalizer=f=250:t=q:w=1.0:g=-2",
    "equalizer=f=3200:t=q:w=0.9:g=2.5",
    "highshelf=f=9000:g=1.5",
    "deesser=i=0.35:m=0.5:f=0.5:s=o",
    "acompressor=threshold=-21dB:ratio=2.5:attack=12:release=180:knee=4:makeup=1.5",
])


def measure(path):
    log = run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
              capture=True)
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])
    lra = float(re.findall(r"LRA:\s+(-?[\d.]+) LU", log)[-1])
    return {"I": I, "TP": tp, "LRA": lra}


def normalize_static(src, dst, target, tp):
    """Static gain + transparent peak limiter (no AGC pumping). Two iterations to land on target."""
    gain = target - measure(src)["I"]
    for _ in range(2):
        af = (f"volume={gain:.2f}dB,alimiter=limit={10 ** ((tp - 0.6) / 20):.4f}:attack=3:release=60:"
              f"level=false,aresample={SR}")
        run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", af, "-c:a", "pcm_s24le", str(dst)])
        m = measure(dst)
        gain += target - m["I"]
    return m


def main():
    raw = AUDIO / "voice_raw.wav"
    stage = AUDIO / "voice_chain.wav"
    out = ROOT / "voice_clean.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", CHAIN, "-c:a", "pcm_f32le", str(stage)])
    print("chain:", CHAIN)
    print("raw      :", measure(raw))
    print("chain out:", measure(stage))
    print("final    :", normalize_static(stage, out, VOICE_LUFS, TRUE_PEAK))


if __name__ == "__main__":
    main()
