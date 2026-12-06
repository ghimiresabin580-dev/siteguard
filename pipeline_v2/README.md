# pipeline_v2 — video_1 reconstruction (Nepali economics documentary)

Source: `source/video_1.mp4` (lossless join of the two uploads, 246.489 s, 848x478, 30 fps, silent).
Output: `final_video_1.mp4` (H.264 + AAC, 1696x956 = 2x original, 30 fps, same length).

Run order (from `pipeline_v2/`; `f5` = `/opt/f5venv/bin/python`):

| Phase | Script | Output |
|---|---|---|
| audit | `python3 scripts/analyze_video.py` | `data/analysis.json` |
| OCR | `python3 scripts/extract_subtitles.py` then `build_subtitles.py` | `subtitles_timeline.json` (89 cues) |
| script | `python3 scripts/build_narration.py` | `narration_script.json` (47 sentences) |
| voice | `f5 scripts/generate_voice.py [--nfe 16] [--only N --seed S]` | `voice_raw/` (existing clone, `edit_pipeline/clone_voice.py`) |
| align | `f5 scripts/align_voice.py` | `voice_segments/`, `voice_master.wav`, `voice_alignment.json` |
| identity | `f5 scripts/voice_quality.py` | `data/voice_quality.json` |
| audio | `python3 scripts/generate_music.py`, `enhance_audio.py` | `bg_music.wav`, `voice_clean.wav`, `final_audio.wav` |
| picture | `python3 scripts/generate_graphics.py` | `renders/graphics.mp4` |
| timeline | `python3 scripts/build_master_timeline.py` | `master_timeline.json` |
| deliver | `python3 scripts/compose_video.py` | `final_video_1.mp4` |
| QC | `python3 scripts/validate_video.py` | `qc/frames/`, `contact_sheet.jpg`, `quality_report.md`, `voice_quality_report.md` |

Large regenerable files (source mp4s, renders, wav masters, previews) are git-ignored.
Sentences 1-14 were generated with 32 flow steps, 15-47 with 16 (faster, chosen by the user).
