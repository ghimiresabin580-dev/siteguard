# Cloned narrator voice

`clone_voice.py` reads any **Nepali script** aloud in the narrator's own voice. Use it to add a voiceover to a new video that has none.

## How to use it

```bash
# 1. Write the narration as UTF-8 Nepali text, one sentence per line or ending in ।
#    English words, digits, decimals, ₹ and % are converted to spoken Nepali automatically
#    (100 -> एक सय, 1.60 -> एक दशमलव छ शून्य, Remittance -> रेमिट्यान्स).
nano voice_clone/scripts/my_video.txt

# 2. Synthesize
/opt/f5venv/bin/python clone_voice.py --script voice_clone/scripts/my_video.txt

# 3. Re-take any sentence that sounds wrong (other takes are reused)
/opt/f5venv/bin/python clone_voice.py --script voice_clone/scripts/my_video.txt --only 3,7
```

The output goes to `voice_clone/out/my_video/`:
- `voiceover.wav` — 48 kHz mono at -16 LUFS. It has been through the same voice chain as `voice_clean.wav`, so it can replace `voice_clean.wav` as the input to `mix_audio.py`.
- `transcript.json` — exact start and end times for each sentence, ready for `build_timeline.py`-style scene timing. These times come from the synthesis itself, so they are not estimates.
- `sentences/NN.wav` — the individual takes.

## How it works

- **Model:** [F5-TTS-OpenBible-Nepali](https://huggingface.co/multilingual-tts/F5-TTS-OpenBible-Nepali), a zero-shot flow-matching TTS. Your voice comes from a reference clip, so there's no training step. Audio is decoded by the [Vocos](https://huggingface.co/charactr/vocos-mel-24khz) vocoder at 24 kHz.
- **Reference:** `reference_f5.wav` and `reference_f5.txt`. This is 8.3 s of pure-Nepali narration (transcript segments 20–21) with its exact transcript.
- **Matching your delivery:** the model reads about 15% faster and about 2–3 semitones lower than you. Each take is generated at `SPEED = 0.87`, then pitch-shifted to your median pitch (172 Hz) with formant preservation using rubberband. The test lines measured 161–175 Hz with MFCC timbre similarity 0.95–0.97 to your real voice; two different stretches of your real narration score 0.976.
- **Hardware:** it runs on CPU, with no GPU needed. Expect roughly 1–3× real time per sentence.
- **Setup** (one time per container):
  ```bash
  python3 -m venv /opt/f5venv && /opt/f5venv/bin/pip install -U pip setuptools wheel && /opt/f5venv/bin/pip install f5-tts
  ```
  The model weights download from huggingface.co on first run. The environment must allow huggingface.co and its CDN hosts.

## License and ethics

- The model weights are **CC-BY-SA-4.0** (multilingual-tts, trained on the Open.Bible Nepali corpus). Credit the model when you publish audio made with it, for example: *"Voice synthesized with F5-TTS-OpenBible-Nepali (CC-BY-SA-4.0)."*
- Only clone a voice you own or have permission to use. This clone is of the video owner's own narration.
