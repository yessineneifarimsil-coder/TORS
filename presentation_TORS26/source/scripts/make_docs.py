"""Write TORS26_Rehearsal.md and TORS26_Production_Notes.md from the scripts, the timing table, the animation
registry and the QA outputs. Run after build_deck.py, qa_package.py, qa_claims.py and render.py."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import FULL, SHORT, BACKUP, FR
from scenes import LABELS, SHORT as SHORT_LABELS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DELIV = os.path.dirname(ROOT)
B = os.path.join(ROOT, "build")
rows = json.load(open(os.path.join(B, "timing.json")))
amap = json.load(open(os.path.join(B, "animation_map.json")))
qa = json.load(open(os.path.join(B, "qa", "package_qa.json")))
claims_md = open(os.path.join(B, "qa", "claims.md")).read()
byl = {r["label"]: r for r in rows}

TITLES = {
 "s01": "When should an urban network switch routing policies?", "s02": "Same roads, same signals, two demand levels",
 "s03": "The policy is chosen before the trips begin", "s04": "Three established routing policies",
 "s05": "One controlled benchmark network", "s06": "Twenty-four contexts, all known in advance",
 "s07": "Six routing configurations, three paired seeds", "s08": "One score per context and policy: time and CO2",
 "s09": "Six selection methods, one evaluation", "s10": "SP leads at low demand, DTT at high demand",
 "s11": "The middle demand level has several winners", "s12": "Signal timing shifts the observed switch interval",
 "s13": "Within-grid test: hold out one context at a time", "s14": "Your turn: which policy would you activate?",
 "s15": "Switching recovers most of the decision headroom", "s16": "The physical gain is real and modest",
 "s17": "The simple rule: one fitted demand split per signal plan", "s18": "Two numbers match the tree's decision cost",
 "s19": "A harder test: hold out an entire demand level", "s20": "At an unseen high demand, the tree loses to fixed DTT",
 "s21": "Pooled over the three demand holdouts", "s22": "What transfers to another network",
 "s23": "A selector comes with a tested operating range", "s24": "The preferred policy depends on the regime",
 "A1": "Design, paired traffic and fair comparison", "A2": "Complete regime map, brackets, ties and uncertainty",
 "A3": "All six selection methods", "A4": "Demand-level transfer: folds, baselines and provenance",
 "A5": "Weights, criteria and the emission estimator", "A6": "Generalisation limits and next validation experiments"}

INITIAL = {
 "s01": "Title, authors, affiliations, logos and the dark network (O, D, 12 junctions). Static.",
 "s02": "Morph from 01: network stays anchored. 720 veh/h readout and the SP-vs-DTT journey caption; thin flow arrow.",
 "s03": "Stage 1 (inputs → selector → one of SP/DTT/TECO10, DTT ringed as example) and the scope line.",
 "s04": "SP card only.", "s05": "Complete network schematic with corridor labels and three counts. Static.",
 "s06": "Demand row labels and three empty demand bands.", "s07": "24 × 6 × 3 = 432, the three groups of configurations, seeds and pairing text.",
 "s08": "Complete scoring diagram. Static.", "s09": "All six rule rows with their available choices.",
 "s10": "Grid frame with 24 neutral cells and the legend.", "s11": "Morph from 10: 720 and 1,680 rows coloured, 1,200 row neutral.",
 "s12": "Morph from 11: the six lower-restriction cells slide out of the grid onto the demand axis (1 s); others fade.",
 "s13": "Morph from 12: neutral 24-cell grid; D009 slot marked by a dashed outline.",
 "s14": "Context card D009 and the three policy labels; no costs yet.", "s15": "Axis and gridlines; hindsight R5 at 0.",
 "s16": "Journey-time panel with both bars from zero.", "s17": "Root node 'signal plan?' and the caveat line.",
 "s18": "R2 and R4 cards with their available policies.", "s19": "Neutral grid; 1,680 row framed by a dashed band.",
 "s20": "Axis and the named fixed DTT row (0).", "s21": "Axis and named fixed DTT (0.03018).",
 "s22": "Procedure, re-estimated quantities and scope. Static.", "s23": "Demand axis with the three tested levels and 'not tested' zones.",
 "s24": "Dark close: network back, three take-aways, A1–A6 index. Static."}


_k = {}
for _lb, _a in amap.items():
    for _effs in _a["clicks"].values():
        for _e in _effs:
            _k.setdefault(_e["kind"], set()).add(_e["dur"])
_names = {"fade": "Fade", "wipe_left": "Wipe from left", "wipe_up": "Wipe from bottom", "appear": "Appear",
          "motion": "motion path"}
EFFECTS = "; ".join(f"{_names[k]} ({'/'.join(f'{d / 1000:g}' for d in sorted(v))} s)" for k, v in sorted(_k.items()))


def cues(t):
    """Sentence(s) spoken right after each [CLICK n]."""
    out = {}
    for m in re.finditer(r"\[CLICK (\d+)\]\s*(.*?)(?=\[CLICK \d+\]|$)", t):
        out[int(m.group(1))] = re.sub(r"\s*\[PAUSE\]\s*", " ", m.group(2)).strip()
    return out


def compress(names):
    """Group object names: 'g6_cell_D001'... -> 'g6_cell_D001…D024 (24)'."""
    groups = {}
    for n in names:
        k = re.sub(r"(D\d{3}|\d+)$", "#", n)
        groups.setdefault(k, []).append(n)
    parts = []
    for k, v in groups.items():
        parts.append(v[0] if len(v) == 1 else f"{v[0]}…{v[-1].split('_')[-1]} ({len(v)})")
    return ", ".join(parts)


def mmss(s):
    s = int(round(s)); return f"{s // 60}:{s % 60:02d}"


# ------------------------------------------------------------------ rehearsal
R = ["# TORS’26 rehearsal script", "",
     "IC_TORS’26, submission 769337. *Regime-Dependent Selection of Urban Routing Policies: Decision Value and "
     "Generalisation Limits in a Signalised Network.*", "",
     "Two routes use the same 30-slide master file, `TORS26_Conference_Animated.pptx`:", "",
     "- **Full route, 11:00**: slides 01–24, custom show *Full talk 11:00*.",
     "- **Short route, 7:30**: custom show *Short route 7:30* (slides " + ", ".join(l[1:] for l in SHORT_LABELS) + ").",
     "  Every build on these slides still plays, so the short script has a cue for each click.", "",
     "Notation: **[CLICK n]** = the n-th click on that slide; **[PAUSE]** = two to three seconds of silence. "
     "Say *S-P*, *D-T-T* and *TECO-ten* letter by letter. Spoken numbers are rounded; the slides carry the exact values.", "",
     "**Timing basis.** The times below are estimates, not a measured rehearsal: 110 spoken words per minute, plus 1 s per "
     "click, 2.5 s per pause and 1.5 s per slide change. Rehearse aloud with a stopwatch twice. If the full route overruns, "
     "shorten slides 05, 07 and 08 first (their content is repeated on 06, A1 and A5); keep the transfer result "
     "(slide 20) and the scope statement (slides 22–23) in both routes.", ""]
tf = rows[-1]["full_end"]; ts = [r for r in rows if r["short_end"]][-1]["short_end"]
R += [f"Estimated totals: full route **{mmss(tf)}** ({sum(r['full_words'] for r in rows)} words, "
      f"{sum(r['clicks_full'] for r in rows)} clicks); short route **{mmss(ts)}** "
      f"({sum(r['short_words'] for r in rows)} words, {sum(r['clicks_short'] for r in rows)} clicks).", ""]
R += ["## 1. Full route, 11:00", "", "| Slide | Title | Clicks | Words | Time | Ends at |", "|---|---|---:|---:|---:|---:|"]
for r in rows:
    R.append(f"| {r['label'][1:]} | {TITLES[r['label']]} | {r['clicks_full']} | {r['full_words']} | {mmss(r['full_s'])} | "
             f"{mmss(r['full_end'])} |")
R.append("")
for lb in LABELS[:24]:
    r = byl[lb]
    R += [f"### {lb[1:]} · {TITLES[lb]}  ({mmss(r['full_s'])}, ends {mmss(r['full_end'])})", "", FULL[lb], ""]
R += ["## 2. Short route, 7:30", "", "| Slide | Title | Clicks | Words | Time | Ends at |", "|---|---|---:|---:|---:|---:|"]
for lb in SHORT_LABELS:
    r = byl[lb]
    R.append(f"| {lb[1:]} | {TITLES[lb]} | {r['clicks_short']} | {r['short_words']} | {mmss(r['short_s'])} | "
             f"{mmss(r['short_end'])} |")
R += ["", "Not in the short route: " + ", ".join(l[1:] for l in LABELS[:24] if l not in SHORT_LABELS) +
      ". Their essentials are folded into slides 06 (network, runs, score), 13 (fair test), 15 (physical gain), "
      "18 (the two splits), 20 (whole-level holdout) and 23 (procedure and scope).", ""]
for lb in SHORT_LABELS:
    r = byl[lb]
    R += [f"### {lb[1:]} · {TITLES[lb]}  ({mmss(r['short_s'])}, ends {mmss(r['short_end'])})", "", SHORT[lb], ""]
R += ["## 3. Question slides A1–A6 (20–30 s answers)", "",
      "Reach them from the small teal pill on the related talk slide, or from the A1–A6 index on slide 24. "
      "Each question slide has a ‹ back link to its talk slide and an A1–A6 bar to move between answers.", ""]
for a in LABELS[24:]:
    q, ans = BACKUP[a]
    R += [f"### {a} · {TITLES[a]}", "", f"*Likely question:* {q}", "", ans, ""]
R += ["## 4. Delivery notes", "",
      "- **Slide 02**: let 447.5 s and 6.3 s register (pause) before the question appears.",
      "- **Slide 14**: ask the room, wait three seconds, then click. The costs appear together; the regret gap last.",
      "- **Slide 15**: say “share of decision headroom” every time you say 79.9%. It is not a 79.9% cut in time or CO2.",
      "- **Slide 18**: keep “same observed cost in 24 of 24” separate from “lowest-cost choice in 21 of 24”.",
      "- **Slide 20**: pause after the tree’s value; it is the result the talk was built to test.",
      "- If you are behind at slide 13, use the short-route sentences for 16–18 and skip 21 (pooled values are in A4).", ""]
R += ["## 5. Explications en français (préparation)", ""]
for k, v in FR:
    R += [f"**{k}.** {v}", ""]
open(os.path.join(DELIV, "TORS26_Rehearsal.md"), "w").write("\n".join(R))

# ------------------------------------------------------------------ production notes
MAP_OLD = [("01 Title", "01", "kept; network redrawn, logos and alt text kept"),
           ("02 Outline", "—", "removed as a slide; replaced by the section label and six-dot progress indicator on every "
            "talk slide and the A1–A6 index on slide 24"),
           ("03 Same network, two demand levels", "02", "now a Morph continuation of the title network (sequence 1)"),
           ("04 Policy choice before the trip", "03", "two-stage diagram kept"),
           ("05 Three routing policies", "04", "TECO10 allowance added as a schematic band"),
           ("06 Simulated network", "05", "schematic redrawn from manuscript settings"),
           ("07 24 traffic contexts", "06", "grid built progressively (sequence 2)"),
           ("08 Pairing of simulations", "07", "six configurations vs decision portfolio made explicit"),
           ("09 Score", "08", "formula diagram"),
           ("— (new)", "09", "R0–R5 rule ladder introduced before results (brief: explain the two sets of six early)"),
           ("10 SP low / DTT high", "10", "same grid, rows revealed"),
           ("11 Middle demand", "11", "Morph; six tie markers on the correct cells"),
           ("12 Signal timing shifts the switch interval", "12", "Morph: lower-restriction cells move onto the demand axis (sequence 3)"),
           ("13 Regret schematic", "14", "replaced by the real D009 example with observed costs (sequence 5)"),
           ("14 Testing one context at a time", "13", "Morph; D009 with its replications moves out (sequence 4)"),
           ("15 Switching cuts regret + 16 What 79.9% measures", "15", "merged: zero-based bars, bracket and 79.9% (sequence 6)"),
           ("17 Difference per vehicle", "16", "physical gains, separate panels, bars from zero"),
           ("18 One split per signal plan", "17", "two branches, central-restriction exception"),
           ("19 Two splits match the tree", "18", "24/24 equal cost vs 21/24 lowest cost kept apart (sequence 7)"),
           ("20 Testing without a demand level", "19", "same grid, high-demand row moves out (sequence 4)"),
           ("21 Tree loses at 1,680", "20", "three comparators with exact labels (sequence 8)"),
           ("22 Fixed comparators", "21", "pooled values with baseline definitions"),
           ("23 What can transfer", "22", "procedure vs re-estimated quantities, scope line"),
           ("24 Tested operating range", "23", "three sampled points; fallback marked as untested"),
           ("25 Close", "24", "opening network returns; answer to the question"),
           ("26–31 Backup A1–A6", "A1–A6", "rebuilt; return links; A4 provenance corrected (see §7)")]

P = ["# TORS’26 production notes", "",
     "Deck: `TORS26_Conference_Animated.pptx` (30 slides: 24 talk + A1–A6). Static version: "
     "`TORS26_Conference_Static.pdf` (final build state of every slide). Generated reproducibly from `source/` "
     "(see §10).", "",
     "## 1. Inputs and provenance", "",
     "- **Source deck** (31 slides): preserved unchanged as `source_original/TORS26_Routing_Policy_Selection (2)_ORIGINAL.pptx`.",
     "- **Final manuscript: not supplied** with the brief, and not found in the repository under this title. The closest "
     "archived drafts (`routing_regime_study/SUPERVISOR_PACKAGE/FINAL_MANUSCRIPT/main.tex`, `routing_regime_study/final/`) "
     "have other titles and no author block. Scientific values therefore come from the archived run table "
     "(`routing_regime_study/analysis/runs.csv`, 432 runs, copied to `source/data/runs.csv`) and were recomputed by "
     "`source/scripts/verify_numbers.py`; a few backup values come from the archived drafts (listed in §8).",
     "- **Authors and affiliations** are taken from the supplied deck: *Mohamed Yessine Naifar ¹ ², Ahmed Frikha ¹, "
     "Nadir Farhi ²*; ¹ OLID Laboratory, ISGIS, University of Sfax; ² COSYS-GRETTIA, Université Gustave Eiffel. "
     "**Please check against the final manuscript before presenting**: another manuscript in this repository (a "
     "different study, `paper/manuscript.tex`) spells the first author “Mohamed Yassine Neifar”. Nothing was changed "
     "on that basis.",
     "- **Logos**: the four PNGs embedded in the source deck (OLID, ISGI Sfax, University of Sfax, Université Gustave "
     "Eiffel COSYS), reused with their alt text. No other images; no stock or generated imagery.",
     "- **Schematics** (labelled as such on the slides): the network (slide 05, drawn from the manuscript settings: 3 × 4 mesh, "
     "400 m × 300 m spacing, corridor speeds 40/50/60 km/h with 1/1/2 lanes, three restriction sites, four background "
     "streams), the entry queue on slide 02, the route sketch on slide 03 and the TECO10 allowance bars on slide 04. "
     "No trajectory replay: no archived trajectories were used, so no movement implies recorded vehicles.", "",
     "## 2. Source mapping (31 → 30 slides)", "", "| Source slide | New slide | Change |", "|---|---|---|"]
P += [f"| {a} | {b} | {c} |" for a, b, c in MAP_OLD]
P += ["", "## 3. Design system", "",
      "- **Palette**: navy `12283A` (dark bookends 01, 02, 24; titles), light ground `F7F9FA`, teal `1B7F79` for the "
      "selector, navigation and recovered headroom, coral `C2503A` for caveats, uncertainty and held-out data.",
      "- **Policy encodings, fixed throughout**: SP purple `6D4C9F` circle; DTT amber `B87A12` triangle; TECO10 green "
      "`4F8A2B` diamond. The selector is teal and always written (“selector”, “R2”, “R4”), never a policy symbol.",
      "- **Type**: Cambria titles (34 pt talk, 32 pt backup), Calibri text: explanations 20–26 pt, figure labels 17–24 pt, "
      "grid identifiers 11 pt, sources 11 pt in footers. Backup slides use 14–17 pt for dense answers.",
      "- **Navigation**: active section label top-left, six-dot progress indicator and `NN / 24` top-right on talk slides; "
      "`A1`–`A6` bar on question slides; teal pills link talk slides to their backup; ‹ back links return.",
      "- **Sections** (PowerPoint sections): Question, Benchmark, Regimes, Decision value, Transfer, Conclusion, "
      "Questions (A1–A6).",
      "- **Opening composition study**: `source/build/prototype_opening_A_vs_B.jpg`. A (network-led, one anchored network, "
      "demand changes, delays beside it) was chosen over B (two half-size network panels, one per policy): A keeps the "
      "720 → 1,680 step visible in one scene, keeps the network twice as large for the back of the room, and returns "
      "unchanged on slide 24. B would also need a DTT route to show, and no archived trajectories support one.", "",
      "## 4. Signature sequences", "",
      "| # | Brief item | Slides | Implementation |", "|---|---|---|---|",
      "| 1 | Opening network and demand | 01 → 02 | Morph keeps O, D and the 12 junctions fixed (`!!net_*`). Click 1 ≈ 0:40: 1,680 veh/h, thicker flow, schematic queue. Click 2: SP 447.5 s / DTT 6.3 s cards with the SP central-corridor highlight. [PAUSE]. Click 3: the question. |",
      "| 2 | Context grid | 06, 10, 11, 13, 19 | Built by demand → restriction → signal plan (2 clicks). The same geometry carries the winner map (10–11), within-grid validation (13) and the demand holdout (19). |",
      "| 3 | Signal-plan effect | 11 → 12 | Morph moves the six lower-restriction cells (`!!cell_D007/15/23/08/16/24`, with their symbols, labels and tie marks) onto the demand axis; brackets wipe in, balanced then arterial. |",
      "| 4 | Validation | 13, 19 | Click 1 on 13 moves D009 and its three replication dots out of the grid (motion path, 1 s); a dashed slot stays. Slide 19 moves the whole 1,680 row out; a dashed band marks what training lacks. |",
      "| 5 | Audience decision (D009) | 14 | Pause prompt; click 1 rings DTT (“R2 and R4 choose DTT”); click 2 the three observed costs together on one zero-based axis; click 3 the 0.02389 gap, drawn to scale, with its subtraction. |",
      "| 6 | Decision value | 15–16 | Zero-based bars grow (wipe up); bracket labelled 0.03018 → 0.00606 and “79.9% of decision headroom recovered”; physical gains on slide 16 only. |",
      "| 7 | R2 and R4 | 17–18 | Two branches with fitted splits 960 / 1,440 and the central exception; R4 card shows three outputs. “Same observed cost in 24 / 24” and “21 / 24 lowest-cost choices” are separate lines; the three tied name differences come last. |",
      "| 8 | High-demand holdout | 19–21, 24 | Exact comparator labels (named fixed DTT; tree selector R4; fixed TECO10 = best fixed policy on the two training levels). Slide 24 brings back the opening network. |",
      "", "## 5. Animation map", "",
      f"Main talk: **{qa['main_talk_clicks']} click steps** on slides 01–24; no automatic advance anywhere; question slides "
      "have no builds. Effects used: " + EFFECTS + ". Slide transitions: Fade 0.4 s, Morph 0.7–1.0 s (slides 02, 11, 12, 13; Fade fallback for PowerPoint "
      "versions without Morph). No exit effects: later objects cover earlier ones, so the final state of each slide is "
      "complete and identical to the PDF page. Object names below are the names in PowerPoint’s Selection Pane.", ""]
for lb in LABELS[:24]:
    a = amap[lb]
    kind, dur = a["transition"]
    P += [f"### {lb[1:]} · {TITLES[lb]}", "",
          f"- Transition: {kind.capitalize()} {dur / 1000:.1f} s. Initial state: {INITIAL[lb]}"]
    cu = cues(FULL[lb])
    for k in sorted(a["clicks"], key=int):
        effs = a["clicks"][k]
        kinds = sorted({e["kind"] for e in effs})
        durs = sorted({e["dur"] for e in effs})
        last = max(e["delay"] + e["dur"] for e in effs)
        P.append(f"- **Click {k}** ({', '.join(kinds)}; {'/'.join(str(d / 1000) for d in durs)} s; "
                 f"complete after {last / 1000:.1f} s): {compress([e['name'] for e in effs])}. "
                 f"Spoken: “{cu.get(int(k), '')}”")
    if not a["clicks"]:
        P.append("- No clicks.")
    P.append("")
P += ["### Morph pairing (checked in the package)", "", "| Slide | Matched `!!` objects | Only on previous slide (fade out) | Only on this slide (fade in) |",
      "|---|---:|---:|---:|"]
for lb, d in qa["slides"].items():
    if d["morph"]:
        P.append(f"| {lb[1:]} | {d['morph']['matched']} | {d['morph']['only_previous']} | {d['morph']['only_this']} |")
P += ["", "No object that Morph matches carries an entrance effect on the destination slide (checked automatically).", "",
      "## 6. Fonts, media and playback dependencies", "",
      "- Fonts: **Cambria** and **Calibri** (shipped with Microsoft Office on Windows and macOS). Theme fonts are set to "
      "the same pair. The PDF was rendered by LibreOffice, which substitutes the metric-compatible **Caladea** and "
      "**Carlito**; line breaks therefore match PowerPoint closely but small differences are possible.",
      "- Media: four PNG logos only. No video, audio, web links or external files: the deck runs offline.",
      "- Requires PowerPoint 2019 / Microsoft 365 for Morph; older versions show the Fade fallback with identical end states.",
      "- **Reduced motion / static fallback**: present `TORS26_Conference_Static.pdf` (every slide in its complete final "
      "state, same evidence). PowerPoint’s *Set Up Slide Show → Show without animation* is not recommended and was not "
      "tested: without animation the two motion-path objects (slides 13 and 19) would stay in the grid.", "",
      "## 7. Scientific checks and decisions", "",
      "- All 75 numerical claims on the slides were matched against recomputed values (`source/build/qa/claims.md`, 75 / 75 OK).",
      "- Within-context time–CO2 correlation recomputed from the run table: mean r = 0.956 (slide A5 says 0.96).",
      "- **A4 provenance, corrected wording.** The brief states the reported reconstruction uses veh/s and that an earlier "
      "archive lists the original cross-validation code and predictions as unavailable. This repository does contain the "
      "archived analysis script (`routing_regime_study/analysis/results.py`, demand entered as veh/h ÷ 1000) and its results "
      "file (fold choices, no predicted costs). `source/scripts/verify_unit_sensitivity.py` reproduces identical values "
      "with veh/s and with thousands of veh/h (pooled 0.07649) and 0.27864 / 0.15059 with raw veh/h. The slide states "
      "both facts and does not claim the unit was chosen in advance.",
      "- Spoken numbers are rounded (e.g. “thirty-one grams”, “zero point one five”); slide values are exact. 30.71 g is "
      "kept as published (not 30.72).",
      "- D009 regret (0.02389) is drawn at true scale on the cost axis, so the coral segment is narrow; the exact "
      "subtraction is printed beside it.",
      "- The fallback on slide 23 is presented as an implication to validate, not a tested result.", "",
      "## 8. Values taken from archived drafts (not recomputable from the run table alone)", "",
      "| Value | Slide | Source |", "|---|---|---|",
      "| weight sweep 78.1–81.7%, no selector decision changes, hindsight change only D011 | A5 | `routing_regime_study/final/src/p6b.tex` table *Sensitivity checks*; FINAL_MANUSCRIPT §4 |",
      "| P95 changes 2 / 24, distance 0 / 24, stopped time 2 / 24 | A5 | same table |",
      "| WAPE 14.71%, bias −0.32% (−0.315%), 232-run probe best in 3 of 8 panels, 21.62% vs 10% screen | A5 | FINAL_MANUSCRIPT `main.tex` (emission estimator paragraph) |",
      "| seed-block 60.8 / 67.7 / 90.2%; training-only scaling 79.8% | A6 | `p6b.tex` / FINAL_MANUSCRIPT robustness paragraph |",
      "", "## 9. Checks performed", "",
      "| Check | Tool | Result |", "|---|---|---|",
      "| OOXML schema, relationships, content types | pptx skill `validate.py` | passed, both decks |",
      "| 30 slides; unique shape IDs and `!!` names per slide; timing and build targets exist; no auto-advance; motion paths end on the slide | `qa_package.py` | 0 problems |",
      f"| Click steps vs script cues (full and short) | `qa_package.py` | all slides match; {qa['main_talk_clicks']} main-talk clicks |",
      "| Internal links resolve; each A-slide reachable from a talk slide and has a return link | `qa_package.py` | passed |",
      "| Custom shows *Full talk 11:00* (01–24) and *Short route 7:30* resolve to the intended slides | `qa_package.py` | passed |",
      "| Sections cover all 30 slides once | `qa_package.py` | passed |",
      f"| LibreOffice import of the animated deck | pptx → odp | {qa['libreoffice_roundtrip']['on_click_groups']} click groups and {qa['libreoffice_roundtrip']['motion_paths']} motion paths imported, 30 pages |",
      "| Every slide rendered and inspected at presentation scale (labels, wrapping, alignment, contrast, glyphs) | LibreOffice → PDF → PNG | fixed: wrapped titles and labels, hidden queue on 02, shadow artefacts, a fallback glyph in the slide 08 title |",
      "| Intermediate build states and Morph previews | `build/storyboard_*.jpg` | reviewed: opening, context grid, D009, headroom, R2/R4, holdout |",
      "| Claims vs recomputed data | `qa_claims.py` | 75 / 75 |",
      "| PDF contains the final state of all 30 slides | rendered from the final-state build | 30 pages |",
      "| Timing | word count model | full 10:58, short 7:18 (estimates) |", "",
      "### Not run: live PowerPoint playback (pending)", "",
      "Microsoft PowerPoint is not available in this Linux environment, and no desktop PowerPoint connection was exposed, "
      "so **no slideshow was played**. Still to test, in PowerPoint slideshow mode, on the presentation computer:", "",
      "1. Morph on slides 02, 11, 12 and 13 (object matching, 0.7–1.0 s timing, the six cells moving onto the axis on 12).",
      "2. The two motion paths (D009 tray on 13, 1,680 row on 19): end positions and smoothness.",
      "3. Every click in order on slides 02–23 (34 steps), including With-Previous delays.",
      "4. Both custom shows from start to end, and that the short show’s notes match.",
      "5. Teal pills, A1–A6 bar, ‹ back links and the slide 24 index in slideshow mode.",
      "6. Presenter view: notes readable; fonts Cambria/Calibri present; projector contrast.",
      "The Morph previews in `source/build/storyboard_morph_*.jpg` are a linear interpolation made here for review; they "
      "approximate, but do not reproduce, PowerPoint’s rendering.", "",
      "### Tools", "",
      "Used: the Anthropic `pptx` skill (validation, LibreOffice rendering), python-pptx with hand-written OOXML for "
      "timing, Morph, sections and custom shows, Pillow for contact sheets. Not available in this session: Superdesign, "
      "Remotion, Deckary, desktop PowerPoint. Canva, Figma, Gamma and Moda connectors were available but not used: the "
      "deck contains unpublished results, and the brief requires explicit authorisation before sharing them; the "
      "design exploration was done locally instead.", "",
      "## 10. Rubric (self-assessment after the checks above)", "",
      "| Criterion | Score /5 | Evidence | Remaining limitation |", "|---|---:|---|---|",
      "| Scientific accuracy | 5 | 75 / 75 claims recomputed; ties, uncertainty markers and comparator labels checked | author spelling to confirm; A5–A6 values from drafts |",
      "| Audience comprehension | 4 | one message per slide; two sets of six explained before results; D009 worked example | slide 09 is dense for a first view |",
      "| Visual hierarchy | 4 | consistent header, encodings and grid; dark bookends | slides 07–08 and 16 are text-led |",
      "| Projection legibility | 4 | titles 34 pt, labels ≥ 17 pt on talk slides | grid IDs and footers at 11 pt are deliberately secondary; backup text 14–17 pt |",
      "| Animation purpose | 4 | 34 steps, each tied to a spoken cue; no exit effects | live playback not yet verified |",
      "| Timing | 4 | estimates 10:58 and 7:18 | full route is close to 11:00; needs a timed rehearsal |",
      "| Technical reliability | 4 | validator, package QA, LibreOffice import | PowerPoint playback pending |", "",
      "## 11. Rebuild", "",
      "From `presentation_TORS26/source/` (Python 3.11, python-pptx 1.0.2, lxml, Pillow, numpy, scikit-learn; "
      "LibreOffice and poppler for rendering):", "",
      "```bash", "python3 scripts/verify_numbers.py .          # runs.csv -> data/numbers.json",
      "python3 scripts/verify_unit_sensitivity.py    # A4 sensitivity -> data/unit_sensitivity.json",
      "python3 scripts/build_deck.py                 # decks, states, timing, animation map",
      "python3 scripts/qa_package.py && python3 scripts/qa_claims.py",
      "python3 scripts/render.py                     # PDF, PNG, contact sheet, storyboards",
      "python3 scripts/prototypes.py                 # opening composition study", "python3 scripts/make_docs.py", "```", "",
      "Scripts: `pptlib.py` (drawing + animation layer), `scenes.py` (the 30 slides), `notes.py` (scripts and backup "
      "answers), `build_deck.py`, `render.py`, `qa_*.py`, `make_docs.py`. Assets: `assets/` (logos), `data/` (run table and "
      "derived numbers).", ""]
open(os.path.join(DELIV, "TORS26_Production_Notes.md"), "w").write("\n".join(P))
print("wrote rehearsal and production notes")
