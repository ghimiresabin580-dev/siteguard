# Quality report — final_edited_video.mp4

All numbers below were measured from the delivered MP4 by `validate_output.py`.

## Automated checks

| Check | Result |
|---|---|
| H.264 video | PASS |
| AAC audio | PASS |
| original aspect ratio (848:478) | PASS |
| original frame rate (30 fps) | PASS |
| no black frames | PASS |
| no frozen picture > 4 s | PASS |
| decodes without errors | PASS |
| full narration length kept (±0.05 s) | PASS |
| A/V streams aligned (±0.05 s) | PASS |
| integrated loudness -16..-14 LUFS | PASS |
| true peak <= -1 dBTP | PASS |
| no audio gaps > 1.5 s | PASS |
| music bed -26..-22 LUFS under speech | PASS |

## Delivery format

- Container: MP4 · duration 104.567 s
- Video: H264 (High), 1696×956 (original 848×478 at 2×), 30 fps, yuv420p, 3137 frames, ~2065 kb/s (CRF 16)
- Audio: AAC 48000 Hz, 2 ch, ~263 kb/s
- Narration length: source 104.557 s → final 104.559 s (Δ 0.002 s; not cut or sped up)

## Audio

- Integrated loudness: **-15.0 LUFS**, LRA 1.5 LU, true peak **-3.0 dBTP** (sample peak -2.992743 dBFS)
- Music bed while the narrator speaks: **-24.1 LUFS**; in pauses: -17.9 LUFS (≈6.2 dB swell between phrases)
- Voice-to-bed margin during speech ≈ 9.1 LU
- Audio gaps > 1.5 s below −50 dB: 0

## Picture

- Black segments: 0 · frozen (>4 s) segments: 0 · decode errors: 0
- Contact sheet: `contact_sheet.jpg` (frames at 00:03, 00:12, 00:18, 00:24, 00:34, 00:45, 00:55, 01:05, 01:15, 01:25, 01:35, 01:43)

## Scene timing (from measured narration timestamps)

| Scene | Window (s) | Concept |
|---|---|---|
| 1 | 0.00–9.47 | Hypothetical currency parity (Rs 1 = ₹1) |
| 2 | 9.02–14.75 | Indian imports would become cheaper |
| 3 | 14.30–20.75 | Remittance from Nepali workers in India |
| 4 | 20.30–26.56 | Does a stronger currency make a country rich overnight? |
| 5 | 26.11–39.98 | Economics beyond simple currency conversion |
| 5b | 39.53–43.97 | Roadmap of the explainer |
| 6 | 43.52–60.22 | Current NPR–INR exchange rate |
| 7a | 59.77–67.40 | Currency peg |
| 7b | 66.95–76.61 | Why peg to INR and not USD/EUR? |
| 7c | 76.16–81.09 | Reasons: family (roti-beti) and trade ties; open border |
| 8a | 80.64–84.49 | India is Nepal's largest trading partner |
| 8b | 84.04–90.50 | From kitchen essentials to development materials |
| 8c | 90.05–96.45 | Open border, employment and tourism link the two economies |
| 8d | 96.00–102.40 | A fixed rate reduces uncertainty and risk |
| 8e | 101.95–104.56 | Closing: stability makes economic transactions easier |

## Transcript & alignment method

Text: transcription of the original video's burned-in narration captions. Phrase boundaries: snapped to measured speech onsets/offsets (RMS VAD, 10 ms) of voice_clean.wav. No ASR used (models unreachable from this environment).

## Manual visual review

I checked the contact sheet and about 40 full-resolution preview stills from `generate_graphics.py --stills`.

| # | Check | Result |
|---|---|---|
| 1 | Nepali text and conjuncts | Pass. HarfBuzz (raqm) shaping renders reph, half-forms, stacked conjuncts, nukta and chandrabindu correctly (e.g. अन्तर्राष्ट्रिय, सिद्धान्तहरू, ब्युँझिँदा, खाद्यान्न). |
| 2 | English type and alignment | Pass. Poppins is used throughout, and centred and left-aligned blocks use consistent margins. |
| 3 | Clipping and safe margins | Pass. Wide lines are scaled to fit (`maxw`). Captions stay inside the bottom safe area, and content stays at least 80 px from the frame edges. |
| 4 | Sync with narration | Pass. Every reveal is timed to a word in `word_timestamps.json` (product cards on लुगा / Gadget / खाद्यान्नहरू, the Rs counter landing on "160", the lock on "स्थिर", the CURRENCY PEG wipe on "Currency Peg"). Word times are within ±0.25 s. |
| 5 | Transitions | Pass. 0.45 s cross-dissolves, a slow 2.8 % push-in per scene, and the map stays as one layer across scenes 7c→8a. No hard cuts. |
| 6 | Currency figures | Pass. ₹1 = Rs 1.60; ₹100 × 1.60 = Rs 160; at 1:1 a ₹100 item is Rs 100 instead of Rs 160 (−37.5 %); ₹10,000 = Rs 16,000 today vs Rs 10,000 at 1:1; NRB fixed rate ₹100 = Rs 160.00 buy / 160.15 sell; fixed at 1.60 since 1993. |
| 7 | Speech clarity | Pass, measured only. No listening test was possible here. The voice chain is gentle (HPF 90 Hz, light denoise, +2.5 dB at 3.2 kHz, de-esser, 2.5:1 compressor) and the voice sits about 9 LU above the bed during speech. |
| 8 | Ducking | Pass. Measured bed level is −24 LUFS under speech and about −18 LUFS in pauses, a gentle 6 dB swell. |
| 9 | Clipping / distortion | Pass. True peak is under −1 dBTP, there is no sample clipping, and the limiter only touches peaks (about 2 dB). |
| 10 | Consistent look | Pass. One palette (navy and charcoal, gold, off-white), one icon line style, and one type system throughout. |

**Known limitations**
- **No speech recognition.** Whisper weights could not be downloaded in this environment (the model hosts are blocked). The transcript is a hand copy of the original video's burned-in captions. Phrase boundaries are snapped to measured speech activity, but word timings are approximate (±0.25 s).
- **Two unspoken formulas.** Segments 3 and 13 showed a formula on screen in the original. The exact Nepali spoken over them wasn't captioned, so it isn't transcribed, and no subtitles are shown over those formulas.
- **No stock footage.** Stock-footage and image sites are blocked by the network policy. As the brief allows, every visual is an original procedural graphic. The map is a schematic of city nodes at their real coordinates, deliberately without a political boundary outline.
- **Music not auditioned.** The score was checked by spectrogram and loudness measurement only; nobody listened to it here.

