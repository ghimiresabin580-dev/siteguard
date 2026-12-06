"""Stage 7: build timeline.json from the aligned narration.

Scene boundaries are NOT the approximate ranges from the brief: every scene is tied to
transcript segment ids, and its start/end are computed from the measured phrase timestamps
(transcript.json). Animation cues inside scenes reference individual word cues
(word_timestamps.json) — see generate_graphics.py.
"""
from config import ROOT, load_json, save_json

LEAD = 0.30       # scene starts fading in this long before its first spoken word
OVERLAP = 0.45    # cross-dissolve length between consecutive scenes

SCENES = [
    dict(id="1", segments=[1, 2, 3, 4], draw="hook",
         concept="Hypothetical currency parity (Rs 1 = ₹1)",
         visual="Cinematic open on a Himalayan ridge with a slow sunrise ('भोलि बिहान'); NPR and INR coins face "
                "each other with a pulsing '?', then glide together and lock into equality. Large animated 1 : 1.",
         overlays=["कल्पना गर्नुस् / भोलि बिहान… (kicker)", "1 : 1", "Rs 1 (Nepal) = ₹1 (India)",
                   "काल्पनिक परिस्थिति · HYPOTHETICAL", "के होला?"],
         animation="Coins scale-in (ease-out-back) in the first 0.7 s for an immediate hook; glide-in on the "
                   "equation phrase; flash ring on lock; 1:1 scale-up; question replaces sub-line.",
         transition_in="open from dark", music="Fade-in 2 s; sparse piano + pads; ducked under voice"),
    dict(id="2", segments=[5], draw="imports",
         concept="Indian imports would become cheaper",
         visual="Three product cards revealed exactly as each is named: clothing, gadgets, groceries. Prices "
                "count down from Rs 160 to Rs 100 on 'एक्कासि सस्तो' with a -37.5% badge.",
         overlays=["IMPORTS FROM INDIA · भारतबाट आयात", "लुगा / ग्याजेट / खाद्यान्न", "Rs 160 → Rs 100",
                   "Example footnote (₹100 item; before duties/transport)"],
         animation="Card fade+slide-up per keyword; numeric counter; strike-through draw; badge pop.",
         transition_in="cross-dissolve", music="Ducked; bed swells in the 0.5 s pause after"),
    dict(id="3", segments=[6], draw="remittance",
         concept="Remittance from Nepali workers in India",
         visual="India node with a worker icon and a ring of small figures ('लाखौँ'), Nepal node with home "
                "icon; a gold arc draws India→Nepal and coins flow along it. REMITTANCE title, then the "
                "value question: ₹10,000 = Rs 16,000 today vs Rs 10,000 at 1:1.",
         overlays=["भारतमा काम गर्ने नेपाली", "REMITTANCE", "₹10,000 → आज Rs 16,000 | 1:1 मा Rs 10,000?"],
         animation="Staggered figure reveal; arc line-draw; looping coin particles; panel slide-up.",
         transition_in="cross-dissolve", music="Ducked"),
    dict(id="4", segments=[7], draw="overnight",
         concept="Does a stronger currency make a country rich overnight?",
         visual="Economic balance scale: exchange rate on one pan vs production & productivity on the other; "
                "the rate ticks 1.60→1.00 but the scale tips toward real production. Moon icon for 'रातारात'.",
         overlays=["EXCHANGE RATE · विनिमय दर", "रातारात धनी बन्छौँ त?",
                   "मुद्राको मूल्य ≠ राष्ट्रको सम्पत्ति"],
         animation="Beam rotation with ease-in-out; counter; question slide-in; ≠ line reveal.",
         transition_in="cross-dissolve", music="Ducked; swell in the ~0.8 s pause before scene 5"),
    dict(id="5", segments=[8, 9, 10], draw="beyond",
         concept="Economics beyond simple currency conversion",
         visual="A currency-converter widget (₹100 ⇄ Rs 160) on 'Currency Conversion'; on 'तर' it collapses "
                "into a hub that sprouts four connected nodes: Economic History, International Trade, Global "
                "Economics, Complex Principles — each revealed on its spoken word.",
         overlays=["Currency Conversion / मुद्रा रूपान्तरण", "BEYOND CONVERSION · यसको पछाडि",
                   "आर्थिक इतिहास", "अन्तर्राष्ट्रिय व्यापार", "विश्व अर्थतन्त्र", "जटिल सिद्धान्त"],
         animation="Typewriter title; widget→hub morph; bezier line-drawing; travelling pulses.",
         transition_in="cross-dissolve", music="Shaker/pulse enter (~26 s); ducked"),
    dict(id="5b", segments=[11], draw="roadmap",
         concept="Roadmap of the explainer",
         visual="Three chapter cards: 01 Exchange Rate, 02 Currency Peg, 03 Trade Ties.",
         overlays=["WHAT WE'LL COVER · आजको विषय", "01 विनिमय दर", "02 मुद्रा पेग", "03 व्यापारिक सम्बन्ध"],
         animation="Staggered card reveal on 'रोचक / सरल / बुझ्ने'; connecting line draws.",
         transition_in="cross-dissolve", music="Ducked"),
    dict(id="6", segments=[12, 13, 14], draw="rate",
         concept="Current NPR–INR exchange rate",
         visual="Chapter 01 title; stylised INR and NPR currency cards with ₹1 = Rs 1.60; then a worked "
                "conversion: ₹100 card → ×1.60 arrow → Rs counter rolls to 160 on the spoken '160'.",
         overlays=["01 · विनिमय दर / EXCHANGE RATE", "₹1 = Rs 1.60",
                   "Source: Nepal Rastra Bank fixed rate (₹100 = Rs 160.00 buy / 160.15 sell)",
                   "₹100 × 1.60 = Rs 160"],
         animation="Cards slide in from both sides; = pops; counter 0→160 synced to 'त्यसको मूल्य 160'.",
         transition_in="chapter cross-dissolve", music="Ducked; swell in pause at ~59.3 s"),
    dict(id="7a", segments=[15], draw="peg",
         concept="Currency peg",
         visual="NPR and INR coins joined by a chain that locks on 'स्थिर'; a flat 1.60 line from 1993 to "
                "today; then the CURRENCY PEG title reveal.",
         overlays=["NPR / INR", "1993 देखि स्थिर: ₹1 = Rs 1.60", "ECONOMICS", "CURRENCY PEG",
                   "मुद्रा पेग · स्थिर विनिमय दर प्रणाली"],
         animation="Chain line-draw; lock pop + flash; chart line-draw; title wipe reveal.",
         transition_in="chapter cross-dissolve", music="Ducked; slightly brighter arrangement from 60 s"),
    dict(id="7b", segments=[16, 17, 18], draw="why",
         concept="Why peg to INR and not USD/EUR?",
         visual="Large 'किन?'; then $, ₹, € coins — ₹ highlighted when 'भारतीय' is spoken, $ and € light up "
                "with question badges on 'डलर' and 'युरो'.",
         overlays=["किन? / WHY?", "किन भारतीय रुपैयाँसँग?", "USD / INR / EUR"],
         animation="Scale-in question; coin highlight/dim states; badge pops.",
         transition_in="cross-dissolve", music="Ducked"),
    dict(id="7c", segments=[19], draw="tiesmap",
         concept="Reasons: family (roti-beti) and trade ties; open border",
         visual="Schematic dot-map of Nepal and northern India (city nodes at true coordinates; no political "
                "outline drawn). The open border draws as a dashed line; looping arcs for family ties; "
                "trade flows along real border crossings (Nepalgunj, Bhairahawa, Birgunj, Biratnagar).",
         overlays=["रोटीबेटी · पारिवारिक सम्बन्ध", "व्यापार", "1950 शान्ति तथा मैत्री सन्धि · खुला सिमाना"],
         animation="West→east dot reveal; dashed border draw; animated flow dashes.",
         transition_in="chapter cross-dissolve", music="Ducked"),
    dict(id="8a", segments=[20], draw="tiesmap",
         concept="India is Nepal's largest trading partner",
         visual="Map continues; India brightens and a #1 TRADE PARTNER badge pops; trade flows intensify.",
         overlays=["#1 TRADE PARTNER / व्यापारिक साझेदार"],
         animation="Badge pop (ease-out-back); particle density up.",
         transition_in="continuous (same map layer)", music="Ducked"),
    dict(id="8b", segments=[21], draw="goods",
         concept="From kitchen essentials to development materials",
         visual="Kitchen goods (pot, LPG cylinder, grain sack) and construction materials (crane, bricks) "
                "above a road where trucks cross the border gate from India into Nepal.",
         overlays=["भान्सादेखि विकाससम्म", "भान्साका सामान", "निर्माण सामग्री", "भारत / नेपाल"],
         animation="Icon groups reveal on 'भान्सादेखि' / 'विकासका आयोजना'; continuous truck motion; flow arrows.",
         transition_in="cross-dissolve", music="Ducked; swell in 1.1 s pause at ~89.3 s"),
    dict(id="8c", segments=[22], draw="pillars",
         concept="Open border, employment and tourism link the two economies",
         visual="Three pillars (open border, employment, tourism) then two interlocking rings (Nepal/India) "
                "that slide together on 'एकअर्कासँग जोडिएका'.",
         overlays=["खुला सिमाना", "रोजगारी", "पर्यटन", "Interconnected economies"],
         animation="Card reveals; cards shrink up; rings slide and interlock with gold overlap glow.",
         transition_in="cross-dissolve", music="Ducked"),
    dict(id="8d", segments=[23], draw="stability",
         concept="A fixed rate reduces uncertainty and risk",
         visual="A volatile exchange-rate line smooths into a flat, stable line on 'स्थिर राख्दा'; badges "
                "'अनिश्चितता ↓' and 'जोखिम ↓' appear on their words.",
         overlays=["STABILITY · स्थिरता", "अस्थिर दर → स्थिर दर · ₹1 = Rs 1.60", "अनिश्चितता ↓", "जोखिम ↓"],
         animation="Line-draw then amplitude morph; colour shift coral→gold; badge pops.",
         transition_in="cross-dissolve", music="Ducked"),
    dict(id="8e", segments=[24], draw="closing",
         concept="Closing: stability makes economic transactions easier",
         visual="Sunrise over the Himalayan ridge (bookending the opening), locked NPR–INR coins, closing line.",
         overlays=["स्थिरता, सहज कारोबार", "Stability that keeps trade moving"],
         animation="Glow rise; coins lock; title slide; gentle final dim.",
         transition_in="cross-dissolve", music="3 s fade-out to silence at the end"),
]


def main():
    tr = load_json(ROOT / "transcript.json")
    segs = {s["id"]: s for s in tr["segments"]}
    dur = tr["duration_s"]
    out = []
    for i, sc in enumerate(SCENES):
        first, last = segs[sc["segments"][0]], segs[sc["segments"][-1]]
        start = 0.0 if i == 0 else max(0.0, first["start"] - LEAD)
        out.append({**sc, "speech_start": first["start"], "speech_end": last["end"], "start": round(start, 2)})
    for i, sc in enumerate(out):
        sc["end"] = round(out[i + 1]["start"] + OVERLAP, 2) if i + 1 < len(out) else round(dur, 3)
        sc["narration"] = " ".join(segs[s]["text"] for s in sc["segments"])
        sc["assets"] = ["procedural vector graphics (gfx.py)", "fonts: Mukta (Devanagari), Poppins (Latin)"]
        sc["transition_out"] = "cross-dissolve %.2fs" % OVERLAP if i + 1 < len(out) else "gentle dim at end"
    save_json(ROOT / "timeline.json", {
        "video": {"width": 1696, "height": 956, "fps": 30, "duration_s": dur,
                  "aspect_ratio": "848:478 (original, rendered at 2x)"},
        "timing_source": "transcript.json phrase timestamps (VAD-snapped) + word_timestamps.json cues",
        "global_overlays": ["Nepali narration captions (phrase chunks, bottom safe area)",
                            "chapter tag (top-right) from 01", "thin progress bar (top)"],
        "audio": {"voice": "voice_clean.wav", "music": "bg_music.wav",
                  "mix": "final_audio.wav (sidechain-ducked bed)"},
        "scenes": out})
    for sc in out:
        print(f"{sc['id']:>3} {sc['start']:7.2f}-{sc['end']:7.2f}  {sc['draw']:<10} {sc['concept']}")


if __name__ == "__main__":
    main()
