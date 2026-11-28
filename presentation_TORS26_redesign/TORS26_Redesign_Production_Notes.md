# TORS’26 redesign · production notes

Output directory: `presentation_TORS26_redesign/`. Deliverables: `TORS26_Conference_Redesigned.pptx`, `TORS26_Conference_Redesigned_Static.pdf`, `TORS26_Redesign_Rehearsal.md`, this file, and `TORS26_Redesign_source.zip` (code, assets, data, provenance, build states). Inputs are copied unchanged in `inputs/`.

## 1. Sources and verification

| Input | Use | Note |
|---|---|---|
| `IC 7  TORS presentation.pptx` (64 slides) | top logo row (1), Outline (7), circular callouts and connectors (13–14), process diagram (22), thank-you screen (64) | rendered and inspected |
| `PhD Progress Presentation.pptx` (66 slides) | agenda on slide 2, corner page numbers, diagrams (3–6), progressive build keeping earlier steps (50–64) | rendered and inspected |
| `TORS26_Conference_Animated.pptx` | scientific content, notes, Q&A | identical to the previous build (md5 dfeb938699383325e6e7170e66fd9570) |
| run table `data/runs.csv` (432 runs) | every central number, recomputed | `scripts/verify_numbers.py`, `scripts/verify_unit_sensitivity.py` |

**Final manuscript: not supplied, and not in the repository under this title.** Author and affiliation lines are taken from the TORS’26 deck: *Mohamed Yessine Naifar ¹ ², Ahmed Frikha ¹, Nadir Farhi ²*; ¹ OLID Laboratory, ISGIS, University of Sfax, Tunisia; ² COSYS-GRETTIA, Université Gustave Eiffel, France. The IC 7 deck spells the presenter “Mohamed Yessine NAIFAR” (consistent); the PhD deck spells “Mohamed Yassine Naifar”, and another manuscript in the repository (a different study) “Mohamed Yassine Neifar”. **Please confirm the spelling against the final manuscript before presenting.** Event details shown are limited to “IC_TORS’26 · Submission 769337”; no date or venue was verifiable, so none is shown.

**Logos** (original proportions; each placed in its own clear space):

| Logo | File used | Source |
|---|---|---|
| sfax | `assets/logo_sfax.png` (md5 3d8b824af38f089f402f946ba0b2573d) | IC 7 / PhD decks (187 × 205 px, larger than the TORS’26 copy) |
| isgi | `assets/logo_isgi.png` (md5 450486ef24095bfcdce63a9a4ccced05) | TORS’26 deck (900 × 592 px) |
| olid | `assets/logo_olid.png` (md5 301ff89a9805d9764b758b807a59fb4c) | IC 7 / PhD decks (422 × 272 px, transparent) |
| eiffel | `assets/logo_eiffel.png` (md5 8f17eac1ec7e4bbb396369832a5164ff) | TORS’26 deck (800 × 239 px, COSYS department lockup) |

No other images. The network drawings are editable schematics redrawn from the manuscript settings; the queue on 03 and the route sketches on 04 and 06 are labelled schematic or illustrative. No trajectory replay is used.

## 2. Source mapping (current deck → redesign)

| Current | Redesign | Change |
|---|---|---|
| 01 title (logos below the title, dark) | 01 Cover | logo band on top, full title, authors, affiliations; network drawing beside the title |
| — (agenda implicit in the header) | 02 Outline | new standalone outline: six-stop route; stop labels reused as chapter markers |
| 02 demand contrast | 03 Same network, different demand | same anchored network; delays on one common 0–500 s axis |
| 03 two decisions | 04 | contribution sentence added |
| 05 network | 05 | nearly full-width schematic, four counts |
| 04 three policies | 06 | route sketches on mini networks; TECO10 limit drawn against the fastest estimated time |
| 06 context grid | 07 | same build; 432-run line for the short show |
| 07 configurations and seeds | 08 | connected experiment diagram |
| 08 score | 09 | units and dimensionless result added |
| 09 R0–R5 ladder | 10 | reduced to fixed DTT, R2, R4, hindsight; full ladder in A3 |
| 10 + 11 regime map | 11 | one slide, three clicks: low/high rows, middle row, six cells highlighted |
| 12 signal timing | 12 | Morph onto two strips of one axis; paired demand markers; central exception |
| 17 two splits | 13 | branching rule; fitted splits shown apart from observed intervals |
| 13 one context held out | 14 | ‘23 fit + 1 test’, test region |
| 14 D009 | 15 | eligible outputs of R2 and R4 shown; true-scale bracket for 0.02389 |
| 15 headroom | 16 | same bracket style for 0.03018 → 0.00606; grouped physical summary |
| 16 physical gain | 17 | baseline, selector and hindsight means; measured cohort |
| 18 R2 vs R4 | 18 | both fitted values on the slide; 24/24 equal cost vs 21/24 lowest cost kept apart |
| 19 whole-level holdout | 19 | same vocabulary as 14: ‘16 fit + 8 test’ |
| 20 1,680 holdout | 20 | training levels stated on the slide |
| 21 pooled | 21 | comparator definitions as two boxes |
| 23 operating range + 22 transfer | 22 | merged: three sampled points, untested zones, next tests |
| 24 conclusion + thanks | 23 Conclusion | findings, network, scope line |
| — (thanks shared the conclusion) | 24 Thank you | dedicated closing: exact thank-you line, O–D line, logos, A1–A6 index |
| A1–A6 | A1–A6 | short titles (‘A4 · Demand holdouts and baselines’); hidden; back + closing links |
| A6 scope (first redesign) | A6 Intermediate-demand validation | replaced by the 144-run extension with frozen selectors; scope now on 22 |

## 3. Selected design prototypes

All comparisons are rendered at the same size in `source/build/prototype_*.jpg`; rejected variants are in `source/build/prototypes/alternatives.pptx`.

| Sequence | Compared | Chosen | Reason |
|---|---|---|---|
| Cover | current 01 · new 01 (light, logo band) · variant B (dark, no network) | new 01 | logos read best on the light band; the network drawing ties the cover to 02–03 and 23–24 |
| Outline | current (header dots only) · new 02 route · variant B vertical roadmap | new 02 | the O→D route is the network’s own geometry and carries into 03 by Morph; the vertical roadmap breaks that link |
| Opening | current 02 · new 03 | new 03 | the same network fills the width; 447.5 s and 6.3 s share one 0–500 s axis, so the difference is seen, not read |
| Analytical sequence | current 11 → 12 · new 11 (click 3) → 12 | new | the six cells are marked in the grid before they move; paired demand markers show where the order changes; the central exception is drawn on the same axis |
| Conclusion and closing | current 24 · new 23 + 24 | new | the thanks gets its own slide with the exact line; the O–D line carries over from 23 by Morph |

## 4. Design system

- 16:9, 13.33 × 7.5 in; 0.6 in side margins; title band 0.62–1.47 in; footer line 7.04 in.
- Paper-like field `F7F6F1` with navy ink `12283A`; dark field only for the demand hook (03). Teal `1B7F79` for the selector, route and navigation; coral `C2503A` for test data, regret and exceptions.
- Policies: **SP violet circle, DTT amber triangle, TECO10 green diamond**, always with a written label, so they read in greyscale. Ties: small diamond in the cell corner. Unresolved SP–DTT margins: dashed coral outline.
- Type: Cambria titles (34–40 pt; 58 pt closing), Calibri text (essential copy 19–24 pt, analytical labels 17–22 pt; references and secondary annotations 11–15 pt). Largest title width / box width: 0.96 (≤ 1.00 means one line).
- Numbering: fixed lower-right on every slide (`01 / 24` … `24 / 24`, `A1` … `A6`). Chapter marker top-left with the six outline stops; the full agenda only on 02.
- Physical order 01–23, A1–A6 (hidden), 24. Sections: Opening, 1 Problem … 6 Conclusion, Annex, Closing.

## 5. Animation and click map

**25 click steps** in the full route (budget 20–30), 23 in the short route. All builds are manual (no After-Previous chains, no auto-advance). Effects: Fade 0.5 s; Wipe from left 0.5–0.8 s; Wipe from bottom 0.8 s; motion paths 1.0 s. Transitions: Fade 0.4 s; Morph 0.9–1.0 s on 02, 03, 12 and 24. No exit effects, so every final state is complete and matches its PDF page. Names are those in PowerPoint’s Selection Pane.

### 01 / 24 · Cover

- Fade 0.4 s · initial state: Logo band, event label, full title, authors and affiliations, network line drawing. Static.
- No clicks.

### 02 / 24 · Outline

- Morph 0.9 s · initial state: Morph from 01: the cover’s O–D line becomes the route; six numbered stops with labels. Static.
- No clicks.

### 03 / 24 · Same network, different demand

- Morph 0.9 s · initial state: Morph from 02: the route becomes the network’s central corridor; dark field; 720 veh/h, thin flow arrow.
- **Click 1** (fade; complete after 0.8 s): read1680, flow1680, queue1…queue6 (6), queue_lab. Spoken: “Now raise demand to sixteen hundred and eighty, on the same roads and signals. Vehicles queue before they can even enter.”
- **Click 2** (fade, wipe_left; complete after 1.1 s): bar_title, bsym_SP, blab_SP, bar_SP, bval_SP, bsym_DTT, blab_DTT, bar_DTT, bval_DTT, bar_axis, bt0…bt500 (6). Spoken: “Under shortest-path routing, the mean entry delay is four hundred and forty-seven seconds. Under travel-time routing, six.”
- **Click 3** (fade; complete after 0.5 s): question. Spoken: “So when should the operator switch policies, and what is it worth?”

### 04 / 24 · One policy per episode, one route per departure

- Fade 0.4 s · initial state: Level 1: three inputs converge on the selector, one policy for the episode (DTT ringed); contribution line.
- **Click 1** (fade, wipe_left; complete after 0.9 s): lvl2_card, lvl2_title, veh, veh_arrow, assign_sym, assign_lab, r_h0…h3 (4), r_a, r_b, r_c, r_O, r_D, r_note. Spoken: “Then, at each departure, that policy assigns the route. We measure, on one controlled network, when the preferred policy changes, what a selector recovers, and where that value stops.”

### 05 / 24 · One controlled signalised network

- Fade 0.4 s · initial state: Complete network schematic, corridor labels, legend and four counts. Static.
- No clicks.

### 06 / 24 · Three routing objectives, chosen once per episode

- Fade 0.4 s · initial state: SP card with its route sketch on a mini network.
- **Click 1** (fade, wipe_left; complete after 1.0 s): pc_DTT, psym_DTT, pname_DTT, pfull_DTT, pobj_DTT, m1_h00…h22 (6), m1_vu0…vu3 (4), m1_vl0…vl3 (4), m1_od, m1_j00…j23 (12), m1_nodeO, m1_nodeD, route_DTT0…DTT4 (5), note_DTT. Spoken: “D-T-T, the amber triangle, minimises estimated travel time and can detour.”
- **Click 2** (fade, wipe_left; complete after 0.7 s): pc_TECO10, psym_TECO10, pname_TECO10, pfull_TECO10, pobj_TECO10, al_bar0…bar2 (3), al_ref, al_limit, al_ref_lab, al_lim_lab, note_TECO10. Spoken: “TECO-ten, the green diamond, minimises estimated CO2 among routes within ten percent of the fastest estimated time.”

### 07 / 24 · Twenty-four contexts, all known before the episode

- Fade 0.4 s · initial state: Demand row labels and three empty bands; the 432-run line.
- **Click 1** (fade; complete after 0.5 s): reslabNone, reslabU, reslabC, reslabL, blk7200…blk16803 (12). Spoken: “four restriction settings”
- **Click 2** (fade; complete after 0.5 s): siglabNoneBalanced, siglabNoneArterial, siglabUBalanced, siglabUArterial, siglabCBalanced, siglabCArterial, siglabLBalanced, siglabLArterial, g7_cell_D001…D024 (24), g7_id_D001…D024 (24), equation. Spoken: “and two signal plans. Twenty-four contexts. Each cell keeps its identity for the rest of the talk.”

### 08 / 24 · Same traffic, six routing configurations

- Fade 0.4 s · initial state: Context → six configurations → three seeds each; paired-seed card; 24 decision cases. Static.
- No clicks.

### 09 / 24 · One score per context and policy: time and CO2

- Fade 0.4 s · initial state: Cost assembly with units, references and weights. Static.
- No clicks.

### 10 / 24 · Four reference points for choosing a policy

- Fade 0.4 s · initial state: Four methods with inputs and the policies each can output. Static.
- No clicks.

### 11 / 24 · SP leads at 720, DTT at 1,680; the middle is mixed

- Fade 0.4 s · initial state: Grid with 24 neutral cells and the legend.
- **Click 1** (fade; complete after 1.4 s): !!cell_D001…D024 (16), !!id_D001…D024 (16), !!sym_D001…D024 (16), !!lab_D001…D024 (16), !!tie_D002…D008 (3), !!unc_D005, summary1. Spoken: “At seven-twenty, S-P in all eight; at sixteen-eighty, D-T-T in all eight.”
- **Click 2** (fade; complete after 1.2 s): !!cell_D009…D016 (8), !!id_D009…D016 (8), !!sym_D009…D016 (8), !!lab_D009…D016 (8), !!tie_D010…D016 (3), !!unc_D014, summary2. Spoken: “At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, S-P tied with TECO-ten in three. Dashed outlines mark margins three seeds cannot settle.”
- **Click 3** (fade; complete after 0.5 s): hl_D007…D024 (6). Spoken: “Watch these six cells: the lower restriction.”

### 12 / 24 · Signal timing shifts where the order changes

- Morph 1.0 s · initial state: Morph from 11: the six lower-restriction cells slide onto two strips over one demand axis.
- **Click 1** (fade, wipe_left; complete after 0.8 s): oc_bal_line, oc_bal_m0…m1 (2), oc_bal_lab. Spoken: “Balanced: the order changes from S-P to D-T-T between seven-twenty and twelve hundred.”
- **Click 2** (fade, wipe_left; complete after 0.9 s): oc_art_line, oc_art_m0…m1 (2), oc_art_lab, exc_lab, exc_line, exc_m0…m1 (2), exc_text, takeaway. Spoken: “Arterial priority: later, between twelve hundred and sixteen-eighty, as in three of the four restriction settings. The central restriction is the exception. We observe intervals between sampled levels, not switch points.”

### 13 / 24 · R2: signal plan first, then one demand split

- Fade 0.4 s · initial state: Root ‘signal plan?’, balanced branch with its split and observed interval; caveat line.
- **Click 1** (fade, wipe_left; complete after 0.7 s): branch1, blab1, spband1, dttband1, bsp1, bspl1, bdtt1, bdttl1, split1, splitlab1, pt1_720…1680 (3), ptl1_720…1680 (3), obs1, obs1_t0…t1 (2), obslab1, exc, exc_lab. Spoken: “Arterial priority: fourteen hundred and forty. These are fitted values, shown apart from the observed intervals.”

### 14 / 24 · Within-grid test: one context out, 23 to fit

- Fade 0.4 s · initial state: Neutral grid; D009 with three replication dots; empty test region.
- **Click 1** (fade, motion; complete after 1.7 s): !!cell_D009, !!id_D009, !!rep1_D009, !!rep2_D009, !!rep3_D009, count, repeat. Spoken: “we take one context out with its three replications, fit on the other twenty-three, and let it choose. Twenty-four times: a new combination, not a new regime.”

### 15 / 24 · Your turn: which policy would you activate?

- Fade 0.4 s · initial state: Context card (1,200 veh/h, no restriction, balanced) and the three policy labels; prompt to choose.
- **Click 1** (fade; complete after 0.5 s): r2set_bar, r2set_t1…t2 (2), r4set_bar, r4set_t1…t2 (2), landed_ring, landed_lab, sets_lab. Spoken: “R-two can choose S-P or D-T-T; R-four can also choose TECO-ten. Both chose D-T-T.”
- **Click 2** (fade, wipe_left; complete after 0.9 s): bar_axis, bt0…bt2 (3), bar_title, bar_SP, barval_SP, bar_DTT, barval_DTT, bar_TECO10, barval_TECO10. Spoken: “The observed costs: S-P one point three two, D-T-T zero point eight nine five, TECO-ten zero point eight seven one.”
- **Click 3** (fade; complete after 0.5 s): best_line, gap_bar, gap_t1…t2 (2), gap_leader, gap_val, gap_formula. Spoken: “TECO-ten was best. That small gap, zero point zero two four, is the regret.”

### 16 / 24 · A selector recovers 79.9% of the decision headroom

- Fade 0.4 s · initial state: Axis, fixed-DTT bar (0.03018), and the grouped physical summary (−13.00 s, −30.71 g).
- **Click 1** (fade, wipe_up; complete after 1.0 s): vbar_R4, vval_R4…R5 (2), vlab_R4…R5 (2). Spoken: “The selector: zero point zero zero six.”
- **Click 2** (fade; complete after 0.5 s): guide, rec_bar, rec_t1…t2 (2), rec_val, pct, pct_lab, formula, hits. Spoken: “Seventy-nine point nine percent of the decision headroom, with the lowest-cost choice in twenty-one of twenty-four. That is a share of decision headroom, not an eighty percent cut in time or CO2. Physically: thirteen seconds and thirty-one grams less per vehicle.”

### 17 / 24 · The physical gain is real and modest

- Fade 0.4 s · initial state: Both physical panels with zero-based bars. Static.
- No clicks.

### 18 / 24 · Two splits match the tree’s decision cost

- Fade 0.4 s · initial state: R2 card (two branches, 960 / 1,440, outputs SP/DTT) and R4 card (three outputs).
- **Click 1** (fade; complete after 0.9 s): equal_cost, low_R2…R4 (2). Spoken: “Same observed cost in all twenty-four contexts, and twenty-one lowest-cost choices each.”
- **Click 2** (fade; complete after 0.5 s): namediff. Spoken: “In three ties they name different policies at the same cost, and both miss the same three contexts, where TECO-ten alone is best. Inside the grid, the tree buys nothing.”

### 19 / 24 · A harder test: hold out a whole demand level

- Fade 0.4 s · initial state: Grid with the 1,680 row framed; empty test band.
- **Click 1** (fade, motion; complete after 1.4 s): ho_cell_D017…D024 (8), ho_id_D017…D024 (8), rowlab_moving, count. Spoken: “We hold out a whole demand level, all eight contexts at sixteen-eighty, and fit on the two lower levels: a new regime.”

### 20 / 24 · At an unseen 1,680 veh/h, the tree loses to fixed DTT

- Fade 0.4 s · initial state: Training levels stated; named fixed DTT at 0 on the common axis.
- **Click 1** (fade, wipe_left; complete after 1.1 s): hl1, hb1, hv1, takeaway. Spoken: “The tree: zero point one five. It loses, picking TECO-ten in four of eight.”
- **Click 2** (fade, wipe_left; complete after 1.0 s): hl2, hb2, hv2. Spoken: “And the fixed policy the training levels point to, TECO-ten, scores zero point five eight.”

### 21 / 24 · Pooled over three demand holdouts

- Fade 0.4 s · initial state: Three pooled bars and the two comparator definitions. Static.
- No clicks.

### 22 / 24 · What the evidence covers, and what comes next

- Fade 0.4 s · initial state: Demand axis: three fitting levels, two validation levels (144 runs), untested zones and next steps. Static.
- No clicks.

### 23 / 24 · The preferred policy depends on the regime

- Fade 0.4 s · initial state: Three findings, the network with its regime labels, scope line. Static.
- No clicks.

### 24 / 24 · Thank you for your attention

- Morph 1.0 s · initial state: Morph from 23: the network’s O–D line becomes the closing line; thank-you text, logos, A1–A6 index. Static.
- No clicks.

### Morph pairs and their predecessors (checked in the package)

| Slide | Show | Predecessor | Matched `!!` objects |
|---|---|---|---:|
| 02 | Full talk 11:00 | 01 | 3 |
| 02 | Short route 7:30 | 01 | 3 |
| 02 | ordinary slideshow (hidden annexes skipped) | 01 | 3 |
| 03 | Full talk 11:00 | 02 | 3 |
| 03 | Short route 7:30 | 02 | 3 |
| 03 | ordinary slideshow (hidden annexes skipped) | 02 | 3 |
| 12 | Full talk 11:00 | 11 | 26 |
| 12 | Short route 7:30 | 11 | 26 |
| 12 | ordinary slideshow (hidden annexes skipped) | 11 | 26 |
| 24 | Full talk 11:00 | 23 | 3 |
| 24 | Short route 7:30 | 23 | 3 |
| 24 | ordinary slideshow (hidden annexes skipped) | 23 | 3 |

Slide 14 and 20 use Fade because their predecessor differs between the two shows (13 / 12 and 19 / 18).

## 6. Comparison with the baseline deck

| Element | Baseline | Redesign |
|---|---|---|
| Cover | dark; title is a question; logos in a strip under the text | logo band on top; full paper title; network drawing beside it |
| Outline | none (six header dots) | standalone route with six numbered stops; stop labels reused on every slide |
| Main diagram | network in the left two-thirds | nearly full-width network with four counts and a legend row |
| Worked result (D009) | costs and a coral sliver | eligible outputs of R2/R4 first, costs on one axis, true-scale bracket with its value attached; same bracket style on 16 |
| Closing | thanks shared the conclusion slide | separate conclusion (23) and closing (24) with the exact line, logos and A1–A6 index |
| Numbering | top-right `NN / 24` | fixed lower-right on all 30 slides, including cover and closing |
| Annex | visible after 24 | hidden, physically before 24; both shows end on 24 |

## 7. Fixes made after rendering

- Visual: outline stop 6 overlapped D (stops respaced); 13 title wrapped (shortened); observed-interval labels on 13 wrapped (shortened); order-change labels on 12 overlapped cells (shortened); regret pill and formula on 15 collided (moved); eligible-set caption on 15 touched the card (moved); A3 table pushed into the tiles (columns and tiles resized); 07 run line wrapped into the footer (shortened); mini-network O/D letters clipped on 06 (smaller type); 09 title used a fallback glyph for CO₂ (true subscript); queue label on 03 overlapped the dots (moved); cover and closing logos enlarged.
- Timing: first scripts estimated 8:48 and 4:54; both were extended on content slides to 10:18 and 6:46.

## 8. Checks performed

| Check | Result |
|---|---|
| pptx skill `validate.py` on both decks | passed |
| Package QA (`qa_package.py`): 30 slides, physical order, annexes hidden, IDs and animation node IDs unique, timing and build targets present, click counts = script cues (full and short), numbers lower-right on all 30 slides, ‘Outline’ on 02, exact thank-you text on 24, logos above the title on 01, links (talk → annex, A1–A6 bar, back = last viewed, closing 24), custom shows end on 24, Morph predecessors, sections, notes | 0 problems |
| LibreOffice import (pptx → odp) | 25 click groups, 22 motion paths, 30 pages, hidden pages [24, 25, 26, 27, 28, 29] |
| Claims vs recomputed data (`qa_claims.py`) | 99 of 99 claims OK. |
| Title fit with Caladea/Carlito (`qa_titles.py`) | Largest title width / box width: 0.96 (≤ 1.00 means one line). A4 title: one line. |
| Every final slide rendered and inspected; key initial and intermediate builds rendered (`storyboard_*.jpg`) | done; fixes in §7 |
| Static PDF | 30 pages in physical order, thank-you page last, chapter bookmarks with a *24 · Thank you* entry, 63 internal links incl. a jump from page 23 to page 30; fonts embedded (Caladea/Carlito) |

### Pending: live PowerPoint playback

Desktop PowerPoint is not available in this environment and no PowerPoint connection was exposed. **No animation was verified in desktop PowerPoint.** Rendered previews (LibreOffice stills, build-state snapshots and the linear Morph previews `storyboard_morph_*.jpg`) are design checks, not observed playback. To test on the presentation computer, in both custom shows and in the ordinary slideshow:

1. Morph 01→02, 02→03 (light to dark), 11→12 (six cells onto two strips), 23→24.
2. The motion paths on 14 (D009 and its three dots) and 19 (the 1,680 row and its label).
3. All 25 clicks in order; holds long enough to read; no build fires on its own.
4. 23 → 24 skips the hidden annexes; A1–A6 links from 24 and from the teal pills; ‹ back (last slide viewed) and closing 24 inside each custom show.
5. Presenter view notes; Cambria/Calibri present; contrast on the projector.

## 9. Scientific notes

- 79.9% is the share of decision headroom, `(0.03018 − 0.00606) / 0.03018`; physical changes are shown separately with their own units (−13.00 s, −3.06%; −30.71 g, −2.68%); 30.71 g is kept as published.
- R2’s splits (960 / 1,440 veh/h) are drawn apart from the observed change intervals; the slide states that no tested demand equals either split. The equality convention of the archived rule was not displayed.
- A4 provenance: demand in veh/s or in thousands of veh/h reproduces the pooled 0.07649; raw veh/h gives 0.27864 (1,200 fold) and 0.15059 pooled. The archived results file keeps the fold choices but not predicted costs; an earlier archive lists the original CV code and forecasts as unavailable; no record says when the unit was chosen.
- A5–A6 values (weight sweep, stopped time, P95, distance, emission estimator, seed-block check) come from archived drafts (`routing_regime_study/final/src/p6b.tex`, `routing_regime_study/SUPERVISOR_PACKAGE/FINAL_MANUSCRIPT/main.tex`); the 0.96 correlation was recomputed (0.956).

## 10. Dependencies and rebuild

Python 3.11 with python-pptx 1.0.2, lxml, Pillow, numpy, scikit-learn and pypdf; LibreOffice and poppler-utils for rendering (the pptx skill’s `soffice.py` wrapper, path via `$SOFFICE_PY`). Fonts: Cambria and Calibri on the presentation computer (Office); renders here use metric-compatible Caladea and Carlito. The PPTX runs offline.

```bash
cd presentation_TORS26_redesign/source
python3 scripts/verify_numbers.py . && python3 scripts/verify_unit_sensitivity.py
python3 scripts/build_deck.py && python3 scripts/render.py && python3 scripts/make_pdf.py
python3 scripts/qa_package.py && python3 scripts/qa_claims.py && python3 scripts/qa_titles.py
python3 scripts/prototypes.py && python3 scripts/make_docs.py
```
