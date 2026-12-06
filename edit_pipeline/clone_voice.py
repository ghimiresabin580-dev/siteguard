"""Voice cloning: speak any Nepali script in the narrator's own voice.

Run with the F5-TTS virtualenv (PyTorch lives there, not in the main pipeline):
  /opt/f5venv/bin/python clone_voice.py --script voice_clone/scripts/my_video.txt --out voice_clone/out/my_video
  /opt/f5venv/bin/python clone_voice.py --test          # synthesize test lines + similarity check

Model: multilingual-tts/F5-TTS-OpenBible-Nepali (zero-shot F5-TTS trained on Nepali, CC-BY-SA-4.0).
Zero-shot: no training on your voice is needed; the model imitates the reference clip.

Reference: an 8.3 s, pure-Nepali stretch of the cleaned narration (transcript segments 20-21) with
its exact transcript; pure Devanagari because the model's vocabulary is Devanagari-only.

Outputs in --out:
  voiceover.wav        48 kHz mono, run through the same voice chain as voice_clean.wav (-16 LUFS)
  transcript.json      per-sentence start/end (exact, from synthesis) - feeds build_timeline-style timing
  sentences/NN.wav     raw 24 kHz takes, one per sentence (re-generate a single bad take with --only NN)
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
VC = ROOT / "voice_clone"
REPO = "multilingual-tts/F5-TTS-OpenBible-Nepali"
CACHE = Path.home() / ".cache" / "f5-nepali"
SR = 24000
REF_SEGMENTS = (20, 21)
PAUSE_SENT = 0.42      # pause after । / ?
PAUSE_COMMA = 0.0      # commas are left to the model's own prosody
SPEED = 0.87           # model reads ~15% faster than the narrator (12.2 vs ~14 chars/s measured)
MAX_SHIFT_ST = 3.0     # pitch correction limit, semitones

# English loanwords common in Nepali explainers -> Devanagari (model vocab has no Latin letters)
TRANSLIT = {
    "exchange": "एक्सचेन्ज", "rate": "रेट", "currency": "करेन्सी", "conversion": "कन्भर्सन",
    "peg": "पेग", "remittance": "रेमिट्यान्स", "gadget": "ग्याजेट", "gadgets": "ग्याजेटहरू",
    "economics": "इकोनोमिक्स", "economy": "इकोनोमी", "dollar": "डलर", "euro": "युरो", "bank": "बैंक",
    "market": "मार्केट", "online": "अनलाइन", "mobile": "मोबाइल", "video": "भिडियो", "inflation": "इन्फ्लेसन",
    "gdp": "जीडीपी", "import": "इम्पोर्ट", "export": "एक्सपोर्ट", "trade": "ट्रेड", "rs": "रुपैयाँ",
}
ONES = ["शून्य", "एक", "दुई", "तीन", "चार", "पाँच", "छ", "सात", "आठ", "नौ", "दश", "एघार", "बाह्र", "तेह्र", "चौध",
        "पन्ध्र", "सोह्र", "सत्र", "अठार", "उन्नाइस", "बीस", "एक्काइस", "बाइस", "तेइस", "चौबीस", "पच्चीस", "छब्बीस",
        "सत्ताइस", "अठ्ठाइस", "उनन्तीस", "तीस", "एकतीस", "बत्तीस", "तेत्तीस", "चौंतीस", "पैंतीस", "छत्तीस", "सैंतीस",
        "अठतीस", "उनन्चालीस", "चालीस", "एकचालीस", "बयालीस", "त्रिचालीस", "चवालीस", "पैंतालीस", "छयालीस",
        "सच्चालीस", "अठचालीस", "उनन्चास", "पचास", "एकाउन्न", "बाउन्न", "त्रिपन्न", "चउन्न", "पचपन्न", "छपन्न",
        "सन्ताउन्न", "अन्ठाउन्न", "उनन्साठी", "साठी", "एकसट्ठी", "बयसट्ठी", "त्रिसट्ठी", "चौंसट्ठी", "पैंसट्ठी",
        "छयसट्ठी", "सतसट्ठी", "अठसट्ठी", "उनन्सत्तरी", "सत्तरी", "एकहत्तर", "बहत्तर", "त्रिहत्तर", "चौहत्तर",
        "पचहत्तर", "छयहत्तर", "सतहत्तर", "अठहत्तर", "उनासी", "असी", "एकासी", "बयासी", "त्रियासी", "चौरासी",
        "पचासी", "छयासी", "सतासी", "अठासी", "उनान्नब्बे", "नब्बे", "एकान्नब्बे", "बयान्नब्बे", "त्रियान्नब्बे",
        "चौरान्नब्बे", "पन्चानब्बे", "छयान्नब्बे", "सन्तान्नब्बे", "अन्ठान्नब्बे", "उनान्सय"]
DEVA_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def num_words(n):
    """Integer -> Nepali words (Indian grouping: हजार, लाख, करोड)."""
    if n < 100:
        return ONES[n]
    parts = []
    for div, name in ((10 ** 7, "करोड"), (10 ** 5, "लाख"), (1000, "हजार"), (100, "सय")):
        if n >= div:
            parts.append(f"{num_words(n // div)} {name}")
            n %= div
    if n:
        parts.append(ONES[n])
    return " ".join(parts)


def normalize(text, vocab, warn):
    t = text.translate(DEVA_DIGITS).replace("₹", " भारु ").replace("%", " प्रतिशत")

    def dec(m):                      # 1.60 -> एक दशमलव छ शून्य
        a, b = m.group(1), m.group(2)
        return f"{num_words(int(a))} दशमलव " + " ".join(ONES[int(d)] for d in b)
    t = re.sub(r"(\d+)\.(\d+)", dec, t)
    t = re.sub(r"\d[\d,]*", lambda m: num_words(int(m.group(0).replace(",", ""))), t)

    def lat(m):
        w = m.group(0)
        if w.lower() in TRANSLIT:
            return TRANSLIT[w.lower()]
        warn.append(w)
        return w
    t = re.sub(r"[A-Za-z]+", lat, t)
    t = re.sub(r"\s+", " ", t).strip()
    unknown = sorted({c for c in t if c not in vocab and not c.isspace()})
    if unknown:
        warn.append("unsupported characters removed: " + "".join(unknown))
        t = "".join(c for c in t if c in vocab or c.isspace())
    return t


def split_sentences(text):
    parts = re.split(r"(?<=[।?!])\s+|\n+", text.strip())
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        # keep each generation chunk short enough for the model (~20 s max)
        while len(p) > 220:
            cut = p.rfind(",", 0, 220)
            cut = cut if cut > 60 else p.rfind(" ", 0, 220)
            out.append(p[:cut + 1].strip()); p = p[cut + 1:].strip()
        out.append(p)
    return out


def ffmpeg_read(path, sr=SR):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def ffmpeg_write(path, x, sr=SR, af=None, codec="pcm_s16le", out_sr=None):
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-"]
    if af:
        cmd += ["-af", af]
    if out_sr:
        cmd += ["-ar", str(out_sr)]
    subprocess.run(cmd + ["-c:a", codec, str(path)], input=np.asarray(x, np.float32).tobytes(), check=True)


def build_reference():
    tr = json.loads((ROOT / "transcript.json").read_text(encoding="utf-8"))
    segs = [s for s in tr["segments"] if s["id"] in REF_SEGMENTS]
    a, b = segs[0]["start"] - 0.08, segs[-1]["end"] + 0.15
    x = ffmpeg_read(ROOT / "voice_clean.wav")[int(a * SR):int(b * SR)]
    n = int(0.01 * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    ref_wav = VC / "reference_f5.wav"
    ffmpeg_write(ref_wav, x)
    ref_text = " ".join(s["text"] for s in segs)
    (VC / "reference_f5.txt").write_text(ref_text + "\n", encoding="utf-8")
    return ref_wav, ref_text


class Cloner:
    def __init__(self, nfe=32):
        import torch
        from huggingface_hub import hf_hub_download
        from omegaconf import OmegaConf
        from hydra.utils import get_class
        from f5_tts.infer.utils_infer import load_model, load_vocoder
        torch.set_num_threads(max(1, torch.get_num_threads()))
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        vocab = hf_hub_download(REPO, "vocab.txt")
        cfg = OmegaConf.load(hf_hub_download(REPO, "F5-TTS_OpenBible_Nepali.yaml"))
        ckpt = self._slim_checkpoint(hf_hub_download(REPO, "model_last.pt"))
        self.vocab = set(Path(vocab).read_text(encoding="utf-8").split("\n")) | {" "}
        self.vocoder = load_vocoder(vocoder_name="vocos", is_local=False, device=self.device)
        self.model = load_model(get_class(f"f5_tts.model.{cfg.model.backbone}"), cfg.model.arch, str(ckpt),
                                mel_spec_type="vocos", vocab_file=vocab, use_ema=True, device=self.device)
        self.nfe = nfe

    @staticmethod
    def _slim_checkpoint(full):
        """The published checkpoint is 5.4 GB (includes optimizer state); keep only EMA weights."""
        slim = CACHE / "model_ema.safetensors"
        if not slim.exists():
            import torch
            from safetensors.torch import save_file
            CACHE.mkdir(parents=True, exist_ok=True)
            sd = torch.load(full, map_location="cpu", weights_only=True)
            ema = sd.get("ema_model_state_dict", sd)
            save_file({k: v.contiguous() for k, v in ema.items() if hasattr(v, "contiguous")}, str(slim))
        return slim

    def say(self, ref_wav, ref_text, text, seed=1993, speed=SPEED):
        import torch
        from f5_tts.infer.utils_infer import infer_process, preprocess_ref_audio_text
        torch.manual_seed(seed)
        ra, rt = preprocess_ref_audio_text(str(ref_wav), ref_text)
        wav, sr, _ = infer_process(ra, rt, text, self.model, self.vocoder, mel_spec_type="vocos",
                                   nfe_step=self.nfe, speed=speed, device=self.device)
        assert sr == SR
        return np.asarray(wav, np.float32)


def median_f0(x):
    import librosa
    f0, _, _ = librosa.pyin(x, fmin=60, fmax=350, sr=SR, frame_length=1024)
    f0 = f0[~np.isnan(f0)]
    return float(np.median(f0)) if len(f0) else None


def match_pitch(x, target_f0):
    """The model renders the voice ~2 semitones low; shift each take to the narrator's median F0
    with formant preservation (timbre kept) via rubberband."""
    f = median_f0(x)
    if not f or not target_f0:
        return x, 0.0
    st = float(np.clip(12 * np.log2(target_f0 / f), -MAX_SHIFT_ST, MAX_SHIFT_ST))
    if abs(st) < 0.3:
        return x, st
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                          "-af", f"rubberband=pitch={2 ** (st / 12):.5f}:formant=preserved:pitchq=quality",
                          "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy(), st


def trim_silence(x, thr_db=-45):
    hop = int(0.01 * SR)
    n = len(x) // hop
    if n == 0:
        return x
    db = 20 * np.log10(np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    on = np.where(db > db.max() + thr_db)[0]
    if not len(on):
        return x
    a, b = max(0, on[0] - 3) * hop, min(len(x), (on[-1] + 6) * hop)
    return x[a:b]


def voice_chain():
    sys.path.insert(0, str(ROOT))
    from enhance_voice import CHAIN
    return CHAIN


def synthesize_script(cloner, script_path, out_dir, only=None):
    out_dir = Path(out_dir); (out_dir / "sentences").mkdir(parents=True, exist_ok=True)
    ref_wav, ref_text = build_reference()
    target_f0 = median_f0(ffmpeg_read(ref_wav))
    raw = Path(script_path).read_text(encoding="utf-8")
    sentences = split_sentences(raw)
    takes, meta, t = [], [], 0.0
    for i, s in enumerate(sentences, 1):
        warn = []
        norm = normalize(s, cloner.vocab, warn)
        f = out_dir / "sentences" / f"{i:02d}.wav"
        if only is None or i in only or not f.exists():
            x = trim_silence(cloner.say(ref_wav, ref_text, norm, speed=SPEED))
            x, st = match_pitch(x, target_f0)
            warn += [f"pitch {st:+.1f} st"] if abs(st) >= 0.3 else []
            ffmpeg_write(f, x)
        else:
            x = ffmpeg_read(f)
        pause = PAUSE_SENT if s.rstrip()[-1:] in "।?!" else 0.25
        meta.append({"id": i, "start": round(t, 3), "end": round(t + len(x) / SR, 3), "text": s,
                     "spoken_text": norm, "warnings": warn})
        print(f"{i:02d} {len(x) / SR:5.2f}s  {s[:70]}" + (f"   !! {warn}" if warn else ""), flush=True)
        takes += [x, np.zeros(int(pause * SR), np.float32)]
        t += len(x) / SR + pause
    full = np.concatenate(takes)
    # same gentle chain as the original narration, then static gain to -16 LUFS w/ peak limiter
    tmp = out_dir / "_raw.wav"
    ffmpeg_write(tmp, full, codec="pcm_f32le")
    sys.path.insert(0, str(ROOT))
    from enhance_voice import CHAIN, normalize_static
    chained = out_dir / "_chain.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", CHAIN, "-ar", "48000", "-c:a", "pcm_f32le",
                    str(chained)], check=True)
    m = normalize_static(chained, out_dir / "voiceover.wav", -16.0, -1.5)
    tmp.unlink(); chained.unlink()
    (out_dir / "transcript.json").write_text(json.dumps({
        "language": "ne", "voice": "cloned narrator voice (F5-TTS-OpenBible-Nepali, zero-shot)",
        "reference": {"audio": "voice_clone/reference_f5.wav", "text": ref_text},
        "duration_s": round(t, 3), "loudness": m, "segments": meta}, ensure_ascii=False, indent=2), encoding="utf-8")
    print("voiceover:", out_dir / "voiceover.wav", m)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", help="UTF-8 text file with the Nepali narration script")
    ap.add_argument("--out", help="output folder (default voice_clone/out/<script name>)")
    ap.add_argument("--only", help="comma list of sentence numbers to re-generate")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--nfe", type=int, default=32, help="diffusion steps (higher = cleaner, slower)")
    args = ap.parse_args()
    cloner = Cloner(nfe=args.nfe)
    if args.test:
        script = VC / "scripts" / "test_lines.txt"
        synthesize_script(cloner, script, VC / "out" / "test_lines")
        return
    if not args.script:
        sys.exit("--script is required (or --test)")
    out = args.out or VC / "out" / Path(args.script).stem
    only = {int(x) for x in args.only.split(",")} if args.only else None
    synthesize_script(cloner, args.script, out, only)


if __name__ == "__main__":
    main()
