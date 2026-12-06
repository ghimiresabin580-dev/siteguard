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
