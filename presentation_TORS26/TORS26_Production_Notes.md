# TORS’26 production notes

Deck: `TORS26_Conference_Animated.pptx` (30 slides: 24 talk + A1–A6). Static version: `TORS26_Conference_Static.pdf` (final build state of every slide). Generated reproducibly from `source/` (see §10).

## 1. Inputs and provenance

- **Source deck** (31 slides): preserved unchanged as `source_original/TORS26_Routing_Policy_Selection (2)_ORIGINAL.pptx`.
- **Final manuscript: not supplied** with the brief, and not found in the repository under this title. The closest archived drafts (`routing_regime_study/SUPERVISOR_PACKAGE/FINAL_MANUSCRIPT/main.tex`, `routing_regime_study/final/`) have other titles and no author block. Scientific values therefore come from the archived run table (`routing_regime_study/analysis/runs.csv`, 432 runs, copied to `source/data/runs.csv`) and were recomputed by `source/scripts/verify_numbers.py`; a few backup values come from the archived drafts (listed in §8).
- **Authors and affiliations** are taken from the supplied deck: *Mohamed Yessine Naifar ¹ ², Ahmed Frikha ¹, Nadir Farhi ²*; ¹ OLID Laboratory, ISGIS, University of Sfax; ² COSYS-GRETTIA, Université Gustave Eiffel. **Please check against the final manuscript before presenting**: another manuscript in this repository (a different study, `paper/manuscript.tex`) spells the first author “Mohamed Yassine Neifar”. Nothing was changed on that basis.
- **Logos**: the four PNGs embedded in the source deck (OLID, ISGI Sfax, University of Sfax, Université Gustave Eiffel COSYS), reused with their alt text. No other images; no stock or generated imagery.
- **Schematics** (labelled as such on the slides): the network (slide 05, drawn from the manuscript settings: 3 × 4 mesh, 400 m × 300 m spacing, corridor speeds 40/50/60 km/h with 1/1/2 lanes, three restriction sites, four background streams), the entry queue on slide 02, the route sketch on slide 03 and the TECO10 allowance bars on slide 04. No trajectory replay: no archived trajectories were used, so no movement implies recorded vehicles.

## 2. Source mapping (31 → 30 slides)

| Source slide | New slide | Change |
|---|---|---|
| 01 Title | 01 | kept; network redrawn, logos and alt text kept |
| 02 Outline | — | removed as a slide; replaced by the section label and six-dot progress indicator on every talk slide and the A1–A6 index on slide 24 |
| 03 Same network, two demand levels | 02 | now a Morph continuation of the title network (sequence 1) |
| 04 Policy choice before the trip | 03 | two-stage diagram kept |
| 05 Three routing policies | 04 | TECO10 allowance added as a schematic band |
| 06 Simulated network | 05 | schematic redrawn from manuscript settings |
| 07 24 traffic contexts | 06 | grid built progressively (sequence 2) |
| 08 Pairing of simulations | 07 | six configurations vs decision portfolio made explicit |
| 09 Score | 08 | formula diagram |
| — (new) | 09 | R0–R5 rule ladder introduced before results (brief: explain the two sets of six early) |
| 10 SP low / DTT high | 10 | same grid, rows revealed |
| 11 Middle demand | 11 | Morph; six tie markers on the correct cells |
| 12 Signal timing shifts the switch interval | 12 | Morph: lower-restriction cells move onto the demand axis (sequence 3) |
| 13 Regret schematic | 14 | replaced by the real D009 example with observed costs (sequence 5) |
| 14 Testing one context at a time | 13 | Morph; D009 with its replications moves out (sequence 4) |
| 15 Switching cuts regret + 16 What 79.9% measures | 15 | merged: zero-based bars, bracket and 79.9% (sequence 6) |
| 17 Difference per vehicle | 16 | physical gains, separate panels, bars from zero |
| 18 One split per signal plan | 17 | two branches, central-restriction exception |
| 19 Two splits match the tree | 18 | 24/24 equal cost vs 21/24 lowest cost kept apart (sequence 7) |
| 20 Testing without a demand level | 19 | same grid, high-demand row moves out (sequence 4) |
| 21 Tree loses at 1,680 | 20 | three comparators with exact labels (sequence 8) |
| 22 Fixed comparators | 21 | pooled values with baseline definitions |
| 23 What can transfer | 22 | procedure vs re-estimated quantities, scope line |
| 24 Tested operating range | 23 | three sampled points; fallback marked as untested |
| 25 Close | 24 | opening network returns; answer to the question |
| 26–31 Backup A1–A6 | A1–A6 | rebuilt; return links; A4 provenance corrected (see §7) |

## 3. Design system

- **Palette**: navy `12283A` (dark bookends 01, 02, 24; titles), light ground `F7F9FA`, teal `1B7F79` for the selector, navigation and recovered headroom, coral `C2503A` for caveats, uncertainty and held-out data.
- **Policy encodings, fixed throughout**: SP purple `6D4C9F` circle; DTT amber `B87A12` triangle; TECO10 green `4F8A2B` diamond. The selector is teal and always written (“selector”, “R2”, “R4”), never a policy symbol.
- **Type**: Cambria titles (34 pt talk, 32 pt backup), Calibri text: explanations 20–26 pt, figure labels 17–24 pt, grid identifiers 11 pt, sources 11 pt in footers. Backup slides use 14–17 pt for dense answers.
- **Navigation**: active section label top-left, six-dot progress indicator and `NN / 24` top-right on talk slides; `A1`–`A6` bar on question slides; teal pills link talk slides to their backup; ‹ back links return.
- **Sections** (PowerPoint sections): Question, Benchmark, Regimes, Decision value, Transfer, Conclusion, Questions (A1–A6).
- **Opening composition study**: `source/build/prototype_opening_A_vs_B.jpg`. A (network-led, one anchored network, demand changes, delays beside it) was chosen over B (two half-size network panels, one per policy): A keeps the 720 → 1,680 step visible in one scene, keeps the network twice as large for the back of the room, and returns unchanged on slide 24. B would also need a DTT route to show, and no archived trajectories support one.

## 4. Signature sequences

| # | Brief item | Slides | Implementation |
|---|---|---|---|
| 1 | Opening network and demand | 01 → 02 | Morph keeps O, D and the 12 junctions fixed (`!!net_*`). Click 1 ≈ 0:40: 1,680 veh/h, thicker flow, schematic queue. Click 2: SP 447.5 s / DTT 6.3 s cards with the SP central-corridor highlight. [PAUSE]. Click 3: the question. |
| 2 | Context grid | 06, 10, 11, 13, 19 | Built by demand → restriction → signal plan (2 clicks). The same geometry carries the winner map (10–11), within-grid validation (13) and the demand holdout (19). |
| 3 | Signal-plan effect | 11 → 12 | Morph moves the six lower-restriction cells (`!!cell_D007/15/23/08/16/24`, with their symbols, labels and tie marks) onto the demand axis; brackets wipe in, balanced then arterial. |
| 4 | Validation | 13, 19 | Click 1 on 13 moves D009 and its three replication dots out of the grid (motion path, 1 s); a dashed slot stays. Slide 19 moves the whole 1,680 row out; a dashed band marks what training lacks. |
| 5 | Audience decision (D009) | 14 | Pause prompt; click 1 rings DTT (“R2 and R4 choose DTT”); click 2 the three observed costs together on one zero-based axis; click 3 the 0.02389 gap, drawn to scale, with its subtraction. |
| 6 | Decision value | 15–16 | Zero-based bars grow (wipe up); bracket labelled 0.03018 → 0.00606 and “79.9% of decision headroom recovered”; physical gains on slide 16 only. |
| 7 | R2 and R4 | 17–18 | Two branches with fitted splits 960 / 1,440 and the central exception; R4 card shows three outputs. “Same observed cost in 24 / 24” and “21 / 24 lowest-cost choices” are separate lines; the three tied name differences come last. |
| 8 | High-demand holdout | 19–21, 24 | Exact comparator labels (named fixed DTT; tree selector R4; fixed TECO10 = best fixed policy on the two training levels). Slide 24 brings back the opening network. |

## 5. Animation map

Main talk: **34 click steps** on slides 01–24; no automatic advance anywhere; question slides have no builds. Effects used: Fade (0.5 s); motion path (1 s); Wipe from left (0.5/0.6/0.7/0.8 s); Wipe from bottom (0.8 s). Slide transitions: Fade 0.4 s, Morph 0.7–1.0 s (slides 02, 11, 12, 13; Fade fallback for PowerPoint versions without Morph). No exit effects: later objects cover earlier ones, so the final state of each slide is complete and identical to the PDF page. Object names below are the names in PowerPoint’s Selection Pane.

### 01 · When should an urban network switch routing policies?

- Transition: Fade 0.4 s. Initial state: Title, authors, affiliations, logos and the dark network (O, D, 12 junctions). Static.
- No clicks.

### 02 · Same roads, same signals, two demand levels

- Transition: Morph 0.9 s. Initial state: Morph from 01: network stays anchored. 720 veh/h readout and the SP-vs-DTT journey caption; thin flow arrow.
- **Click 1** (fade; 0.5 s; complete after 0.9 s): read1680, cap1680, flow1680, queue1…queue7 (7), queue_lab. Spoken: “Now raise demand to sixteen hundred and eighty, on the same roads and signals. Vehicles queue before they can even enter.”
- **Click 2** (fade, wipe_left; 0.5/0.7 s; complete after 0.7 s): sp_route, card_SP, cardsym_SP, cardpol_SP, cardval_SP, carddesc_SP, card_DTT, cardsym_DTT, cardpol_DTT, cardval_DTT, carddesc_DTT. Spoken: “Under shortest path, the mean entry delay is four hundred and forty-seven seconds. Under travel-time routing, six.”
- **Click 3** (fade; 0.5 s; complete after 0.5 s): question_s02. Spoken: “So when should the operator switch, and what is switching worth?”

### 03 · The policy is chosen before the trips begin

- Transition: Fade 0.4 s. Initial state: Stage 1 (inputs → selector → one of SP/DTT/TECO10, DTT ringed as example) and the scope line.
- **Click 1** (fade, wipe_left; 0.5 s; complete after 0.9 s): stage2_bg, stage2_title, veh, veh_arrow, assign_sym, assign_lab, r2_h0…h3 (4), r2_a, r2_b, r2_c, r2_O, r2_D, r2_note. Spoken: “Then, at each departure, that policy assigns the route. We evaluate the first decision only; the policies themselves are unchanged.”

### 04 · Three established routing policies

- Transition: Fade 0.4 s. Initial state: SP card only.
- **Click 1** (fade; 0.5 s; complete after 0.5 s): pcard_DTT, psym_DTT, pname_DTT, pfull_DTT, pobj_DTT, pinfo_DTT. Spoken: “D-T-T, the amber triangle: the lowest estimated travel time.”
- **Click 2** (fade, wipe_left; 0.5 s; complete after 0.7 s): pcard_TECO10, psym_TECO10, pname_TECO10, pfull_TECO10, pobj_TECO10, pinfo_TECO10, al_card, al_text, al_bar0…bar3 (4), al_limit, al_limit_lab. Spoken: “TECO-ten, the green diamond: the lowest estimated CO2 among routes within ten percent of the fastest. None is new. The question is which one to switch on.”

### 05 · One controlled benchmark network

- Transition: Fade 0.4 s. Initial state: Complete network schematic with corridor labels and three counts. Static.
- No clicks.

### 06 · Twenty-four contexts, all known in advance

- Transition: Fade 0.4 s. Initial state: Demand row labels and three empty demand bands.
- **Click 1** (fade; 0.5 s; complete after 0.5 s): reslabNone, reslabU, reslabC, reslabL, blk7200…blk16803 (12). Spoken: “Four restriction settings.”
- **Click 2** (fade; 0.5 s; complete after 0.5 s): siglabNoneBalanced, siglabNoneArterial, siglabUBalanced, siglabUArterial, siglabCBalanced, siglabCArterial, siglabLBalanced, siglabLArterial, g6_cell_D001…D024 (24), g6_id_D001…D024 (24), equation. Spoken: “And two signal plans: balanced, or arterial priority. Twenty-four contexts. Keep this grid in mind: each cell is one context.”

### 07 · Six routing configurations, three paired seeds

- Transition: Fade 0.4 s. Initial state: 24 × 6 × 3 = 432, the three groups of configurations, seeds and pairing text.
- **Click 1** (fade; 0.5 s; complete after 0.5 s): instances. Spoken: “Four hundred and thirty-two runs. But seeds are averaged within a context, so the selector is judged on twenty-four decision instances.”

### 08 · One score per context and policy: time and CO2

- Transition: Fade 0.4 s. Initial state: Complete scoring diagram. Static.
- No clicks.

### 09 · Six selection methods, one evaluation

- Transition: Fade 0.4 s. Initial state: All six rule rows with their available choices.
- **Click 1** (fade; 0.5 s; complete after 0.5 s): hl_R2…R4 (2), hllab_R2…R4 (2), r5_note. Spoken: “Two will matter: R-two, the simple comparison, and R-four, the learned selector.”

### 10 · SP leads at low demand, DTT at high demand

- Transition: Fade 0.4 s. Initial state: Grid frame with 24 neutral cells and the legend.
- **Click 1** (fade; 0.5 s; complete after 0.9 s): !!cell_D001…D008 (8), !!id_D001…D008 (8), !!sym_D001…D008 (8), !!lab_D001…D008 (8), !!tie_D002…D008 (3), !!unc_D005. Spoken: “At seven-twenty: S-P in all eight; in three it ties with TECO-ten, the small diamond.”
- **Click 2** (fade; 0.5 s; complete after 0.9 s): !!cell_D017…D024 (8), !!id_D017…D024 (8), !!sym_D017…D024 (8), !!lab_D017…D024 (8), summary. Spoken: “At sixteen-eighty: D-T-T in all eight. One policy does not fit every regime.”

### 11 · The middle demand level has several winners

- Transition: Morph 0.7 s. Initial state: Morph from 10: 720 and 1,680 rows coloured, 1,200 row neutral.
- **Click 1** (fade; 0.5 s; complete after 1.0 s): !!cell_D009…D016 (8), !!id_D009…D016 (8), !!sym_D009…D016 (8), !!lab_D009…D016 (8), !!tie_D010…D016 (3), !!unc_D014, summary. Spoken: “At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, and S-P tied with TECO-ten in three. Dashed outlines mark S-P versus D-T-T margins that three seeds cannot settle.”

### 12 · Signal timing shifts the observed switch interval

- Transition: Morph 1.0 s. Initial state: Morph from 11: the six lower-restriction cells slide out of the grid onto the demand axis (1 s); others fade.
- **Click 1** (fade, wipe_left; 0.5/0.6 s; complete after 0.8 s): br_Balanced, brlab_Balanced. Spoken: “Under the balanced plan, the switch from S-P to D-T-T falls between seven-twenty and twelve hundred.”
- **Click 2** (fade, wipe_left; 0.5/0.6 s; complete after 0.8 s): br_Arterial, brlab_Arterial, takeaway. Spoken: “Under arterial priority, it moves up, between twelve hundred and sixteen-eighty, as in three of the four restriction settings. The central restriction is the exception. We observe intervals, not the switch point.”

### 13 · Within-grid test: hold out one context at a time

- Transition: Morph 1.0 s. Initial state: Morph from 12: neutral 24-cell grid; D009 slot marked by a dashed outline.
- **Click 1** (fade, motion; 0.5/1.0 s; complete after 1.2 s): !!cell_D009, !!id_D009, !!rep1_D009, !!rep2_D009, !!rep3_D009, ho_lab. Spoken: “We take one context out, with its three replications, fit on the other twenty-three, and let the selector choose.”
- **Click 2** (fade; 0.5 s; complete after 0.5 s): protocol, hl_row, hl_res, hl_sig. Spoken: “Twenty-four times. Its demand, restriction and signal plan each still appear in training: a new combination, not a new regime.”

### 14 · Your turn: which policy would you activate?

- Transition: Fade 0.4 s. Initial state: Context card D009 and the three policy labels; no costs yet.
- **Click 1** (fade; 0.5 s; complete after 0.5 s): choice_ring, choice_lab. Spoken: “Both R-two and R-four choose D-T-T.”
- **Click 2** (fade, wipe_left; 0.5/0.7 s; complete after 0.9 s): bar_axis, bt0…bt2 (3), bar_title, bar_SP, barval_SP, bar_DTT, barval_DTT, bar_TECO10, barval_TECO10. Spoken: “The observed costs: S-P one point three two, D-T-T zero point eight nine five, TECO-ten zero point eight seven one.”
- **Click 3** (fade; 0.5 s; complete after 0.5 s): best_line, regret_seg, regret_lab, regret_leader, why. Spoken: “TECO-ten was best. The gap, zero point zero two four, is the regret of this choice.”

### 15 · Switching recovers most of the decision headroom

- Transition: Fade 0.4 s. Initial state: Axis and gridlines; hindsight R5 at 0.
- **Click 1** (fade, wipe_up; 0.5/0.8 s; complete after 1.0 s): vbar_R0, vval_R0. Spoken: “Fixed D-T-T, the best single policy: zero point zero three. Hindsight scores zero, so that is all the headroom there is.”
- **Click 2** (fade, wipe_up; 0.5/0.8 s; complete after 1.0 s): vbar_R4, vval_R4. Spoken: “The selector: zero point zero zero six.”
- **Click 3** (fade; 0.5 s; complete after 0.5 s): guide, rec_bracket, rec_lab, pct, pct_lab, formula, hits, caveat. Spoken: “It recovers seventy-nine point nine percent of the decision headroom, with the lowest-cost choice in twenty-one of twenty-four. A share of headroom, not an eighty percent cut in time or CO2.”

### 16 · The physical gain is real and modest

- Transition: Fade 0.4 s. Initial state: Journey-time panel with both bars from zero.
- **Click 1** (fade; 0.5 s; complete after 0.5 s): pcard1, pt1, pd1, pp1, pbl10…pbl11 (2), pb10…pb11 (2), pbv10…pbv11 (2), phb1. Spoken: “And thirty-one grams less CO2, under three percent. Real, and modest: fixed D-T-T is already strong.”

### 17 · The simple rule: one fitted demand split per signal plan

- Transition: Fade 0.4 s. Initial state: Root node 'signal plan?' and the caveat line.
- **Click 1** (fade, wipe_left; 0.5 s; complete after 0.7 s): branch0, blab0, spband0, dttband0, bsp0, bspl0, bdtt0, bdttl0, split0, splitlab0, pt0_720…1680 (3), ptl0_720…1680 (3). Spoken: “Balanced plan: S-P below nine hundred and sixty vehicles per hour, D-T-T above.”
- **Click 2** (fade, wipe_left; 0.5 s; complete after 1.0 s): branch1, blab1, spband1, dttband1, bsp1, bspl1, bdtt1, bdttl1, split1, splitlab1, pt1_720…1680 (3), ptl1_720…1680 (3), exception, exception_lab. Spoken: “Arterial priority: fourteen hundred and forty. The central restriction does not fit. These are fitted splits, halfway between sampled levels, not observed thresholds.”

### 18 · Two numbers match the tree's decision cost

- Transition: Fade 0.4 s. Initial state: R2 and R4 cards with their available policies.
- **Click 1** (fade; 0.5 s; complete after 0.5 s): rv0a, rv0b, rl0, equal_cost. Spoken: “Same mean regret, and the same observed cost in all twenty-four contexts.”
- **Click 2** (fade; 0.5 s; complete after 0.5 s): rv1a, rv1b, rl1, misses. Spoken: “Both choose the lowest cost in twenty-one, and miss the same three, where TECO-ten alone wins.”
- **Click 3** (fade; 0.5 s; complete after 0.5 s): namediff. Spoken: “In three tied contexts they name different policies at the same cost. Inside the grid, the tree buys nothing.”

### 19 · A harder test: hold out an entire demand level

- Transition: Fade 0.4 s. Initial state: Neutral grid; 1,680 row framed by a dashed band.
- **Click 1** (fade, motion; 0.5/1.0 s; complete after 1.3 s): vacated_lab, ho_cell_D017…D024 (8), ho_id_D017…D024 (8), rowlab_moving, unseen. Spoken: “We hold out a whole demand level, all eight contexts at sixteen-eighty, and fit on the two lower levels. A new regime, not a new combination.”

### 20 · At an unseen high demand, the tree loses to fixed DTT

- Transition: Fade 0.4 s. Initial state: Axis and the named fixed DTT row (0).
- **Click 1** (fade, wipe_left; 0.5/0.8 s; complete after 1.1 s): hl1, hb1, hv1, takeaway. Spoken: “The tree: zero point one five. It loses: beyond the highest demand it has seen, it chooses TECO-ten in four of eight.”
- **Click 2** (fade, wipe_left; 0.5/0.8 s; complete after 1.0 s): hl2, hb2, hv2. Spoken: “And the fixed policy the training levels point to is TECO-ten: zero point five eight.”

### 21 · Pooled over the three demand holdouts

- Transition: Fade 0.4 s. Initial state: Axis and named fixed DTT (0.03018).
- **Click 1** (fade, wipe_left; 0.5/0.8 s; complete after 1.1 s): hl1…hl2 (2), hb1…hb2 (2), hv1…hv2 (2), takeaway. Spoken: “The tree, zero point zero seven six; a fixed policy fitted in each fold, zero point two two. The tree beats one comparator and trails the other.”

### 22 · What transfers to another network

- Transition: Fade 0.4 s. Initial state: Procedure, re-estimated quantities and scope. Static.
- No clicks.

### 23 · A selector comes with a tested operating range

- Transition: Fade 0.4 s. Initial state: Demand axis with the three tested levels and 'not tested' zones.
- **Click 1** (fade; 0.5 s; complete after 0.5 s): fb_row, fb_lo, fb_hi, fb_text. Spoken: “Outside it, falling back to a fixed reference policy is the cautious option. That is an implication to validate, not something we tested.”

### 24 · The preferred policy depends on the regime

- Transition: Fade 0.4 s. Initial state: Dark close: network back, three take-aways, A1–A6 index. Static.
- No clicks.

### Morph pairing (checked in the package)

| Slide | Matched `!!` objects | Only on previous slide (fade out) | Only on this slide (fade in) |
|---|---:|---:|---:|
| 02 | 33 | 1 | 0 |
| 11 | 68 | 0 | 36 |
| 12 | 26 | 78 | 0 |
| 13 | 12 | 14 | 39 |

No object that Morph matches carries an entrance effect on the destination slide (checked automatically).

## 6. Fonts, media and playback dependencies

- Fonts: **Cambria** and **Calibri** (shipped with Microsoft Office on Windows and macOS). Theme fonts are set to the same pair. The PDF was rendered by LibreOffice, which substitutes the metric-compatible **Caladea** and **Carlito**; line breaks therefore match PowerPoint closely but small differences are possible.
- Media: four PNG logos only. No video, audio, web links or external files: the deck runs offline.
- Requires PowerPoint 2019 / Microsoft 365 for Morph; older versions show the Fade fallback with identical end states.
- **Reduced motion / static fallback**: present `TORS26_Conference_Static.pdf` (every slide in its complete final state, same evidence). PowerPoint’s *Set Up Slide Show → Show without animation* is not recommended and was not tested: without animation the two motion-path objects (slides 13 and 19) would stay in the grid.

## 7. Scientific checks and decisions

- All 75 numerical claims on the slides were matched against recomputed values (`source/build/qa/claims.md`, 75 / 75 OK).
- Within-context time–CO2 correlation recomputed from the run table: mean r = 0.956 (slide A5 says 0.96).
- **A4 provenance, corrected wording.** The brief states the reported reconstruction uses veh/s and that an earlier archive lists the original cross-validation code and predictions as unavailable. This repository does contain the archived analysis script (`routing_regime_study/analysis/results.py`, demand entered as veh/h ÷ 1000) and its results file (fold choices, no predicted costs). `source/scripts/verify_unit_sensitivity.py` reproduces identical values with veh/s and with thousands of veh/h (pooled 0.07649) and 0.27864 / 0.15059 with raw veh/h. The slide states both facts and does not claim the unit was chosen in advance.
- Spoken numbers are rounded (e.g. “thirty-one grams”, “zero point one five”); slide values are exact. 30.71 g is kept as published (not 30.72).
- D009 regret (0.02389) is drawn at true scale on the cost axis, so the coral segment is narrow; the exact subtraction is printed beside it.
- The fallback on slide 23 is presented as an implication to validate, not a tested result.

## 8. Values taken from archived drafts (not recomputable from the run table alone)

| Value | Slide | Source |
|---|---|---|
| weight sweep 78.1–81.7%, no selector decision changes, hindsight change only D011 | A5 | `routing_regime_study/final/src/p6b.tex` table *Sensitivity checks*; FINAL_MANUSCRIPT §4 |
| P95 changes 2 / 24, distance 0 / 24, stopped time 2 / 24 | A5 | same table |
| WAPE 14.71%, bias −0.32% (−0.315%), 232-run probe best in 3 of 8 panels, 21.62% vs 10% screen | A5 | FINAL_MANUSCRIPT `main.tex` (emission estimator paragraph) |
| seed-block 60.8 / 67.7 / 90.2%; training-only scaling 79.8% | A6 | `p6b.tex` / FINAL_MANUSCRIPT robustness paragraph |

## 9. Checks performed

| Check | Tool | Result |
|---|---|---|
| OOXML schema, relationships, content types | pptx skill `validate.py` | passed, both decks |
| 30 slides; unique shape IDs and `!!` names per slide; timing and build targets exist; no auto-advance; motion paths end on the slide | `qa_package.py` | 0 problems |
| Click steps vs script cues (full and short) | `qa_package.py` | all slides match; 34 main-talk clicks |
| Internal links resolve; each A-slide reachable from a talk slide and has a return link | `qa_package.py` | passed |
| Custom shows *Full talk 11:00* (01–24) and *Short route 7:30* resolve to the intended slides | `qa_package.py` | passed |
| Sections cover all 30 slides once | `qa_package.py` | passed |
| LibreOffice import of the animated deck | pptx → odp | 34 click groups and 22 motion paths imported, 30 pages |
| Every slide rendered and inspected at presentation scale (labels, wrapping, alignment, contrast, glyphs) | LibreOffice → PDF → PNG | fixed: wrapped titles and labels, hidden queue on 02, shadow artefacts, a fallback glyph in the slide 08 title |
| Intermediate build states and Morph previews | `build/storyboard_*.jpg` | reviewed: opening, context grid, D009, headroom, R2/R4, holdout |
| Claims vs recomputed data | `qa_claims.py` | 75 / 75 |
| PDF contains the final state of all 30 slides | rendered from the final-state build | 30 pages |
| Timing | word count model | full 10:58, short 7:18 (estimates) |

### Not run: live PowerPoint playback (pending)

Microsoft PowerPoint is not available in this Linux environment, and no desktop PowerPoint connection was exposed, so **no slideshow was played**. Still to test, in PowerPoint slideshow mode, on the presentation computer:

1. Morph on slides 02, 11, 12 and 13 (object matching, 0.7–1.0 s timing, the six cells moving onto the axis on 12).
2. The two motion paths (D009 tray on 13, 1,680 row on 19): end positions and smoothness.
3. Every click in order on slides 02–23 (34 steps), including With-Previous delays.
4. Both custom shows from start to end, and that the short show’s notes match.
5. Teal pills, A1–A6 bar, ‹ back links and the slide 24 index in slideshow mode.
6. Presenter view: notes readable; fonts Cambria/Calibri present; projector contrast.
The Morph previews in `source/build/storyboard_morph_*.jpg` are a linear interpolation made here for review; they approximate, but do not reproduce, PowerPoint’s rendering.

### Tools

Used: the Anthropic `pptx` skill (validation, LibreOffice rendering), python-pptx with hand-written OOXML for timing, Morph, sections and custom shows, Pillow for contact sheets. Not available in this session: Superdesign, Remotion, Deckary, desktop PowerPoint. Canva, Figma, Gamma and Moda connectors were available but not used: the deck contains unpublished results, and the brief requires explicit authorisation before sharing them; the design exploration was done locally instead.

## 10. Rubric (self-assessment after the checks above)

| Criterion | Score /5 | Evidence | Remaining limitation |
|---|---:|---|---|
| Scientific accuracy | 5 | 75 / 75 claims recomputed; ties, uncertainty markers and comparator labels checked | author spelling to confirm; A5–A6 values from drafts |
| Audience comprehension | 4 | one message per slide; two sets of six explained before results; D009 worked example | slide 09 is dense for a first view |
| Visual hierarchy | 4 | consistent header, encodings and grid; dark bookends | slides 07–08 and 16 are text-led |
| Projection legibility | 4 | titles 34 pt, labels ≥ 17 pt on talk slides | grid IDs and footers at 11 pt are deliberately secondary; backup text 14–17 pt |
| Animation purpose | 4 | 34 steps, each tied to a spoken cue; no exit effects | live playback not yet verified |
| Timing | 4 | estimates 10:58 and 7:18 | full route is close to 11:00; needs a timed rehearsal |
| Technical reliability | 4 | validator, package QA, LibreOffice import | PowerPoint playback pending |

## 11. Rebuild

From `presentation_TORS26/source/` (Python 3.11, python-pptx 1.0.2, lxml, Pillow, numpy, scikit-learn; LibreOffice and poppler for rendering):

```bash
python3 scripts/verify_numbers.py .          # runs.csv -> data/numbers.json
python3 scripts/verify_unit_sensitivity.py    # A4 sensitivity -> data/unit_sensitivity.json
python3 scripts/build_deck.py                 # decks, states, timing, animation map
python3 scripts/qa_package.py && python3 scripts/qa_claims.py
python3 scripts/render.py                     # PDF, PNG, contact sheet, storyboards
python3 scripts/prototypes.py                 # opening composition study
python3 scripts/make_docs.py
```

Scripts: `pptlib.py` (drawing + animation layer), `scenes.py` (the 30 slides), `notes.py` (scripts and backup answers), `build_deck.py`, `render.py`, `qa_*.py`, `make_docs.py`. Assets: `assets/` (logos), `data/` (run table and derived numbers).
