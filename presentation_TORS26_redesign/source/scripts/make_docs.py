"""Write TORS26_Redesign_Rehearsal.md and TORS26_Redesign_Production_Notes.md into the output directory.
Run after build_deck.py, render.py, qa_package.py, qa_claims.py, qa_titles.py, make_pdf.py and prototypes.py."""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import FULL, SHORT, BACKUP, FR
from scenes import PHYS, TALK, ANNEX, SHORT as SHORT_LABELS, STOPS, ANNEX_TITLE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTDIR = os.path.dirname(ROOT)
B = os.path.join(ROOT, "build")
rows = json.load(open(os.path.join(B, "timing.json")))
amap = json.load(open(os.path.join(B, "animation_map.json")))
qa = json.load(open(os.path.join(B, "qa", "package_qa.json")))
claims_last = open(os.path.join(B, "qa", "claims.md")).read().strip().splitlines()[-1]
title_last = open(os.path.join(B, "qa", "title_fit.md")).read().strip().splitlines()[-1]
byl = {r["label"]: r for r in rows}
md5 = lambda p: hashlib.md5(open(p, "rb").read()).hexdigest()

TITLES = {
 "s01": "Cover", "s02": "Outline", "s03": "Same network, different demand",
 "s04": "One policy per episode, one route per departure", "s05": "One controlled signalised network",
 "s06": "Three routing objectives, chosen once per episode", "s07": "Twenty-four contexts, all known before the episode",
 "s08": "Same traffic, six routing configurations", "s09": "One score per context and policy: time and CO2",
 "s10": "Four reference points for choosing a policy", "s11": "SP leads at 720, DTT at 1,680; the middle is mixed",
 "s12": "Signal timing shifts where the order changes", "s13": "R2: signal plan first, then one demand split",
 "s14": "Within-grid test: one context out, 23 to fit", "s15": "Your turn: which policy would you activate?",
 "s16": "A selector recovers 79.9% of the decision headroom", "s17": "The physical gain is real and modest",
 "s18": "Two splits match the tree’s decision cost", "s19": "A harder test: hold out a whole demand level",
 "s20": "At an unseen 1,680 veh/h, the tree loses to fixed DTT", "s21": "Pooled over three demand holdouts",
 "s22": "What the evidence covers, and what comes next", "s23": "The preferred policy depends on the regime",
 "s24": "Thank you for your attention", **{a: f"{a} · {t}" for a, t in ANNEX_TITLE.items()}}
INITIAL = {
 "s01": "Logo band, event label, full title, authors and affiliations, network line drawing. Static.",
 "s02": "Morph from 01: the cover’s O–D line becomes the route; six numbered stops with labels. Static.",
 "s03": "Morph from 02: the route becomes the network’s central corridor; dark field; 720 veh/h, thin flow arrow.",
 "s04": "Level 1: three inputs converge on the selector, one policy for the episode (DTT ringed); contribution line.",
 "s05": "Complete network schematic, corridor labels, legend and four counts. Static.",
 "s06": "SP card with its route sketch on a mini network.",
 "s07": "Demand row labels and three empty bands; the 432-run line.",
 "s08": "Context → six configurations → three seeds each; paired-seed card; 24 decision cases. Static.",
 "s09": "Cost assembly with units, references and weights. Static.",
 "s10": "Four methods with inputs and the policies each can output. Static.",
 "s11": "Grid with 24 neutral cells and the legend.",
 "s12": "Morph from 11: the six lower-restriction cells slide onto two strips over one demand axis.",
 "s13": "Root ‘signal plan?’, balanced branch with its split and observed interval; caveat line.",
 "s14": "Neutral grid; D009 with three replication dots; empty test region.",
 "s15": "Context card (1,200 veh/h, no restriction, balanced) and the three policy labels; prompt to choose.",
 "s16": "Axis, fixed-DTT bar (0.03018), and the grouped physical summary (−13.00 s, −30.71 g).",
 "s17": "Both physical panels with zero-based bars. Static.",
 "s18": "R2 card (two branches, 960 / 1,440, outputs SP/DTT) and R4 card (three outputs).",
 "s19": "Grid with the 1,680 row framed; empty test band.",
 "s20": "Training levels stated; named fixed DTT at 0 on the common axis.",
 "s21": "Three pooled bars and the two comparator definitions. Static.",
 "s22": "Demand axis: three fitting levels, two validation levels (144 runs), untested zones and next steps. Static.",
 "s23": "Three findings, the network with its regime labels, scope line. Static.",
 "s24": "Morph from 23: the network’s O–D line becomes the closing line; thank-you text, logos, A1–A6 index. Static."}


def cues(t):
    return {int(m.group(1)): re.sub(r"\s*\[PAUSE\]\s*", " ", m.group(2)).strip()
            for m in re.finditer(r"\[CLICK (\d+)\]\s*(.*?)(?=\[CLICK \d+\]|$)", t)}


def compress(names):
    g = {}
    for n in names:
        g.setdefault(re.sub(r"(D\d{3}|\d+)$", "#", n), []).append(n)
    return ", ".join(v[0] if len(v) == 1 else f"{v[0]}…{v[-1].split('_')[-1]} ({len(v)})" for v in g.values())


def mmss(s):
    s = int(round(s)); return f"{s // 60}:{s % 60:02d}"


tf = rows[-1]["full_end"]; ts = [r for r in rows if r["short_end"]][-1]["short_end"]
# =================================================================== rehearsal
R = ["# TORS’26 rehearsal script (redesigned deck)", "",
     "IC_TORS’26, submission 769337 · *Regime-Dependent Selection of Urban Routing Policies: Decision Value and "
     "Generalisation Limits in a Signalised Network*", "",
     "File: `TORS26_Conference_Redesigned.pptx`. Slide numbers below are the visible numbers (`01 / 24` … `24 / 24`, "
     "`A1` … `A6`). Physically, A1–A6 sit between 23 and 24 and are **hidden**: the ordinary slideshow and both custom "
     "shows go from 23 straight to 24.", "",
     "- **Full route, 11:00**: custom show *Full talk 11:00* (01–24).",
     "- **Short route, 7:30**: custom show *Short route 7:30* (" + ", ".join(l[1:] for l in SHORT_LABELS) + ").",
     "", "**[CLICK n]** is the n-th click on the slide; **[PAUSE]** is two to three seconds of silence. Say *S-P*, "
     "*D-T-T* and *TECO-ten* letter by letter. Spoken numbers are rounded; slides carry exact values.", "",
     "**Timing is estimated, not measured live**: 110 spoken words per minute, plus 1 s per click, 2.5 s per pause "
     "and 1.5 s per slide change. Rehearse twice aloud with a stopwatch and trim slides 05, 08 or 17 first if the full "
     "route runs long.", "",
     f"Estimated totals: full route **{mmss(tf)}** ({sum(r['full_words'] for r in rows)} words, "
     f"{sum(r['clicks_full'] for r in rows)} clicks; target 10:15–10:30) · short route **{mmss(ts)}** "
     f"({sum(r['short_words'] for r in rows)} words, {sum(r['clicks_short'] for r in rows)} clicks; target 6:45–7:00).", "",
     "## 1. Full route", "", "| Slide | Title | Clicks | Words | Time | Ends at |", "|---|---|---:|---:|---:|---:|"]
R += [f"| {r['label'][1:]} | {TITLES[r['label']]} | {r['clicks_full']} | {r['full_words']} | {mmss(r['full_s'])} | "
      f"{mmss(r['full_end'])} |" for r in rows]
R.append("")
for lb in TALK:
    r = byl[lb]
    R += [f"### {lb[1:]} / 24 · {TITLES[lb]}  ({mmss(r['full_s'])}, ends {mmss(r['full_end'])})", "", FULL[lb], ""]
R += ["## 2. Short route", "", "| Slide | Title | Clicks | Words | Time | Ends at |", "|---|---|---:|---:|---:|---:|"]
R += [f"| {lb[1:]} | {TITLES[lb]} | {byl[lb]['clicks_short']} | {byl[lb]['short_words']} | {mmss(byl[lb]['short_s'])} | "
      f"{mmss(byl[lb]['short_end'])} |" for lb in SHORT_LABELS]
R += ["", "Skipped: " + ", ".join(l[1:] for l in TALK if l not in SHORT_LABELS) + ". Their essentials are carried by "
      "07 (network, paired seeds, 432 runs), 14 (the methods compared), 15 (eligible outputs), 16 (physical gains), "
      "18 (both fitted splits), 20 (whole-level holdout) and 23 (scope).", ""]
for lb in SHORT_LABELS:
    r = byl[lb]
    R += [f"### {lb[1:]} / 24 · {TITLES[lb]}  ({mmss(r['short_s'])}, ends {mmss(r['short_end'])})", "", SHORT[lb], ""]
R += ["## 3. Question slides A1–A6 (20–30 s answers)", "",
      "Open them from the A1–A6 row on slide 24, or from the small teal pill on the related talk slide. On each annex, "
      "**‹ back** returns to the slide you came from (PowerPoint *last slide viewed*) and **closing 24 ›** jumps to the "
      "thank-you slide. In the PDF, both go to the last page, and the outline has a *24 · Thank you* bookmark.", ""]
for a in ANNEX:
    q, ans = BACKUP[a]
    R += [f"### {a} · {ANNEX_TITLE[a]}", "", f"*Likely question:* {q}", "", ans, ""]
R += ["## 4. Delivery notes", "",
      "- **03**: let 447.5 s and 6.3 s sit on screen before the question appears.",
      "- **15**: ask the room, wait three seconds, then click. The three costs appear together; the regret bracket last.",
      "- **16**: say “share of decision headroom” with 79.9%; the physical summary on the right stays visible throughout.",
      "- **18**: keep “same observed cost in 24 of 24” separate from “21 of 24 lowest-cost choices”.",
      "- **20**: pause after the tree’s value; this is the limit the talk was built to test.",
      "- Presenting from the PDF: use the bookmark *24 · Thank you* or click the “23 / 24” number on page 23 to skip "
      "the annex pages.", "", "## 5. Notes de préparation (français)", ""]
for k, v in FR:
    R += [f"**{k}.** {v}", ""]
open(os.path.join(OUTDIR, "TORS26_Redesign_Rehearsal.md"), "w").write("\n".join(R))

# =================================================================== production notes
MAP = [("01 title (logos below the title, dark)", "01 Cover", "logo band on top, full title, authors, affiliations; network drawing beside the title"),
       ("— (agenda implicit in the header)", "02 Outline", "new standalone outline: six-stop route; stop labels reused as chapter markers"),
       ("02 demand contrast", "03 Same network, different demand", "same anchored network; delays on one common 0–500 s axis"),
       ("03 two decisions", "04", "contribution sentence added"),
       ("05 network", "05", "nearly full-width schematic, four counts"),
       ("04 three policies", "06", "route sketches on mini networks; TECO10 limit drawn against the fastest estimated time"),
       ("06 context grid", "07", "same build; 432-run line for the short show"),
       ("07 configurations and seeds", "08", "connected experiment diagram"),
       ("08 score", "09", "units and dimensionless result added"),
       ("09 R0–R5 ladder", "10", "reduced to fixed DTT, R2, R4, hindsight; full ladder in A3"),
       ("10 + 11 regime map", "11", "one slide, three clicks: low/high rows, middle row, six cells highlighted"),
       ("12 signal timing", "12", "Morph onto two strips of one axis; paired demand markers; central exception"),
       ("17 two splits", "13", "branching rule; fitted splits shown apart from observed intervals"),
       ("13 one context held out", "14", "‘23 fit + 1 test’, test region"),
       ("14 D009", "15", "eligible outputs of R2 and R4 shown; true-scale bracket for 0.02389"),
       ("15 headroom", "16", "same bracket style for 0.03018 → 0.00606; grouped physical summary"),
       ("16 physical gain", "17", "baseline, selector and hindsight means; measured cohort"),
       ("18 R2 vs R4", "18", "both fitted values on the slide; 24/24 equal cost vs 21/24 lowest cost kept apart"),
       ("19 whole-level holdout", "19", "same vocabulary as 14: ‘16 fit + 8 test’"),
       ("20 1,680 holdout", "20", "training levels stated on the slide"),
       ("21 pooled", "21", "comparator definitions as two boxes"),
       ("23 operating range + 22 transfer", "22", "merged: three sampled points, untested zones, next tests"),
       ("24 conclusion + thanks", "23 Conclusion", "findings, network, scope line"),
       ("— (thanks shared the conclusion)", "24 Thank you", "dedicated closing: exact thank-you line, O–D line, logos, A1–A6 index"),
       ("A1–A6", "A1–A6", "short titles (‘A4 · Demand holdouts and baselines’); hidden; back + closing links"),
       ("A6 scope (first redesign)", "A6 Intermediate-demand validation", "replaced by the 144-run extension with frozen selectors; scope now on 22")]
P = ["# TORS’26 redesign · production notes", "",
     "Output directory: `presentation_TORS26_redesign/`. Deliverables: `TORS26_Conference_Redesigned.pptx`, "
     "`TORS26_Conference_Redesigned_Static.pdf`, `TORS26_Redesign_Rehearsal.md`, this file, and "
     "`TORS26_Redesign_source.zip` (code, assets, data, provenance, build states). Inputs are copied unchanged in "
     "`inputs/`.", "",
     "## 1. Sources and verification", "",
     "| Input | Use | Note |", "|---|---|---|",
     "| `IC 7  TORS presentation.pptx` (64 slides) | top logo row (1), Outline (7), circular callouts and connectors (13–14), process diagram (22), thank-you screen (64) | rendered and inspected |",
     "| `PhD Progress Presentation.pptx` (66 slides) | agenda on slide 2, corner page numbers, diagrams (3–6), progressive build keeping earlier steps (50–64) | rendered and inspected |",
     f"| `TORS26_Conference_Animated.pptx` | scientific content, notes, Q&A | identical to the previous build (md5 {md5(os.path.join(OUTDIR, 'inputs', 'TORS26_Conference_Animated.pptx'))}) |",
     "| run table `data/runs.csv` (432 runs) | every central number, recomputed | `scripts/verify_numbers.py`, `scripts/verify_unit_sensitivity.py` |", "",
     "**Final manuscript: not supplied, and not in the repository under this title.** Author and affiliation lines are "
     "taken from the TORS’26 deck: *Mohamed Yessine Naifar ¹ ², Ahmed Frikha ¹, Nadir Farhi ²*; ¹ OLID Laboratory, "
     "ISGIS, University of Sfax, Tunisia; ² COSYS-GRETTIA, Université Gustave Eiffel, France. The IC 7 deck spells the "
     "presenter “Mohamed Yessine NAIFAR” (consistent); the PhD deck spells “Mohamed Yassine Naifar”, and another "
     "manuscript in the repository (a different study) “Mohamed Yassine Neifar”. **Please confirm the spelling against "
     "the final manuscript before presenting.** Event details shown are limited to “IC_TORS’26 · Submission 769337”; no "
     "date or venue was verifiable, so none is shown.", "",
     "**Logos** (original proportions; each placed in its own clear space):", "",
     "| Logo | File used | Source |", "|---|---|---|"]
for f, src in (("logo_sfax.png", "IC 7 / PhD decks (187 × 205 px, larger than the TORS’26 copy)"),
               ("logo_isgi.png", "TORS’26 deck (900 × 592 px)"), ("logo_olid.png", "IC 7 / PhD decks (422 × 272 px, transparent)"),
               ("logo_eiffel.png", "TORS’26 deck (800 × 239 px, COSYS department lockup)")):
    P.append(f"| {f[5:-4]} | `assets/{f}` (md5 {md5(os.path.join(ROOT, 'assets', f))}) | {src} |")
P += ["", "No other images. The network drawings are editable schematics redrawn from the manuscript settings; the queue on "
      "03 and the route sketches on 04 and 06 are labelled schematic or illustrative. No trajectory replay is used.", "",
      "## 2. Source mapping (current deck → redesign)", "", "| Current | Redesign | Change |", "|---|---|---|"]
P += [f"| {a} | {b} | {c} |" for a, b, c in MAP]
P += ["", "## 3. Selected design prototypes", "",
      "All comparisons are rendered at the same size in `source/build/prototype_*.jpg`; rejected variants are in "
      "`source/build/prototypes/alternatives.pptx`.", "",
      "| Sequence | Compared | Chosen | Reason |", "|---|---|---|---|",
      "| Cover | current 01 · new 01 (light, logo band) · variant B (dark, no network) | new 01 | logos read best on the light band; the network drawing ties the cover to 02–03 and 23–24 |",
      "| Outline | current (header dots only) · new 02 route · variant B vertical roadmap | new 02 | the O→D route is the network’s own geometry and carries into 03 by Morph; the vertical roadmap breaks that link |",
      "| Opening | current 02 · new 03 | new 03 | the same network fills the width; 447.5 s and 6.3 s share one 0–500 s axis, so the difference is seen, not read |",
      "| Analytical sequence | current 11 → 12 · new 11 (click 3) → 12 | new | the six cells are marked in the grid before they move; paired demand markers show where the order changes; the central exception is drawn on the same axis |",
      "| Conclusion and closing | current 24 · new 23 + 24 | new | the thanks gets its own slide with the exact line; the O–D line carries over from 23 by Morph |", "",
      "## 4. Design system", "",
      "- 16:9, 13.33 × 7.5 in; 0.6 in side margins; title band 0.62–1.47 in; footer line 7.04 in.",
      "- Paper-like field `F7F6F1` with navy ink `12283A`; dark field only for the demand hook (03). Teal `1B7F79` for the "
      "selector, route and navigation; coral `C2503A` for test data, regret and exceptions.",
      "- Policies: **SP violet circle, DTT amber triangle, TECO10 green diamond**, always with a written label, so they read "
      "in greyscale. Ties: small diamond in the cell corner. Unresolved SP–DTT margins: dashed coral outline.",
      "- Type: Cambria titles (34–40 pt; 58 pt closing), Calibri text (essential copy 19–24 pt, analytical labels "
      "17–22 pt; references and secondary annotations 11–15 pt). " + title_last,
      "- Numbering: fixed lower-right on every slide (`01 / 24` … `24 / 24`, `A1` … `A6`). Chapter marker top-left with "
      "the six outline stops; the full agenda only on 02.",
      "- Physical order 01–23, A1–A6 (hidden), 24. Sections: Opening, 1 Problem … 6 Conclusion, Annex, Closing.", "",
      "## 5. Animation and click map", "",
      f"**{qa['main_talk_clicks']} click steps** in the full route (budget 20–30), 23 in the short route. All builds are "
      "manual (no After-Previous chains, no auto-advance). Effects: Fade 0.5 s; Wipe from left 0.5–0.8 s; Wipe from "
      "bottom 0.8 s; motion paths 1.0 s. Transitions: Fade 0.4 s; Morph 0.9–1.0 s on 02, 03, 12 and 24. No exit effects, "
      "so every final state is complete and matches its PDF page. Names are those in PowerPoint’s Selection Pane.", ""]
for lb in TALK:
    a = amap[lb]
    kind, dur = a["transition"]
    P += [f"### {lb[1:]} / 24 · {TITLES[lb]}", "", f"- {kind.capitalize()} {dur / 1000:.1f} s · initial state: {INITIAL[lb]}"]
    cu = cues(FULL[lb])
    for k in sorted(a["clicks"], key=int):
        effs = a["clicks"][k]
        last = max(e["delay"] + e["dur"] for e in effs)
        P.append(f"- **Click {k}** ({', '.join(sorted({e['kind'] for e in effs}))}; complete after {last / 1000:.1f} s): "
                 f"{compress([e['name'] for e in effs])}. Spoken: “{cu.get(int(k), '')}”")
    if not a["clicks"]:
        P.append("- No clicks.")
    P.append("")
P += ["### Morph pairs and their predecessors (checked in the package)", "",
      "| Slide | Show | Predecessor | Matched `!!` objects |", "|---|---|---|---:|"]
for lb, lst in qa["morph_predecessors"].items():
    for d in lst:
        P.append(f"| {lb[1:]} | {d['show']} | {d['predecessor'][1:]} | {d['matched_objects']} |")
P += ["", "Slide 14 and 20 use Fade because their predecessor differs between the two shows (13 / 12 and 19 / 18).", "",
      "## 6. Comparison with the baseline deck", "",
      "| Element | Baseline | Redesign |", "|---|---|---|",
      "| Cover | dark; title is a question; logos in a strip under the text | logo band on top; full paper title; network drawing beside it |",
      "| Outline | none (six header dots) | standalone route with six numbered stops; stop labels reused on every slide |",
      "| Main diagram | network in the left two-thirds | nearly full-width network with four counts and a legend row |",
      "| Worked result (D009) | costs and a coral sliver | eligible outputs of R2/R4 first, costs on one axis, true-scale bracket with its value attached; same bracket style on 16 |",
      "| Closing | thanks shared the conclusion slide | separate conclusion (23) and closing (24) with the exact line, logos and A1–A6 index |",
      "| Numbering | top-right `NN / 24` | fixed lower-right on all 30 slides, including cover and closing |",
      "| Annex | visible after 24 | hidden, physically before 24; both shows end on 24 |", "",
      "## 7. Fixes made after rendering", "",
      "- Visual: outline stop 6 overlapped D (stops respaced); 13 title wrapped (shortened); observed-interval labels on 13 "
      "wrapped (shortened); order-change labels on 12 overlapped cells (shortened); regret pill and formula on 15 "
      "collided (moved); eligible-set caption on 15 touched the card (moved); A3 table pushed into the tiles (columns "
      "and tiles resized); 07 run line wrapped into the footer (shortened); mini-network O/D letters clipped on 06 "
      "(smaller type); 09 title used a fallback glyph for CO₂ (true subscript); queue label on 03 overlapped the dots "
      "(moved); cover and closing logos enlarged.",
      "- Timing: first scripts estimated 8:48 and 4:54; both were extended on content slides to 10:18 and 6:46.", "",
      "## 8. Checks performed", "",
      "| Check | Result |", "|---|---|",
      "| pptx skill `validate.py` on both decks | passed |",
      f"| Package QA (`qa_package.py`): 30 slides, physical order, annexes hidden, IDs and animation node IDs unique, timing and build targets present, click counts = script cues (full and short), numbers lower-right on all 30 slides, ‘Outline’ on 02, exact thank-you text on 24, logos above the title on 01, links (talk → annex, A1–A6 bar, back = last viewed, closing 24), custom shows end on 24, Morph predecessors, sections, notes | {len(qa['problems'])} problems |",
      f"| LibreOffice import (pptx → odp) | {qa['libreoffice_import']['on_click_groups']} click groups, {qa['libreoffice_import']['motion_paths']} motion paths, 30 pages, hidden pages {qa['libreoffice_import']['hidden_pages']} |",
      f"| Claims vs recomputed data (`qa_claims.py`) | {claims_last} |",
      f"| Title fit with Caladea/Carlito (`qa_titles.py`) | {title_last} A4 title: one line. |",
      "| Every final slide rendered and inspected; key initial and intermediate builds rendered (`storyboard_*.jpg`) | done; fixes in §7 |",
      "| Static PDF | 30 pages in physical order, thank-you page last, chapter bookmarks with a *24 · Thank you* entry, 63 internal links incl. a jump from page 23 to page 30; fonts embedded (Caladea/Carlito) |", "",
      "### Pending: live PowerPoint playback", "",
      "Desktop PowerPoint is not available in this environment and no PowerPoint connection was exposed. **No animation "
      "was verified in desktop PowerPoint.** Rendered previews (LibreOffice stills, build-state snapshots and the linear "
      "Morph previews `storyboard_morph_*.jpg`) are design checks, not observed playback. To test on the presentation "
      "computer, in both custom shows and in the ordinary slideshow:", "",
      "1. Morph 01→02, 02→03 (light to dark), 11→12 (six cells onto two strips), 23→24.",
      "2. The motion paths on 14 (D009 and its three dots) and 19 (the 1,680 row and its label).",
      "3. All 25 clicks in order; holds long enough to read; no build fires on its own.",
      "4. 23 → 24 skips the hidden annexes; A1–A6 links from 24 and from the teal pills; ‹ back (last slide viewed) and "
      "closing 24 inside each custom show.",
      "5. Presenter view notes; Cambria/Calibri present; contrast on the projector.", "",
      "## 9. Scientific notes", "",
      "- 79.9% is the share of decision headroom, `(0.03018 − 0.00606) / 0.03018`; physical changes are shown separately "
      "with their own units (−13.00 s, −3.06%; −30.71 g, −2.68%); 30.71 g is kept as published.",
      "- R2’s splits (960 / 1,440 veh/h) are drawn apart from the observed change intervals; the slide states that no "
      "tested demand equals either split. The equality convention of the archived rule was not displayed.",
      "- A4 provenance: demand in veh/s or in thousands of veh/h reproduces the pooled 0.07649; raw veh/h gives 0.27864 "
      "(1,200 fold) and 0.15059 pooled. The archived results file keeps the fold choices but not predicted costs; an "
      "earlier archive lists the original CV code and forecasts as unavailable; no record says when the unit was chosen.",
      "- A5–A6 values (weight sweep, stopped time, P95, distance, emission estimator, seed-block check) come from archived "
      "drafts (`routing_regime_study/final/src/p6b.tex`, `routing_regime_study/SUPERVISOR_PACKAGE/FINAL_MANUSCRIPT/main.tex`); "
      "the 0.96 correlation was recomputed (0.956).", "",
      "## 10. Dependencies and rebuild", "",
      "Python 3.11 with python-pptx 1.0.2, lxml, Pillow, numpy, scikit-learn and pypdf; LibreOffice and poppler-utils for "
      "rendering (the pptx skill’s `soffice.py` wrapper, path via `$SOFFICE_PY`). Fonts: Cambria and Calibri on the "
      "presentation computer (Office); renders here use metric-compatible Caladea and Carlito. The PPTX runs offline.", "",
      "```bash", "cd presentation_TORS26_redesign/source",
      "python3 scripts/verify_numbers.py . && python3 scripts/verify_unit_sensitivity.py",
      "python3 scripts/build_deck.py && python3 scripts/render.py && python3 scripts/make_pdf.py",
      "python3 scripts/qa_package.py && python3 scripts/qa_claims.py && python3 scripts/qa_titles.py",
      "python3 scripts/prototypes.py && python3 scripts/make_docs.py", "```", ""]
open(os.path.join(OUTDIR, "TORS26_Redesign_Production_Notes.md"), "w").write("\n".join(P))
print("docs written")
