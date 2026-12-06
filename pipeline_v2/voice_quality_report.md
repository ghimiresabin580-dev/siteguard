# Voice quality report — cloned narration

## Voice used

- **The existing clone, unchanged:** `edit_pipeline/clone_voice.py` (F5-TTS-OpenBible-Nepali, zero-shot).
- **Reference:** the same 8.5 s reference clip of your own narration, `edit_pipeline/voice_clone/reference_f5.wav`,
  with its exact transcript.
- **Settings:** identical for every sentence (NFE 32, speed 0.87, seed 1993). No other speaker or generic voice was used.
- **Post-processing:** one constant pitch correction of +2.70 semitones, the same for all
  sentences, matching the narrator's measured median pitch (172.7 Hz) from the model's
  (147.7 Hz); formants are preserved. Gentle tempo fitting is capped at ×1.1.

## Speaker similarity (measured)

ECAPA-TDNN speaker-verification embeddings (`speechbrain/spkrec-ecapa-voxceleb`), cosine similarity to the centroid of 11 clips of your real narration:

| Comparison | Similarity |
|---|---|
| Your real voice vs your real voice (leave-one-out) | mean 0.87, range 0.703–0.919 |
| Cloned sentences, raw model output | mean 0.189, range 0.078–0.286 |
| **Cloned sentences, final** | **mean 0.259, range 0.177–0.344** (std 0.039) |
| Other people (model's example recordings) | -0.055, 0.129 |

- **Pitch:** your median 172.7 Hz. The cloned sentences average 175.0 Hz (sentence-to-sentence std 8.8 Hz).
- **Speaking rate:** 12.21 ± 0.83 characters/s; your reference is 12.2.
- **Outlier sentences** (more than 0.10 below the median, or too close to other speakers): none.

## Honest limits

- **Similarity:** the cloned voice is measurably closer to you than to other speakers, but not identical to your real voice.
  Compare the real-vs-real row with the final row above. Zero-shot cloning from one 8.5 s clip has this ceiling.
- **No listening test:** none was possible in this environment. The numbers above are measurements, not a human judgement.
  Please listen to the result yourself.
- **Pronunciation of English and symbols:** English terms are pronounced from Devanagari spellings, for example
  एक्सचेन्ज रेट, करेन्सी एप्रिसिएसन and इम्पसिबल ट्रिनिटी, because the Nepali model cannot read Latin letters.
  The full dictionary is in `narration_script.json`.
- **Words added for symbols:** two on-screen arrows were read as words: '60% ↑' as 'साठी प्रतिशतले बढ्छ' and
  '37.5 % ↓' as '…प्रतिशतले घट्नेछ'. They are flagged in `narration_script.json`.

## Per-sentence numbers

| # | Similarity raw | Similarity final | Median F0 (Hz) | chars/s | tempo |
|---|---|---|---|---|---|
| 1 | 0.195 | 0.211 | 176.7 | 12.49 | 1.0 |
| 2 | 0.096 | 0.207 | 179.8 | 11.98 | 1.0 |
| 3 | 0.214 | 0.289 | 173.7 | 11.89 | 1.0 |
| 4 | 0.141 | 0.222 | 174.7 | 12.46 | 1.0 |
| 5 | 0.188 | 0.272 | 192.7 | 11.99 | 1.0 |
| 6 | 0.259 | 0.293 | 175.7 | 11.61 | 1.0 |
| 7 | 0.236 | 0.283 | 161.1 | 12.48 | 1.1 |
| 8 | 0.119 | 0.283 | 172.7 | 12.5 | 1.0 |
| 9 | 0.215 | 0.237 | 175.7 | 11.45 | 1.0356 |
| 10 | 0.26 | 0.302 | 187.2 | 12.11 | 1.0 |
| 11 | 0.206 | 0.268 | 176.7 | 12.08 | 1.0 |
| 12 | 0.151 | 0.269 | 164.9 | 11.68 | 1.0296 |
| 13 | 0.249 | 0.316 | 176.2 | 12.32 | 1.0 |
| 14 | 0.205 | 0.195 | 177.7 | 11.25 | 1.0 |
| 15 | 0.194 | 0.212 | 177.7 | 12.3 | 1.0 |
| 16 | 0.146 | 0.198 | 200.7 | 14.84 | 1.0 |
| 17 | 0.226 | 0.344 | 169.7 | 13.03 | 1.0 |
| 18 | 0.151 | 0.237 | 191.6 | 14.62 | 1.0 |
| 19 | 0.227 | 0.272 | 158.3 | 11.9 | 1.0 |
| 20 | 0.185 | 0.177 | 165.8 | 12.24 | 1.1 |
| 21 | 0.168 | 0.281 | 172.2 | 12.7 | 1.1 |
| 22 | 0.214 | 0.244 | 167.8 | 11.32 | 1.0 |
| 23 | 0.078 | 0.235 | 179.8 | 10.94 | 1.0 |
| 24 | 0.216 | 0.241 | 176.7 | 12.67 | 1.0 |
| 25 | 0.224 | 0.215 | 181.9 | 12.65 | 1.0 |
| 26 | 0.164 | 0.288 | 178.8 | 12.0 | 1.0 |
| 27 | 0.116 | 0.276 | 170.7 | 11.89 | 1.071 |
| 28 | 0.165 | 0.249 | 169.7 | 13.04 | 1.0093 |
| 29 | 0.236 | 0.313 | 156.5 | 12.96 | 1.0 |
| 30 | 0.185 | 0.221 | 188.3 | 13.74 | 1.0 |
| 31 | 0.211 | 0.306 | 160.2 | 11.62 | 1.0 |
| 32 | 0.236 | 0.252 | 163.0 | 12.42 | 1.1 |
| 33 | 0.286 | 0.211 | 188.3 | 12.12 | 1.0518 |
| 34 | 0.163 | 0.278 | 168.7 | 13.07 | 1.0 |
| 35 | 0.177 | 0.302 | 170.7 | 11.7 | 1.071 |
| 36 | 0.134 | 0.196 | 179.8 | 11.9 | 1.0665 |
| 37 | 0.234 | 0.223 | 175.7 | 12.19 | 1.1 |
| 38 | 0.12 | 0.296 | 170.7 | 13.67 | 1.1 |
| 39 | 0.164 | 0.312 | 172.7 | 11.46 | 1.0 |
| 40 | 0.206 | 0.299 | 170.7 | 11.3 | 1.0 |
| 41 | 0.169 | 0.294 | 174.7 | 11.29 | 1.0 |
| 42 | 0.184 | 0.27 | 178.8 | 12.32 | 1.0 |
| 43 | 0.212 | 0.235 | 180.8 | 11.33 | 1.0 |
| 44 | 0.199 | 0.31 | 179.8 | 11.34 | 1.0 |
| 45 | 0.204 | 0.232 | 170.7 | 11.29 | 1.0 |
| 46 | 0.207 | 0.262 | 172.7 | 11.19 | 1.0 |
| 47 | 0.163 | 0.248 | 174.7 | 12.35 | 1.0 |
