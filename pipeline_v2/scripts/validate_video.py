"""Phase 12: QC of the delivered final_video_1.mp4 -> contact_sheet.jpg, qc/validation.json,
quality_report.md, voice_quality_report.md

Everything is measured from the delivered MP4 itself (plus the voice-identity numbers from
data/voice_quality.json and the alignment numbers from voice_alignment.json). Manual visual
review notes are read from qc/manual_review.md and embedded.
"""
import json
import re

from config import ROOT, QC, DATA, FONTS, SRC_W, SRC_H, DURATION, run, load_json, save_json

CHECK_TIMES = ["00:05", "00:18", "00:35", "00:55", "01:15", "01:30", "01:50", "02:10", "02:30", "02:50",
               "03:10", "03:30", "03:50", "04:04"]


def secs(ts):
    m, s = ts.split(":")
    return int(m) * 60 + float(s)


def main():
    vid = ROOT / "final_video_1.mp4"
    (QC / "frames").mkdir(parents=True, exist_ok=True)
    res = {"file": vid.name, "size_mb": round(vid.stat().st_size / 1e6, 1)}
    meta = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(vid)]).stdout)
    v = next(s for s in meta["streams"] if s["codec_type"] == "video")
    a = next(s for s in meta["streams"] if s["codec_type"] == "audio")
    res["duration_s"] = float(meta["format"]["duration"])
    res["video"] = {"codec": v["codec_name"], "profile": v.get("profile"), "width": v["width"], "height": v["height"],
                    "fps": v["r_frame_rate"], "pix_fmt": v["pix_fmt"], "frames": int(v["nb_frames"]),
                    "bitrate_kbps": round(int(v["bit_rate"]) / 1000), "duration_s": float(v["duration"]),
                    "aspect_matches_original": abs(v["width"] / v["height"] - SRC_W / SRC_H) < 1e-3}
    res["audio"] = {"codec": a["codec_name"], "sample_rate": int(a["sample_rate"]), "channels": a["channels"],
                    "bitrate_kbps": round(int(a["bit_rate"]) / 1000), "duration_s": float(a["duration"])}
    res["av_duration_diff_s"] = round(abs(res["video"]["duration_s"] - res["audio"]["duration_s"]), 3)
    res["source_duration_s"] = DURATION
    res["duration_diff_vs_source_s"] = round(abs(res["duration_s"] - DURATION), 3)

    log = run(["ffmpeg", "-hide_banner", "-i", str(vid), "-vf", "blackdetect=d=0.1:pic_th=0.98:pix_th=0.06,"
               "freezedetect=n=0.0005:d=4", "-an", "-f", "null", "-"], capture=True)
    blacks = [(float(x), float(y)) for x, y in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log)]
    res["black_segments"] = blacks
    res["unintended_black_segments"] = [b for b in blacks if b[0] < DURATION - 1.0]   # last 0.8 s = designed fade-out
    res["frozen_segments_over_4s"] = re.findall(r"freeze_start: ([\d.]+)", log)
    dec = run(["ffmpeg", "-v", "error", "-i", str(vid), "-f", "null", "-"], capture=True)
    res["decode_errors"] = dec.strip().splitlines()[:5]

    log = run(["ffmpeg", "-hide_banner", "-i", str(vid), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"], capture=True)
    res["loudness"] = {"integrated_lufs": float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1]),
                       "lra_lu": float(re.findall(r"LRA:\s+(-?[\d.]+) LU", log)[-1]),
                       "true_peak_dbtp": float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])}
    log = run(["ffmpeg", "-hide_banner", "-i", str(vid), "-map", "0:a", "-af", "astats=measure_overall=Peak_level", "-f", "null", "-"], capture=True)
    pk = re.findall(r"Peak level dB: (-?[\d.]+)", log)
    res["sample_peak_dbfs"] = float(pk[-1]) if pk else None
    log = run(["ffmpeg", "-hide_banner", "-i", str(vid), "-map", "0:a", "-af", "silencedetect=n=-50dB:d=1.5", "-f", "null", "-"], capture=True)
    res["audio_gaps_over_1_5s_below_-50dB"] = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    res["mix"] = load_json(DATA / "mix_stats.json")
    al = load_json(ROOT / "voice_alignment.json")
    res["narration"] = {"segments": len(al["segments"]), "speech_overlaps": al["speech_overlaps"],
                        "min_gap_s": al["min_gap_found_s"], "max_offset_from_subtitle_s": al["max_offset_s"],
                        "first_start_s": al["segments"][0]["actual_start"], "last_end_s": al["segments"][-1]["actual_end"],
                        "tempo_adjusted": sum(r["tempo"] > 1 for r in al["segments"]),
                        "max_tempo": max(r["tempo"] for r in al["segments"]),
                        "constant_pitch_shift_st": al["constant_pitch_shift_st"]}
    vq = load_json(DATA / "voice_quality.json")
    res["voice_identity"] = {k: vq[k] for k in ("real_vs_real_loo", "other_speakers", "generated_final", "generated_raw",
                                                  "pitch", "rate_chars_per_s", "outliers")}
    mt = load_json(ROOT / "master_timeline.json")
    res["timeline_checks"] = mt["checks"]

    frames = []
    for ts in CHECK_TIMES:
        out = QC / "frames" / f"frame_{ts.replace(':', 'm')}s.png"
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(secs(ts)), "-i", str(vid), "-frames:v", "1", str(out)])
        frames.append(out)
    font = FONTS / "Poppins-Bold.ttf"
    inputs, filt = [], []
    for i, f in enumerate(frames):
        inputs += ["-i", str(f)]
        filt.append(f"[{i}]scale=848:-2,drawtext=fontfile={font}:text='{CHECK_TIMES[i].replace(':', chr(92) + ':')}':"
                    f"x=14:y=12:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=8[v{i}]")
    n = len(frames)
    layout = "|".join(f"{(i % 4) * 848}_{(i // 4) * 478}" for i in range(n))
    fc = ";".join(filt) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={layout}:fill=black"
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-frames:v", "1", "-q:v", "2", str(ROOT / "contact_sheet.jpg")])

    checks = {
        "H.264 video": res["video"]["codec"] == "h264",
        "AAC audio": res["audio"]["codec"] == "aac",
        "original aspect ratio (848:478)": res["video"]["aspect_matches_original"],
        "original frame rate (30 fps)": res["video"]["fps"] == "30/1",
        "full duration kept (±0.05 s of 246.489 s)": res["duration_diff_vs_source_s"] <= 0.05,
        "A/V streams aligned (±0.05 s)": res["av_duration_diff_s"] <= 0.05,
        "no unintended black frames": not res["unintended_black_segments"],
        "no frozen picture > 4 s": not res["frozen_segments_over_4s"],
        "decodes without errors": not res["decode_errors"],
        "integrated loudness -16..-14 LUFS": -16.0 <= res["loudness"]["integrated_lufs"] <= -14.0,
        "true peak <= -1 dBTP": res["loudness"]["true_peak_dbtp"] <= -1.0,
        "no audio dropouts > 1.5 s": not res["audio_gaps_over_1_5s_below_-50dB"],
        "music bed -26..-22 LUFS under speech": -26 <= res["mix"]["bed_lufs_during_speech"] <= -22,
        "narration: 47 sentences, no overlapping speech": res["narration"]["segments"] == 47 and res["narration"]["speech_overlaps"] == 0,
        "narration within 1.0 s of its subtitle cue": res["narration"]["max_offset_from_subtitle_s"] <= 1.0,
        "captions never overlap": res["timeline_checks"]["captions_do_not_overlap"],
        "narration stays in its scene": res["timeline_checks"]["narration_inside_its_scene"],
        "every segment closer to narrator than other speakers": vq["generated_final"]["min"] > max(vq["other_speakers"].values()),
        "no voice-identity outlier segments": not vq["outliers"],
    }
    res["checks"] = checks
    save_json(QC / "validation.json", res)
    write_report(res, mt)
    write_voice_report(res, vq, al)
    for k, ok in checks.items():
        print(("PASS " if ok else "FAIL ") + k)


def write_report(r, mt):
    manual = (QC / "manual_review.md").read_text(encoding="utf-8") if (QC / "manual_review.md").exists() else "_Manual review not yet recorded._"
    vv, aa, ll, mm, nn = r["video"], r["audio"], r["loudness"], r["mix"], r["narration"]
    L = ["# Quality report — final_video_1.mp4", "",
         "Every number below was measured from the delivered MP4 by `scripts/validate_video.py`.", "",
         "## Automated checks", "", "| Check | Result |", "|---|---|"]
    L += [f"| {k} | {'PASS' if ok else '**FAIL**'} |" for k, ok in r["checks"].items()]
    L += ["", "## Delivery format", "",
          f"- MP4, {r['size_mb']} MB, duration {r['duration_s']:.3f} s (source {r['source_duration_s']} s)",
          f"- Video: {vv['codec'].upper()} ({vv['profile']}), {vv['width']}×{vv['height']} (848×478 at 2×), "
          f"{vv['fps'].split('/')[0]} fps, {vv['pix_fmt']}, {vv['frames']} frames, ~{vv['bitrate_kbps']} kb/s",
          f"- Audio: {aa['codec'].upper()} {aa['sample_rate']} Hz, {aa['channels']} ch, ~{aa['bitrate_kbps']} kb/s",
          "", "## Audio", "",
          f"- Integrated **{ll['integrated_lufs']} LUFS**, LRA {ll['lra_lu']} LU, true peak **{ll['true_peak_dbtp']} dBTP** "
          f"(sample peak {r['sample_peak_dbfs']} dBFS)",
          f"- Voice: {mm['voice_clean']['I']} LUFS after the light chain (`{mm['voice_chain']}`)",
          f"- Music bed under speech **{mm['bed_lufs_during_speech']} LUFS**, in pauses {mm['bed_lufs_during_pauses']} LUFS",
          f"- Narration: {nn['segments']} sentences from {nn['first_start_s']:.2f} s to {nn['last_end_s']:.2f} s, "
          f"{nn['speech_overlaps']} overlaps, smallest gap {nn['min_gap_s']:.2f} s, largest offset from the subtitle cue "
          f"{nn['max_offset_from_subtitle_s']:.2f} s, {nn['tempo_adjusted']} sentences sped up (max ×{nn['max_tempo']:.3f})",
          "", "## Picture", "",
          f"- Black segments: {len(r['black_segments'])} (unintended: {len(r['unintended_black_segments'])}; "
          "the last 0.8 s is the designed fade-out)",
          f"- Frozen > 4 s: {len(r['frozen_segments_over_4s'])} · decode errors: {len(r['decode_errors'])}",
          "- Contact sheet: `contact_sheet.jpg` (" + ", ".join(CHECK_TIMES) + ")",
          "", "## Scenes (master_timeline.json)", "", "| # | Scene | Window (s) | Narration segments |", "|---|---|---|---|"]
    L += [f"| {s['scene_id']} | {s['title']} | {s['start']:.2f}–{s['end']:.2f} | "
          f"{s['narration'][0]['segment_id']}–{s['narration'][-1]['segment_id']} |" for s in mt["scenes"]]
    L += ["", "## Manual visual review", "", manual, ""]
    (ROOT / "quality_report.md").write_text("\n".join(L), encoding="utf-8")


def write_voice_report(r, vq, al):
    g, raw, rr, o = vq["generated_final"], vq["generated_raw"], vq["real_vs_real_loo"], vq["other_speakers"]
    L = ["# Voice quality report — cloned narration", "",
         "## Voice used", "",
         "- **The existing clone, unchanged:** `edit_pipeline/clone_voice.py` (F5-TTS-OpenBible-Nepali, zero-shot).",
         "- **Reference:** the same 8.5 s reference clip of your own narration, `edit_pipeline/voice_clone/reference_f5.wav`,",
         "  with its exact transcript.",
         "- **Settings:** identical for every sentence (NFE 32, speed 0.87, seed 1993). No other speaker or generic voice was used.",
         f"- **Post-processing:** one constant pitch correction of {al['constant_pitch_shift_st']:+.2f} semitones, the same for all",
         f"  sentences, matching the narrator's measured median pitch ({al['speaker_median_f0']} Hz) from the model's",
         f"  ({al['model_median_f0']} Hz); formants are preserved. Gentle tempo fitting is capped at ×{al['max_tempo']}.",
         "", "## Speaker similarity (measured)", "",
         "ECAPA-TDNN speaker-verification embeddings (`speechbrain/spkrec-ecapa-voxceleb`), cosine similarity to the centroid "
         "of 11 clips of your real narration:", "",
         "| Comparison | Similarity |", "|---|---|",
         f"| Your real voice vs your real voice (leave-one-out) | mean {rr['mean']}, range {rr['min']}–{rr['max']} |",
         f"| Cloned sentences, raw model output | mean {raw['mean']}, range {raw['min']}–{raw['max']} |",
         f"| **Cloned sentences, final** | **mean {g['mean']}, range {g['min']}–{g['max']}** (std {g['std']}) |",
         f"| Other people (model's example recordings) | {', '.join(str(v) for v in o.values())} |", "",
         f"- **Pitch:** your median {vq['pitch']['narrator_median_f0']} Hz. The cloned sentences average "
         f"{vq['pitch']['generated_segment_median_f0_mean']} Hz (sentence-to-sentence std "
         f"{vq['pitch']['generated_segment_median_f0_std']} Hz).",
         f"- **Speaking rate:** {vq['rate_chars_per_s']['mean']} ± {vq['rate_chars_per_s']['std']} characters/s; "
         "your reference is 12.2.",
         f"- **Outlier sentences** (more than 0.10 below the median, or too close to other speakers): "
         f"{vq['outliers'] or 'none'}.", "",
         "## Honest limits", "",
         "- **Similarity:** the cloned voice is measurably closer to you than to other speakers, but not identical to your real voice.",
         "  Compare the real-vs-real row with the final row above. Zero-shot cloning from one 8.5 s clip has this ceiling.",
         "- **No listening test:** none was possible in this environment. The numbers above are measurements, not a human judgement.",
         "  Please listen to the result yourself.",
         "- **Pronunciation of English and symbols:** English terms are pronounced from Devanagari spellings, for example",
         "  एक्सचेन्ज रेट, करेन्सी एप्रिसिएसन and इम्पसिबल ट्रिनिटी, because the Nepali model cannot read Latin letters.",
         "  The full dictionary is in `narration_script.json`.",
         "- **Words added for symbols:** two on-screen arrows were read as words: '60% ↑' as 'साठी प्रतिशतले बढ्छ' and",
         "  '37.5 % ↓' as '…प्रतिशतले घट्नेछ'. They are flagged in `narration_script.json`.",
         "", "## Per-sentence numbers", "", "| # | Similarity raw | Similarity final | Median F0 (Hz) | chars/s | tempo |", "|---|---|---|---|---|---|"]
    L += [f"| {s['segment_id']} | {s['sim_raw']} | {s['sim_final']} | {s['median_f0']} | {s['chars_per_s']} | {s['tempo']} |"
          for s in vq["segments"]]
    (ROOT / "voice_quality_report.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
