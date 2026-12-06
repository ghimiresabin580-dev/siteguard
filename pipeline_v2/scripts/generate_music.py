"""Phase 6: original, procedurally synthesized documentary score -> bg_music.wav (video_1, 246.49 s)

Same engine as the previous edit (edit_pipeline/generate_music.py) so the series sounds
consistent, re-voiced for this film: D minor, Dm9 - Bbmaj7 - F/A - Csus2, 66 BPM, resolving to
Fmaj9; intensity follows the nine scenes; pulse/shaker enter with the Cross Exchange section.

Everything is generated from scratch with numpy (no samples, no third-party audio), so it
is royalty-safe by construction.

Musical design
  * 68 BPM, D major / B minor, progression  Bm9 - Gmaj7 - D/F# - Asus2  (4 bars, loops)
  * Warm additive "felt piano" (inharmonic partials, per-partial decay, soft hammer)
  * Detuned sine/triangle pads with slow swells, a soft sub bass on chord roots
  * Minimal percussion: band-passed shaker on off-beats + a felt "pulse" (enter at ~26 s)
  * Stereo convolution reverb (decorrelated exponential-noise IRs, ~2.8 s)
  * Arc: sparse intro -> gentle lift from the "Currency Conversion" idea (26 s) ->
    slightly brighter Currency Peg / trade section (60 s) -> resolve on D major at the end
  * 2 s fade-in, 3 s fade-out, exact length = narration length
"""
import numpy as np
from config import AUDIO, ROOT, SR, DURATION, run, probe_duration

rng = np.random.default_rng(1993)          # deterministic render
BPM = 66
TRANSPOSE = 3            # B minor -> D minor
BEAT = 60 / BPM
BAR = 4 * BEAT


def midi_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# chord voicings (MIDI). B2=47, G2=43, F#2=42, A2=45
PROG = [
    {"root": 35, "pad": [47, 54, 57, 61, 62], "arp": [59, 62, 66, 69, 73]},   # Bm9 (B D F# A C#)
    {"root": 31, "pad": [43, 50, 54, 59, 62], "arp": [55, 59, 62, 66, 71]},   # Gmaj7
    {"root": 30, "pad": [42, 50, 54, 57, 62], "arp": [54, 57, 62, 66, 69]},   # D/F#
    {"root": 33, "pad": [45, 52, 57, 59, 64], "arp": [57, 59, 64, 69, 71]},   # Asus2
]
FINAL = {"root": 26, "pad": [38, 50, 54, 57, 61, 64], "arp": [62, 66, 69, 73, 76]}  # Dmaj9
PROG = [{k: (v + TRANSPOSE if isinstance(v, int) else [m + TRANSPOSE for m in v]) for k, v in c.items()} for c in PROG]
FINAL = {k: (v + TRANSPOSE if isinstance(v, int) else [m + TRANSPOSE for m in v]) for k, v in FINAL.items()}   # Fmaj9


def env_adsr(n, a, d, s, r, sr=SR):
    a_n, d_n, r_n = int(a * sr), int(d * sr), int(r * sr)
    s_n = max(0, n - a_n - d_n - r_n)
    e = np.concatenate([np.linspace(0, 1, max(a_n, 1)) ** 2,
                        np.linspace(1, s, max(d_n, 1)),
                        np.full(s_n, s),
                        np.linspace(s, 0, max(r_n, 1)) ** 1.5])
    return e[:n] if len(e) >= n else np.pad(e, (0, n - len(e)))


def piano_note(freq, dur, vel):
    n = int((dur + 2.5) * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    B = 0.00035                                  # string inharmonicity
    for k in range(1, 10):
        fk = freq * k * np.sqrt(1 + B * k * k)
        if fk > 12000:
            break
        amp = (1.0 / k ** 1.6) * (1.0 if k > 1 else 1.15)
        decay = 0.9 + 0.55 * k                   # higher partials die faster
        out += amp * np.exp(-decay * t / (1.6 if freq < 300 else 1.0)) * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28))
    # felt hammer: very short low-passed noise burst
    hn = int(0.012 * SR)
    noise = rng.normal(0, 1, hn) * np.linspace(1, 0, hn) ** 2
    noise = np.convolve(noise, np.ones(12) / 12, mode="same")
    out[:hn] += 0.08 * noise
    att = np.minimum(1, t / 0.004)
    rel_start = int(dur * SR)
    rel = np.ones(n)
    rel[rel_start:] = np.exp(-np.arange(n - rel_start) / (0.35 * SR))
    return out * att * rel * vel


def pad_voice(freq, n, bright):
    t = np.arange(n) / SR
    out = np.zeros(n)
    for det in (-0.07, 0.0, 0.065):              # ~ +/-6 cents chorus
        f = freq * 2 ** (det / 12)
        lfo = 1 + 0.002 * np.sin(2 * np.pi * rng.uniform(0.08, 0.16) * t + rng.uniform(0, 6.28))
        ph = 2 * np.pi * np.cumsum(f * lfo) / SR
        out += np.sin(ph) + bright * 0.18 * np.sin(2 * ph) + bright * 0.06 * np.sin(3 * ph)
    return out / 3


def fft_bandpass(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    mask = np.clip((f - lo) / (0.3 * lo), 0, 1) * np.clip((hi - f) / (0.3 * hi), 0, 1)
    return np.fft.irfft(X * mask, len(x))


def fft_lowpass(x, fc):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    mask = 1 / (1 + (f / fc) ** 4)
    return np.fft.irfft(X * mask, len(x))


def reverb(stereo, seconds=2.8, wet=0.32):
    n_ir = int(seconds * SR)
    t = np.arange(n_ir) / SR
    out = np.zeros_like(stereo)
    L = stereo.shape[1] + n_ir
    nfft = 1 << (L - 1).bit_length()
    for ch in range(2):
        ir = rng.normal(0, 1, n_ir) * np.exp(-6.9 * t / seconds)
        ir = fft_lowpass(ir, 5500)
        ir[: int(0.018 * SR)] = 0                  # pre-delay
        ir /= np.sqrt(np.sum(ir ** 2))
        y = np.fft.irfft(np.fft.rfft(stereo[ch], nfft) * np.fft.rfft(ir, nfft), nfft)[: stereo.shape[1]]
        out[ch] = y
    return (1 - wet) * stereo + wet * out * 1.8


def intensity(t):
    """Global arrangement curve (0..1) following the nine scenes."""
    return np.interp(t, [0, 13, 27, 49, 61, 102, 123, 172, 176, 236, 246.5],
                     [0.5, 0.58, 0.7, 0.78, 0.84, 0.82, 0.9, 0.92, 0.8, 0.86, 0.7])


def main():
    dur = DURATION
    AUDIO.mkdir(exist_ok=True)
    N = int(dur * SR)
    L = np.zeros((2, N + SR * 4))
    n_bars = int(np.ceil(dur / BAR))

    pad_bus = np.zeros(N + SR * 4)
    bass_bus = np.zeros(N + SR * 4)
    pno = np.zeros((2, N + SR * 4))
    perc = np.zeros(N + SR * 4)

    for b in range(n_bars):
        t0 = b * BAR
        is_last = b == n_bars - 1 or t0 + BAR > dur - 2.5
        ch = FINAL if is_last else PROG[b % 4]
        i0 = int(t0 * SR)
        lvl = float(intensity(t0))
        # ---- pad: chord held for the bar with long overlap
        n = int((BAR + 2.0) * SR)
        e = env_adsr(n, 1.4, 0.8, 0.85, 2.0)
        for m in ch["pad"]:
            pad_bus[i0:i0 + n] += pad_voice(midi_hz(m), n, bright=lvl) * e * 0.11
        # ---- sub bass on root (soft, sustained)
        nb = int((BAR + 0.8) * SR)
        tb = np.arange(nb) / SR
        bass_bus[i0:i0 + nb] += (np.sin(2 * np.pi * midi_hz(ch["root"] + 12) * tb) * env_adsr(nb, 0.25, 0.6, 0.7, 0.8)
                                 * 0.16 * lvl)
        # ---- piano: sparse broken chord; denser after the intro
        pattern = [0, 1.5, 2, 3] if t0 < 27 else [0, 1, 1.5, 2, 3, 3.5]
        if is_last:
            pattern = [0, 0.5, 1.0, 1.5]
        for k, beat in enumerate(pattern):
            note = ch["arp"][(k * 2 + b) % len(ch["arp"])]
            if beat == 0:
                note = ch["arp"][0] - 12 if b % 2 == 0 else ch["arp"][0]
            vel = 0.30 * rng.uniform(0.75, 1.0) * (1.1 if beat == 0 else 0.85) * (0.8 + 0.3 * lvl)
            nd = piano_note(midi_hz(note), BEAT * 1.6, vel)
            j = int((t0 + beat * BEAT + rng.uniform(-0.008, 0.008)) * SR)
            if j >= N:
                continue
            pan = rng.uniform(-0.35, 0.35)
            seg = nd[: max(0, min(len(nd), pno.shape[1] - j))]
            pno[0, j:j + len(seg)] += seg * np.sqrt(0.5 - pan / 2) * 1.4
            pno[1, j:j + len(seg)] += seg * np.sqrt(0.5 + pan / 2) * 1.4
        # ---- melodic answer phrase every 4th bar (simple, low-key motif)
        if b % 4 == 3 and 8 < t0 < dur - 6:
            for k, (beat, off) in enumerate([(2.0, 4), (2.5, 3), (3.0, 1)]):
                note = ch["arp"][off]
                nd = piano_note(midi_hz(note + 12), BEAT * 1.2, 0.16)
                j = int((t0 + beat * BEAT) * SR)
                seg = nd[: max(0, min(len(nd), pno.shape[1] - j))]
                pno[0, j:j + len(seg)] += seg * 0.8
                pno[1, j:j + len(seg)] += seg * 1.0
        # ---- minimal percussion from ~26 s: off-beat shaker + felt pulse on 1
        if 27 <= t0 < dur - 6:
            for beat in (0.5, 1.5, 2.5, 3.5):
                ns = int(0.09 * SR)
                sh = rng.normal(0, 1, ns) * np.exp(-np.arange(ns) / (0.018 * SR))
                j = int((t0 + beat * BEAT) * SR)
                perc[j:j + ns] += sh * 0.045 * rng.uniform(0.7, 1.0)
            npul = int(0.35 * SR)
            tp = np.arange(npul) / SR
            pulse = np.sin(2 * np.pi * (70 * np.exp(-tp * 9) + 45) * tp) * np.exp(-tp * 11)
            bass_bus[i0:i0 + npul] += pulse * 0.10

    pad_bus = fft_lowpass(pad_bus, 2600)
    perc = fft_bandpass(perc, 3500, 11000)

    mix = np.zeros_like(L)
    # pads slightly wide via tiny inter-channel delay
    d = int(0.011 * SR)
    mix[0] += pad_bus
    mix[1, d:] += pad_bus[:-d]
    mix += bass_bus[None, :]
    mix += pno
    mix[0] += perc * 0.8
    mix[1] += perc * 1.0
    mix = reverb(mix)
    mix = mix[:, :N]

    # fades
    t = np.arange(N) / SR
    fade = np.clip(t / 2.0, 0, 1) ** 2 * np.clip((dur - t) / 3.0, 0, 1) ** 1.5
    mix *= fade
    mix /= np.max(np.abs(mix)) + 1e-9
    mix *= 10 ** (-3 / 20)

    raw = AUDIO / "bg_music_raw.f32"
    mix.T.astype(np.float32).tofile(raw)
    out = ROOT / "bg_music.wav"
    # normalize the music stem itself to -20 LUFS (mix stage sets the bed level)
    run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(raw),
         "-af", "loudnorm=I=-20:TP=-3:LRA=11:linear=true", "-ar", str(SR), "-c:a", "pcm_s24le", str(out)])
    raw.unlink()
    print(out, f"{probe_duration(out):.3f}s")


if __name__ == "__main__":
    main()
