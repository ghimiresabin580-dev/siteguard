"""Phase 2b: verified subtitle timeline -> subtitles_timeline.json

VERIFIED holds the on-screen text of every screen as read by eye from the full-resolution
screen grabs (data/screens/sNNN.png). Tesseract's raw reading is kept as `original_text`
(OCR), the eye-verified reading is `corrected_text`. Word appearance times come from the
measured pixel onsets in data/ocr_raw.json, matched to the verified words by fuzzy alignment;
words OCR missed get times interpolated between matched neighbours (flagged `interp`).
"""
import difflib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

VERIFIED = {
    1: "तर यहाँनेर एउटा रोचक कुरा बुझ्न जरुरी",
    2: "नेपालले भारतीय रुपैयाँसँगको Exchange Rate स्थिर राखेको",
    3: "छ, तर अमेरिकी डलरसँगको हाम्रो सम्बन्ध भने",
    4: "परिवर्तन भइरहन्छ।",
    5: "यसलाई एउटा उदाहरणबाट बुझौँ।",
    6: "मानौँ, $1 USD = NPR 150",
    7: "NPR 150 / 1.6 = INR 93.75",
    8: "यसको अर्थ के हो भने,",
    9: "यदि अन्तर्राष्ट्रिय बजारमा भारतीय रुपैयाँ डलरको तुलनामा",
    10: "कमजोर भयो भने नेपाली रुपैयाँ पनि डलरको",
    11: "तुलनामा स्वतः कमजोर हुन्छ।",
    12: "हामीले केही नगरे पनि हाम्रो मुद्राको मूल्य",
    13: "भारतीय रुपैयाँसँगको स्थिर Exchange Rate मार्फत Affected हुन्छ।",
    14: "यसलाई Technically Cross Exchange Rate भनिन्छ।",
    15: "यसको प्रत्यक्ष असर हाम्रो महँगीमा पर्छ।",
    16: "हामीले डलरमा किन्ने पेट्रोलियम पदार्थ वा इलेक्ट्रोनिक्स",
    17: "सामानको मूल्य बढ्नुमा कहिलेकाहीँ भारतीय मुद्राको Fluctuation",
    18: "पनि जिम्मेवार हुन्छ।",
    19: "यहाँ एउटा गहिरो सिद्धान्त आउँछ,",
    20: "जसलाई अर्थशास्त्रीहरु 'Impossible Trinity' वा 'Trilemma' भन्छन्।",
    21: "यो सिद्धान्तले",
    22: "भन्छ कुनै पनि देशले एकैपटक तीनवटा कुरा हासिल",
    23: "गर्न सक्दैन:",
    24: "1. Fixed Exchange Rate",
    25: "2.",
    26: "Independent Monetary Policy",
    27: "3.",
    28: "Free Capital Movement",
    29: "नेपालले भारतसँग Exchange Rate स्थिर राख्ने बाटो",
    30: "रोजेको छ,",
    31: "जसका कारण नेपाल राष्ट्र बैंकले आफ्ना कतिपय",
    32: "मौद्रिक निर्णयहरु स्वतन्त्र रूपमा लिन पाउँदैन।",
    33: "हामीले धेरै हदसम्म भारतीय रिजर्भ बैंकका नीतिहरुलाई",
    34: "पछ्याउनुपर्ने बाध्यता छ",
    35: "अब फर्कौँ हाम्रो सुरुको प्रश्नमा के होला त",
    36: "NPR 1 = INR 1",
    37: "भयो भने?",
    38: "अहिले 1 भारतीय रुपैयाँको लागि 160 पैसा",
    39: "तिर्ने हामीले अब केवल 100 पैसा तिरे",
    40: "पुग्छ।",
    41: "यसको मतलब नेपाली रुपैयाँको मूल्य",
    42: "60% ↑",
    43: "यसलाई Currency Appreciation भनिन्छ।",
    44: "यसको पहिलो असर:",
    45: "भारतबाट आउने सामान सस्तो हुनेछ!",
    46: "जुन सामानलाई पहिले 160 रुपैयाँ पर्थ्यो, अब",
    47: "त्यो 100 रुपैयाँमै उपलब्ध हुनेछ",
    48: "हामी जस्तो उपभोक्ताका लागि यो निकै खुसीको कुरा हो।",
    49: "तर, अर्थतन्त्रमा एउटाको फाइदा अर्कोको घाटा बन्न",
    50: "सक्छ।",
    51: "यसको दोस्रो र गम्भीर असर:",
    52: "नेपालबाट भारत निर्यात हुने सामानहरु भारतीय बजारमा",
    53: "महँगो हुनेछन्।",
    54: "जब हाम्रा उत्पादन महँगो हुन्छन्, भारतीय ग्राहकले",
    55: "ती सामान किन्न छाड्न सक्छन्।",
    56: "यसले गर्दा नेपालको उद्योगधन्दा र निर्यात क्षेत्र",
    57: "धराशायी हुन सक्छ।",
    58: "तेस्रो असर:",
    59: "भारतमा काम गर्ने नेपालीहरूलाई पर्नेछ।",
    60: "पहिले 1000 भारु पठाउँदा घरमा 1600 रुपैयाँ",
    61: "पुग्थ्यो भने अब केवल 1000 रुपैयाँ मात्र",
    62: "पुग्नेछ।",
    63: "रेमिट्यान्समा आश्रित लाखौँ परिवारको आम्दानी एकै झट्कामा",
    64: "(1.6-1) / 1.6 * 100% = 37.5 % ↓",
    65: "अन्त्यमा, हामीले बुझ्नैपर्ने एउटा तितो सत्य के",
    66: "हो भने मुद्रा बलियो हुनु र अर्थतन्त्र बलियो",
    67: "हुनु एउटै कुरा होइन।",
    68: "कुवेतको दिनार संसारकै महँगो मुद्रा हो,",
    69: "तर यसको मतलब यो होइन कि कुवेत",
    70: "अमेरिका वा चीनभन्दा शक्तिशाली छ।",
    71: "वास्तविक आर्थिक शक्ति मुद्राको मूल्यले होइन, देशको",
    72: "Production Capacity",
    73: "Productivity",
    74: "रोजगारी सिर्जना र प्रविधिले निर्धारण गर्छ।",
    75: "यदि हामीले देशभित्र केही उत्पादन गर्दैनौँ",
    76: "सियोदेखि चामलसम्मका लागि अरूकै भर पर्नुपर्छ भने,",
    77: "केवल विनिमय दर परिवर्तन गरेर हामी धनी",
    78: "बन्न सक्दैनौँ।",
    79: "त्यसैले, आजको वास्तविक प्रश्न नेपाली रुपैयाँलाई भारु",
    80: "बराबर कसरी बनाउने?",
    81: "भन्ने होइन।",
    82: "वास्तविक प्रश्न त यो हो नेपालको उत्पादन",
    83: "र उत्पादकत्वलाई कसरी यति बलियो बनाउने,",
    84: "गर्दा हाम्रो मुद्राको मूल्य कुनै कृत्रिम अंकमा",
    85: "होइन, वास्तविक आर्थिक आधारमा बलियो बनोस्?",
    86: "तपाईँलाई के लाग्छ, नेपालले अहिलेको यो",
    87: "Exchange Rate (Pegging) लाई निरन्तरता दिनुपर्छ कि",
    88: "परिवर्तन गर्ने बेला आयो?",
    89: "आफ्नो तर्कसहित तल कमेन्टमा लेख्नुहोला।",
}

# screens whose reading needs a human look (kept verbatim, nothing inserted)
REVIEW = {
    1: "Sentence reads 'बुझ्न जरुरी' with no following 'छ' on screen; kept verbatim.",
    84: "Screen starts with 'गर्दा' right after '…बनाउने,'; a joining word (e.g. 'जसले') may have been "
        "spoken but is not on screen. Not inserted.",
    36: "Hypothetical parity shown as an equation; the sentence continues on screen 37.",
}

SCENES = [  # (scene_id, title, first_screen, last_screen)
    (1, "Currency comparison setup", 1, 5),
    (2, "USD/NPR calculation", 6, 7),
    (3, "Cross Exchange", 8, 14),
    (4, "Inflation and price impact", 15, 18),
    (5, "Impossible Trinity", 19, 34),
    (6, "NPR 1 = INR 1 hypothetical", 35, 43),
    (7, "Economic consequences", 44, 63),
    (8, "Percentage calculation", 64, 64),
    (9, "Real economic strength and productivity", 65, 89),
]


def scene_of(n):
    return next(s for s in SCENES if s[2] <= n <= s[3])


def visual_context(text):
    if re.search(r"[=/*%↑↓]", text) and len(re.sub(r"[^ऀ-ॿ]", "", text)) < 3:
        return "formula / number card (gold numerals)"
    if re.fullmatch(r"\d\.", text.strip()):
        return "numbered list marker"
    if not re.search(r"[ऀ-ॿ]", text):
        return "English term card"
    return "kinetic Devanagari text, word-by-word reveal, key word enlarged in gold"


def norm(w):
    return re.sub(r"[^\wऀ-ॿ$%.]", "", w).lower()


def align(verified_words, ocr_words):
    a = [norm(w) for w in verified_words]
    b = [norm(w["text"]) for w in ocr_words]
    times = [None] * len(a)
    # greedy monotone alignment by similarity
    j0 = 0
    for i, w in enumerate(a):
        best, bj = 0.0, None
        for j in range(j0, min(len(b), j0 + 4)):
            r = difflib.SequenceMatcher(None, w, b[j]).ratio()
            if r > best:
                best, bj = r, j
        if bj is not None and best >= 0.45:
            times[i] = (ocr_words[bj]["appear"], round(best, 2))
            j0 = bj + 1
    return times


def main():
    raw = json.load(open(ROOT / "data" / "ocr_raw.json", encoding="utf-8"))
    screens = {s["screen"]: s for s in raw["screens"]}
    cues = []
    for n, text in VERIFIED.items():
        s = screens[n]
        ocr_words = s.get("words", [])
        vw = text.split()
        tm = align(vw, ocr_words)
        # interpolate gaps
        known = [(i, t[0]) for i, t in enumerate(tm) if t]
        words = []
        for i, w in enumerate(vw):
            if tm[i]:
                words.append({"w": w, "t": tm[i][0], "src": "measured"})
            else:
                prev = max([k for k in known if k[0] < i], default=(None, s["start"]), key=lambda k: k[0] if k[0] is not None else -1)
                nxt = min([k for k in known if k[0] > i], default=(None, s["end"] - 0.3), key=lambda k: k[0])
                pi = prev[0] if prev[0] is not None else -1
                ni = nxt[0] if nxt[0] is not None else len(vw)
                t = prev[1] + (nxt[1] - prev[1]) * (i - pi) / (ni - pi)
                words.append({"w": w, "t": round(t, 2), "src": "interp"})
        # monotone
        for i in range(1, len(words)):
            words[i]["t"] = max(words[i]["t"], words[i - 1]["t"])
        ocr_text = " ".join(w["text"] for w in sorted(ocr_words, key=lambda w: (w["box"][1] // 30, w["box"][0])))
        matched = sum(1 for t in tm if t)
        sc = scene_of(n)
        cues.append({
            "cue_id": n,
            "start_time": s["start"],
            "end_time": s["end"],
            "first_word_time": words[0]["t"] if words else s["start"],
            "original_text": ocr_text,
            "corrected_text": text,
            "correction_verified": "read by eye from data/screens/s%03d.png" % n,
            "English_terms": re.findall(r"[A-Za-z][A-Za-z']+(?: [A-Z][a-z]+)*", text.replace("'", "")),
            "numerical_values": re.findall(r"\d+(?:[.,]\d+)?%?", text),
            "visual_context": visual_context(text),
            "scene_id": sc[0],
            "target_voice_duration": round(s["end"] - (words[0]["t"] if words else s["start"]), 2),
            "confidence": "high" if matched >= 0.6 * len(vw) else "medium (OCR weak on this screen; text verified visually)",
            "words": words,
            "manual_review": REVIEW.get(n),
        })
    out = {
        "source": "source/video_1.mp4 (part_a.mp4 + part_b.mp4 joined, stream copy)",
        "duration_s": 246.489,
        "method": "10 fps text-pixel tracking for screen/word timing, Tesseract 5 (nep+eng) OCR, "
                  "every screen verified by eye at full resolution",
        "scenes": [{"scene_id": a, "title": b, "screens": [c, d], "start": screens[c]["start"],
                    "end": screens[d]["end"] if d != 89 else 246.489} for a, b, c, d in SCENES],
        "cues": cues,
    }
    json.dump(out, open(ROOT / "subtitles_timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    meas = sum(w["src"] == "measured" for c in cues for w in c["words"])
    tot = sum(len(c["words"]) for c in cues)
    print(f"{len(cues)} cues, {tot} words, {meas} with measured onset ({meas / tot:.0%}), "
          f"{sum(1 for c in cues if c['manual_review'])} flagged for review")


if __name__ == "__main__":
    main()
