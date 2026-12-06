# edit_pipeline: Nepali currency explainer (video_1.mp4)

This pipeline turns `video_1.mp4` (848×478, 30 fps, 104.5 s Nepali narration) into a fully
re-designed motion-graphics documentary. It uses only Python, FFmpeg, Pillow (raqm shaping)
and pycairo.

```
pip install pycairo fonttools          # Pillow + numpy were already installed
cp /path/to/video_1.mp4 source/video_1.mp4
python3 run_pipeline.py                # or: python3 run_pipeline.py generate_graphics
```

| Stage | Script | Output |
|---|---|---|
| 1 | `analyze_video.py` | `data/analysis.json` |
| 2 | `extract_audio.py` | `audio/voice_raw.wav` |
| 3 | `enhance_voice.py` | `voice_clean.wav` (HPF, light denoise, EQ, de-ess, compression, −16 LUFS) |
| 4 | `align_transcript.py` | `transcript.json`, `word_timestamps.json` |
| 4b | `prepare_voice_dataset.py` | `voice_clone/`: 11 clips + `metadata.csv` (id\|Nepali text), `reference_sample.wav` (63.5 s) for voice cloning |
| 4c | `clone_voice.py` (run with `/opt/f5venv/bin/python`) | **Optional, for videos with no voiceover:** reads a Nepali script aloud in the narrator's cloned voice → `voice_clone/out/<name>/voiceover.wav` + exact-timing `transcript.json`. See `voice_clone/README.md` |
| 5 | `generate_music.py` | `bg_music.wav` (original procedural score) |
| 6 | `mix_audio.py` | `final_audio.wav` (sidechain-ducked, −15 LUFS, ≤ −1.5 dBTP) |
| 7 | `build_timeline.py` | `timeline.json` (scenes tied to narration segments) |
| 8 | `generate_graphics.py` | `renders/graphics.mp4` (`--stills 12,45` for PNG previews) |
| 9 | `compose_video.py` | `final_edited_video.mp4` |
| 10 | `validate_output.py` | `contact_sheet.jpg`, `qc/validation.json`, `quality_report.md` |

- `gfx.py`: drawing engine (palette, text, icons, coins, banknote cards, schematic map, background).
- `data/narration_captions.json`: Nepali transcript, hand-copied from the original's burned-in
  captions, with the time each word first appeared.
- Fonts in `assets/fonts` are Mukta and Poppins, both under the SIL Open Font License (licence files included).
