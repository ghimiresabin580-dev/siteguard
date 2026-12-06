"""Phase 10: unified master timeline -> master_timeline.json

One record per scene with everything that is synchronised inside it: the narration segments
(real placed times of the cloned voice), the subtitle cues (caption on/off and per-word reveal),
key terms and formulas with the time they are spoken, the visual assets/animations, the
transition and the music state. Built from the same timing functions the renderer uses, so the
file describes exactly what is on screen.
"""
import json
import re

import generate_graphics as G
from config import ROOT, DURATION, load_json, save_json

DESIGN = {
    1: {"visual": "NPR, INR and USD coins; rigid gold bar with lock between NPR-INR (fixed), animated wavy line to USD (floating)",
        "animation": "coins pop in on their names; bar draws on 'Exchange'; lock on 'स्थिर'; wave amplitude grows on 'परिवर्तन'; 'उदाहरण' pill",
        "music": "soft intro, piano + pads"},
    2: {"visual": "flow strip $ -> रु -> ₹ (×150, ÷1.6); equation card $1 USD = NPR 150; fraction NPR 150 / 1.6 = INR 93.75",
        "animation": "counter 0->150 on '150'; fraction bar draws on '/'; counter 0->93.75 on '93.75'",
        "music": "soft, slightly lifting"},
    3: {"visual": "USD/INR/NPR triangle; international market globe; INR and NPR sink; dashed USD-NPR cross edge; CROSS EXCHANGE RATE title",
        "animation": "INR drops on 'कमजोर'; NPR drops on 'स्वतः'; pulse ring on 'Affected'; dashed edge + title on 'Cross'",
        "music": "pulse and shaker enter"},
    4: {"visual": "'महँगी' pill; petroleum and electronics price cards with $ badges and rising bars; ₹ fluctuation line",
        "animation": "cards on their names; bars rise on 'बढ्नुमा'; fluctuation line draws on 'Fluctuation' with arrows to the cards",
        "music": "steady"},
    5: {"visual": "Impossible Trinity triangle (1 Fixed Exchange Rate, 2 Independent Monetary Policy, 3 Free Capital Movement); "
                  "Nepal's choice; NRB and RBI buildings",
        "animation": "edges draw on 'भन्छ'; vertices on each list item; 'एकैपटक तीनवटै ✕'; check on vertex 1 (Nepal's choice), "
                     "✕ on vertex 2 on 'पाउँदैन'; triangle shrinks up, banks appear, RBI -> NRB arrow on 'पछ्याउनुपर्ने'",
        "music": "fuller"},
    6: {"visual": "HYPOTHETICAL label; NPR 1 = INR 1; ₹1 = रु 1.60 -> 1.00 bar; 160 पैसा -> 100 पैसा; NPR +60 %; CURRENCY APPRECIATION",
        "animation": "equation on 'NPR'; bar shrinks 1.60->1.00 on '100'; 0->60 % counter with up arrow on '60%'; title on 'Currency'",
        "music": "brighter"},
    7: {"visual": "effect tabs 1-3; India->Nepal truck, price tag रु 160 -> रु 100, consumer; balance scale (फाइदा/घाटा); "
                  "Nepal->India truck, महँगो tag, buyer ✕, falling industry line; remittance ₹1000, रु 1600 -> रु 1000",
        "animation": "each element cued to its word (सस्तो, 160, 100, खुसीको, फाइदा, घाटा, महँगो, छाड्न, धराशायी, 1600, 1000)",
        "music": "most intense section"},
    8: {"visual": "(1.6 − 1) / 1.6 × 100% = 37.5 % ↓ with intermediate 0.6 ÷ 1.6 = 0.375",
        "animation": "numerator, fraction bar, denominator, ×100 %, intermediate, result counter in 0.4 s steps; result lands on '37.5'",
        "music": "held"},
    9: {"visual": "मुद्रा बलियो ≠ अर्थतन्त्र बलियो; KWD vs अमेरिका/चीन; four pillars PRODUCTION CAPACITY / PRODUCTIVITY / JOB CREATION / "
                  "TECHNOLOGY; needle-to-rice import dependence and exchange-rate dial; NPR = INR ? ✕; production & productivity bars, "
                  "coin on a real base, कृत्रिम अंक ✕; Pegging निरन्तरता vs परिवर्तन ?; Himalaya sunrise closing card",
        "animation": "all reveals on their words; closing card fades in after the last line; fade to black in the last 0.8 s",
        "music": "resolves to Fmaj9, 3 s fade"},
}


def main():
    st = load_json(ROOT / "subtitles_timeline.json")
    al = load_json(ROOT / "voice_alignment.json")
    segs = {r["segment_id"]: r for r in al["segments"]}
    scenes = []
    for w in G.WINS:
        sid = w["scene_id"]
        a, b = G.SCENE_SEGS[sid]
        seg_ids = list(range(a, b + 1))
        cue_ids = sorted({c for k in seg_ids for c in G.NS[k]["cue_ids"]})
        caps = [{"cue_id": c["cue"], "on": round(c["start"], 3), "off": round(c["end"], 3),
                 "words": [{"w": x, "t": round(t, 3)} for x, t in c["words"]]} for c in G.CAPTIONS if c["cue"] in cue_ids]
        terms = []
        for k in seg_ids:
            for word, t in G.SEGWORDS[k]:
                if re.search(r"[A-Za-z0-9%$=/↑↓]", word):
                    terms.append({"term": word, "t": round(t, 3), "segment_id": k})
        scenes.append({
            "scene_id": sid, "title": w["title"], "start": w["start"], "end": w["end"],
            "transition_in": "cut-in from black (0.4 s)" if sid == 1 else "0.45 s cross-dissolve",
            "transition_out": "0.8 s fade to black" if sid == 9 else "0.45 s cross-dissolve",
            "camera": "slow 2.2 % push-in over the scene",
            "narration": [{"segment_id": k, "start": segs[k]["actual_start"], "end": segs[k]["actual_end"],
                           "text": G.NS[k]["text"]} for k in seg_ids],
            "subtitle_cues": caps, "key_terms_and_numbers": terms, **DESIGN[sid]})
    checks = {"narration_inside_its_scene": all(
        s["start"] - 0.5 <= n["start"] and n["end"] <= s["end"] + 0.6 for s in scenes for n in s["narration"]
        if n["segment_id"] != 36),  # seg 36 deliberately spans the 7->8 cut
        "captions_do_not_overlap": all(a["end"] <= b["start"] + 1e-6 for a, b in zip(G.CAPTIONS, G.CAPTIONS[1:])),
        "speech_overlaps": al["speech_overlaps"]}
    save_json(ROOT / "master_timeline.json", {"duration_s": DURATION, "fps": 30, "resolution": "1696x956 (848x478 at 2x)",
                                              "voice": "cloned narrator voice (voice_alignment.json)",
                                              "checks": checks, "scenes": scenes})
    print(len(scenes), "scenes", checks)


if __name__ == "__main__":
    main()
