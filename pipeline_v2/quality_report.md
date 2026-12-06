# Quality report — final_video_1.mp4

Every number below was measured from the delivered MP4 by `scripts/validate_video.py`.

## Automated checks

| Check | Result |
|---|---|
| H.264 video | PASS |
| AAC audio | PASS |
| original aspect ratio (848:478) | PASS |
| original frame rate (30 fps) | PASS |
| full duration kept (±0.05 s of 246.489 s) | PASS |
| A/V streams aligned (±0.05 s) | PASS |
| no unintended black frames | PASS |
| no frozen picture > 4 s | PASS |
| decodes without errors | PASS |
| integrated loudness -16..-14 LUFS | PASS |
| true peak <= -1 dBTP | PASS |
| no audio dropouts > 1.5 s | PASS |
| music bed -26..-22 LUFS under speech | PASS |
| narration: 47 sentences, no overlapping speech | PASS |
| narration within 1.0 s of its subtitle cue | **FAIL** |
| captions never overlap | PASS |
| narration stays in its scene | PASS |
| every segment closer to narrator than other speakers | PASS |
| no voice-identity outlier segments | PASS |

## Delivery format

- MP4, 42.3 MB, duration 246.489 s (source 246.489 s)
- Video: H264 (High), 1696×956 (848×478 at 2×), 30 fps, yuv420p, 7394 frames, ~1120 kb/s
- Audio: AAC 48000 Hz, 2 ch, ~246 kb/s

## Audio

- Integrated **-15.0 LUFS**, LRA 2.3 LU, true peak **-2.7 dBTP** (sample peak -2.684579 dBFS)
- Voice: -16.0 LUFS after the light chain (`highpass=f=90:poles=2,equalizer=f=250:t=q:w=1.0:g=-1.5,equalizer=f=3200:t=q:w=0.9:g=2,deesser=i=0.25:m=0.5:f=0.5:s=o,acompressor=threshold=-22dB:ratio=2:attack=15:release=200:knee=4:makeup=1`)
- Music bed under speech **-24.2 LUFS**, in pauses -17.7 LUFS
- Narration: 47 sentences from 0.18 s to 245.97 s, 0 overlaps, smallest gap 0.18 s, largest offset from the subtitle cue 1.10 s, 13 sentences sped up (max ×1.100)

## Picture

- Black segments: 1 (unintended: 0; the last 0.8 s is the designed fade-out)
- Frozen > 4 s: 0 · decode errors: 0
- Contact sheet: `contact_sheet.jpg` (00:05, 00:18, 00:35, 00:55, 01:15, 01:30, 01:50, 02:10, 02:30, 02:50, 03:10, 03:30, 03:50, 04:04)

## Scenes (master_timeline.json)

| # | Scene | Window (s) | Narration segments |
|---|---|---|---|
| 1 | Currency comparison setup | 0.00–13.78 | 1–4 |
| 2 | USD/NPR calculation | 13.33–27.15 | 5–6 |
| 3 | Cross Exchange | 26.70–49.60 | 7–10 |
| 4 | Inflation and price impact | 49.15–63.08 | 11–13 |
| 5 | Impossible Trinity | 62.63–103.70 | 14–21 |
| 6 | NPR 1 = INR 1 hypothetical | 103.25–123.40 | 22–25 |
| 7 | Economic consequences | 122.95–172.81 | 26–36 |
| 8 | Percentage calculation | 172.37–175.88 | 36–36 |
| 9 | Real economic strength and productivity | 175.43–246.49 | 37–47 |

## Manual visual review

## Manual review (frames inspected by eye)

Frames at the 14 brief times plus spot checks at 00:34, 00:35.5, 01:53, 01:55 were inspected.

- Visual identity: maroon ground (#2b110d/#351812) with warm gold (#d6a45b) and cream text (#f4e6cf) throughout, Mukta for Devanagari, Poppins for Latin; matches the palette measured from the original (median ground #3b100d, text #dbae8d).
- Devanagari shaping correct in all inspected frames (conjuncts, matras, नेपाली, रुपैयाँ, स्वतः, क्यापिटल).
- Captions: karaoke - spoken words bright, upcoming words dim; never overlap the graphics; one caption on screen at a time.
- Facts and formulas are the original's: $1 = NPR 150, ×1.6 fixed, NPR 150 / 1.6 = INR 93.75, NPR 1 = INR 1 labelled HYPOTHETICAL, 160 पैसा -> 100 पैसा, +60 %, (1.6 − 1) / 1.6 × 100 % = 37.5 %, ₹1000 = रु 1600 -> रु 1000.
- Scene 6 bar animates 1.60 -> 1.00 (frame at 01:55 shows it mid-animation at 1.09, as intended).
- Closing card (04:04): Himalaya silhouette, "वास्तविक आर्थिक शक्ति", fades to black in the last 0.8 s.
- No clipped text, no tofu glyphs, no element collisions found after the preview fixes.

### Known deviations (not hidden)
- Sentences 21 and 22 start ~1.0-1.1 s after their subtitle cue in the ORIGINAL video, because sentence 20
  is longer than its window even at the ×1.10 speed-up limit. Speeding up further would make the speech
  unnatural (brief rule 13). The picture and captions are timed to the actual voice, so on-screen sync is
  unaffected; the timing recovers fully at sentence 23.
- "60% ↑" and "37.5 % ↓" are spoken as words (साठी प्रतिशतले बढ्छ / ... घट्नेछ); the symbols stay on screen.
- Voice identity is measured, not perfect - see voice_quality_report.md. No human listening test was done here.
- Source length is 246.489 s (measured), not the 246.37 s stated in the brief; the output keeps the measured length.

