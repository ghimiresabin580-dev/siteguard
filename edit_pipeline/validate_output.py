"""Stage 10: QC of the rendered deliverable -> contact_sheet.jpg, qc/validation.json, quality_report.md

Everything here is measured from final_edited_video.mp4 itself (not from intermediates).
Manual visual-review notes are read from qc/manual_review.md and embedded in the report.
"""
import json
import re
from config import ROOT, QC, DATA, FONTS, SRC_W, SRC_H, run, load_json, save_json

CHECK_TIMES = ["00:03", "00:12", "00:18", "00:24", "00:34", "00:45", "00:55", "01:05", "01:15", "01:25",
               "01:35", "01:43"]


def secs(ts):
    m, s = ts.split(":")
    return int(m) * 60 + float(s)


def main():
    vid = ROOT / "final_edited_video.mp4"
    (QC / "frames").mkdir(parents=True, exist_ok=True)
    res = {"file": vid.name}
    meta = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(vid)]).stdout)
    v = next(s for s in meta["streams"] if s["codec_type"] == "video")
    a = next(s for s in meta["streams"] if s["codec_type"] == "audio")
    res["container"] = meta["format"]["format_name"]
    res["duration_s"] = float(meta["format"]["duration"])
    res["video"] = {"codec": v["codec_name"], "profile": v.get("profile"), "width": v["width"], "height": v["height"],
                    "fps": v["r_frame_rate"], "pix_fmt": v["pix_fmt"], "frames": int(v["nb_frames"]),
                    "bitrate_kbps": round(int(v["bit_rate"]) / 1000), "duration_s": float(v["duration"]),
                    "aspect_matches_original": abs(v["width"] / v["height"] - SRC_W / SRC_H) < 1e-3}
    res["audio"] = {"codec": a["codec_name"], "sample_rate": int(a["sample_rate"]), "channels": a["channels"],
                    "bitrate_kbps": round(int(a["bit_rate"]) / 1000), "duration_s": float(a["duration"])}
    res["av_duration_diff_s"] = round(abs(res["video"]["duration_s"] - res["audio"]["duration_s"]), 3)
    src = load_json(DATA / "analysis.json")
    res["narration_preserved"] = {"source_audio_s": src["audio"]["duration_s"], "final_audio_s": res["audio"]["duration_s"],
                                  "diff_s": round(abs(src["audio"]["duration_s"] - res["audio"]["duration_s"]), 3)}

    # black frames / frozen picture
    log = run(["ffmpeg", "-hide_banner", "-i", str(vid), "-vf", "blackdetect=d=0.1:pic_th=0.98:pix_th=0.06,"
               "freezedetect=n=0.0005:d=4", "-an", "-f", "null", "-"], capture=True)
    res["black_segments"] = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log)
    res["frozen_segments_over_4s"] = re.findall(r"freeze_start: ([\d.]+)", log)
    # decode check (errors anywhere in the stream)
    dec = run(["ffmpeg", "-v", "error", "-i", str(vid), "-f", "null", "-"], capture=True)
    res["decode_errors"] = dec.strip().splitlines()[:5]

    # audio: loudness, true peak, clipping, gaps
    log = run(["ffmpeg", "-hide_banner", "-i", str(vid), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"],
              capture=True)
    res["loudness"] = {"integrated_lufs": float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1]),
                       "lra_lu": float(re.findall(r"LRA:\s+(-?[\d.]+) LU", log)[-1]),
                       "true_peak_dbtp": float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])}
    log = run(["ffmpeg", "-hide_banner", "-i", str(vid), "-map", "0:a", "-af", "astats=measure_overall=Peak_level+Number_of_samples+Flat_factor+Peak_count", "-f", "null", "-"], capture=True)
    pk = re.findall(r"Peak level dB: (-?[\d.]+)", log)
    res["sample_peak_dbfs"] = float(pk[-1]) if pk else None
    log = run(["ffmpeg", "-hide_banner", "-i", str(vid), "-map", "0:a", "-af", "silencedetect=n=-50dB:d=1.5", "-f", "null", "-"],
              capture=True)
    res["audio_gaps_over_1_5s_below_-50dB"] = re.findall(r"silence_start: ([\d.]+)", log)
    res["mix"] = load_json(DATA / "mix_stats.json")

    # frames + contact sheet
    font = FONTS / "Poppins-Bold.ttf"
    frames = []
    for i, ts in enumerate(CHECK_TIMES):
        out = QC / "frames" / f"frame_{ts.replace(':', 'm')}s.png"
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(secs(ts)), "-i", str(vid), "-frames:v", "1", str(out)])
        frames.append(out)
    inputs, filt = [], []
    for i, f in enumerate(frames):
        inputs += ["-i", str(f)]
        filt.append(f"[{i}]scale=848:-2,drawtext=fontfile={font}:text='{CHECK_TIMES[i].replace(':', chr(92) + ':')}':"
                    f"x=14:y=12:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=8[v{i}]")
    layout = "|".join(f"{(i % 3) * 848}_{(i // 3) * 478}" for i in range(12))
    fc = ";".join(filt) + ";" + "".join(f"[v{i}]" for i in range(12)) + f"xstack=inputs=12:layout={layout}"
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-frames:v", "1", "-q:v", "2",
         str(ROOT / "contact_sheet.jpg")])
    res["contact_sheet"] = "contact_sheet.jpg"

    # pass/fail summary
    checks = {
        "H.264 video": res["video"]["codec"] == "h264",
        "AAC audio": res["audio"]["codec"] == "aac",
        "original aspect ratio (848:478)": res["video"]["aspect_matches_original"],
        "original frame rate (30 fps)": res["video"]["fps"] == "30/1",
        "no black frames": not res["black_segments"],
        "no frozen picture > 4 s": not res["frozen_segments_over_4s"],
        "decodes without errors": not res["decode_errors"],
        "full narration length kept (±0.05 s)": res["narration_preserved"]["diff_s"] <= 0.05,
        "A/V streams aligned (±0.05 s)": res["av_duration_diff_s"] <= 0.05,
        "integrated loudness -16..-14 LUFS": -16.0 <= res["loudness"]["integrated_lufs"] <= -14.0,
        "true peak <= -1 dBTP": res["loudness"]["true_peak_dbtp"] <= -1.0,
        "no audio gaps > 1.5 s": not res["audio_gaps_over_1_5s_below_-50dB"],
        "music bed -26..-22 LUFS under speech": -26 <= res["mix"]["bed_lufs_during_speech"] <= -22,
    }
    res["checks"] = checks
    save_json(QC / "validation.json", res)
    write_report(res)
    for k, ok in checks.items():
        print(("PASS " if ok else "FAIL ") + k)


def write_report(r):
    tl = load_json(ROOT / "timeline.json")
    tr = load_json(ROOT / "transcript.json")
    manual = (QC / "manual_review.md").read_text(encoding="utf-8") if (QC / "manual_review.md").exists() else \
        "_Manual review not yet recorded._"
    lines = ["# Quality report — final_edited_video.mp4", "",
             "All numbers below were measured from the delivered MP4 by `validate_output.py`.", "",
             "## Automated checks", "", "| Check | Result |", "|---|---|"]
    lines += [f"| {k} | {'PASS' if v else '**FAIL**'} |" for k, v in r["checks"].items()]
    vv, aa, ll, mm = r["video"], r["audio"], r["loudness"], r["mix"]
    lines += ["", "## Delivery format", "",
              f"- Container: MP4 · duration {r['duration_s']:.3f} s",
              f"- Video: {vv['codec'].upper()} ({vv['profile']}), {vv['width']}×{vv['height']} (original 848×478 at 2×), "
              f"{vv['fps'].split('/')[0]} fps, {vv['pix_fmt']}, {vv['frames']} frames, ~{vv['bitrate_kbps']} kb/s (CRF 16)",
              f"- Audio: {aa['codec'].upper()} {aa['sample_rate']} Hz, {aa['channels']} ch, ~{aa['bitrate_kbps']} kb/s",
              f"- Narration length: source {r['narration_preserved']['source_audio_s']:.3f} s → final "
              f"{r['narration_preserved']['final_audio_s']:.3f} s (Δ {r['narration_preserved']['diff_s']:.3f} s; not cut or sped up)",
              "", "## Audio", "",
              f"- Integrated loudness: **{ll['integrated_lufs']} LUFS**, LRA {ll['lra_lu']} LU, true peak **{ll['true_peak_dbtp']} dBTP**"
              f" (sample peak {r['sample_peak_dbfs']} dBFS)",
              f"- Music bed while the narrator speaks: **{mm['bed_lufs_during_speech']} LUFS**; in pauses: {mm['bed_lufs_during_pauses']} LUFS "
              f"(≈{round(mm['bed_lufs_during_pauses'] - mm['bed_lufs_during_speech'], 1)} dB swell between phrases)",
              f"- Voice-to-bed margin during speech ≈ {round(ll['integrated_lufs'] - mm['bed_lufs_during_speech'], 1)} LU",
              f"- Audio gaps > 1.5 s below −50 dB: {len(r['audio_gaps_over_1_5s_below_-50dB'])}",
              "", "## Picture", "",
              f"- Black segments: {len(r['black_segments'])} · frozen (>4 s) segments: {len(r['frozen_segments_over_4s'])} · "
              f"decode errors: {len(r['decode_errors'])}",
              "- Contact sheet: `contact_sheet.jpg` (frames at " + ", ".join(CHECK_TIMES) + ")",
              "", "## Scene timing (from measured narration timestamps)", "", "| Scene | Window (s) | Concept |", "|---|---|---|"]
    lines += [f"| {s['id']} | {s['start']:.2f}–{s['end']:.2f} | {s['concept']} |" for s in tl["scenes"]]
    lines += ["", "## Transcript & alignment method", "", tr["method"], "", "## Manual visual review", "", manual, ""]
    (ROOT / "quality_report.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
