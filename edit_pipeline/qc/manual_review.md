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
