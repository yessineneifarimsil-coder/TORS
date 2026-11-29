"""Speaker notes: condensed English script (~1,250-1,300 spoken words), click/pause cues and timing headers.
Planned time per slide = spoken words at a common rate + 1.2 s per click + 3 s per pause + 1.5 s per slide;
the rate is solved so that the talk plans to 14:00."""
import re

SECTION = {1: "Cover and outline", 2: "Cover and outline", **{i: "Motivation" for i in (3, 4, 5)},
           **{i: "Study design" for i in range(6, 12)}, **{i: "When to switch" for i in (12, 13, 14)},
           **{i: "Value of switching" for i in range(15, 19)}, **{i: "Validation" for i in range(19, 24)},
           24: "Conclusion", 25: "Closing"}

SCRIPT = {
    1: "Good morning. I am Mohamed Yassine Neifar, and this is work from my thesis with Ahmed Frikha and Nadir Farhi. "
       "The question is simple: when should a network operator change the routing policy, and does that choice still "
       "hold at demands it has not seen?",
    2: "The talk follows this avenue: six stops. Motivation, study design, when to switch, the value of switching, "
       "its validation, and the conclusion. The tabs at the top of each slide show where we are.",
    3: "Same origin, same destination, on a small signalised network. [CLICK 1] Route A is shorter, but it crosses "
       "queues and repeated stops. [CLICK 2] Route B is longer, with smoother flow. [CLICK 3] Distance, stops and speed "
       "shape journey time, energy use and CO2; we measure journey time and tailpipe CO2. [CLICK 4] So, for an operator, "
       "the better objective can change with demand, the signal plan or a restriction. When should another policy be "
       "chosen?",
    4: "Previous studies optimise the route itself: travel-time rerouting, as in Pan and colleagues. [CLICK 1] "
       "Eco-routing, with emission estimates and sometimes a travel-time constraint. [CLICK 2] Xie and colleagues "
       "studied route choice together with signal control. [CLICK 3] Our question sits one level up: when should an "
       "operator switch between established policies, and will that choice hold at new demands?",
    5: "Here is the decision we study, drawn as a light bulb made of roads. Before the episode, the operator knows three things. [CLICK 1] Demand, the announced "
       "restriction and the signal plan feed one policy selector. [CLICK 2] The selector lights one policy, here D-T-T, "
       "for the whole episode. Then, at each departure, that policy assigns the vehicle its route. The policies themselves are not changed; only the choice between them.",
    6: "The network is a synthetic mesh: twelve signalised junctions, one main origin-destination pair and twenty-nine "
       "legal routes. The central corridor is the shortest; the upper and lower corridors differ in speed and lanes. "
       "At most one of three marked restrictions is active, and four background streams cross the mesh.",
    7: "The portfolio holds three established policies. S-P, the violet circle, takes the shortest distance. "
       "[CLICK 1] D-T-T, the amber triangle, minimises estimated travel time, so it can detour. [CLICK 2] TECO-ten, "
       "the green diamond, takes the lowest estimated emissions among routes at most ten percent slower than the "
       "fastest. We use them as they are.",
    8: "A context is what the operator knows in advance: three demand levels, [CLICK 1] four restriction settings, "
       "[CLICK 2] and two signal plans, twenty-four contexts. Take D-zero-zero-nine: twelve hundred vehicles per hour, "
       "no restriction, balanced timing. We will follow this cell.",
    9: "Inside that one context, [CLICK 1] the three portfolio policies run, [CLICK 2] plus two other TECO allowances "
       "and pure eco-routing as checks. [CLICK 3] Each seed gives every configuration the same traffic. Averaging three "
       "seeds turns four hundred and thirty-two runs into twenty-four decision cases.",
    10: "Each context and policy gets one score: journey time and tailpipe CO2, each divided by a fixed reference and "
        "weighted one half. Lower is better, on one common scale for every context. The references are benchmark-wide means, and the three repetitions of a context are averaged before scoring.",
    11: "Three rules and a floor. R-zero fixes the best training policy. R-two reads the signal plan and one demand "
        "threshold: S-P below it, D-T-T above. R-four is a depth-three regression tree that predicts the cost of all three policies and takes the lowest. R-five, "
        "hindsight, is the floor.",
    12: "This map shows the lowest-cost policy in each context. [CLICK 1] At seven-twenty, S-P leads everywhere; at "
        "sixteen-eighty, D-T-T does. [CLICK 2] At twelve hundred there is no single winner: TECO-ten alone in three, D-T-T in two, and S-P tied with TECO-ten in three. [CLICK 3] Watch these two "
        "cells: twelve hundred, lower restriction.",
    13: "Demand stays at twelve hundred with the lower restriction; only the signal plan changes. Balanced timing: "
        "D-T-T is lowest. [CLICK 1] Arterial priority: S-P beats D-T-T and ties TECO-ten. The ranking reverses. [PAUSE] "
        "[CLICK 2] Across demand, under arterial priority the switch moves up, to between thirteen-twenty and "
        "sixteen-eighty, in three of four settings. With a central restriction, it lies between ten-eighty and "
        "thirteen-twenty.",
    14: "That suggests R-two. Under balanced timing: S-P up to nine-sixty, D-T-T above. [CLICK 1] Under arterial "
        "priority, the fitted threshold is fourteen-forty. [CLICK 2] But with a central restriction, D-T-T already "
        "leads at thirteen-twenty, and R-two still chooses S-P. The thresholds are fitted parameters, not observed switch points.",
    15: "To evaluate a selector, we fit it without the context we test. [CLICK 1] D-zero-zero-nine leaves the grid with "
        "its three replications; we fit on the other twenty-three, and let the selector choose for it. Every context takes its turn. Each test is a new combination of known conditions, not a new regime.",
    16: "Here is that held-out case. Which policy would you activate? [PAUSE] [CLICK 1] The rule can output S-P or "
        "D-T-T; the tree can also output TECO-ten. [PAUSE] [CLICK 2] Both choose D-T-T. [CLICK 3] Observed, TECO-ten "
        "is best, at zero point eight seven one. [CLICK 4] The difference between the chosen and the best observed cost, zero point zero two four, is the regret.",
    17: "Averaged over the twenty-four held-out contexts, fixed D-T-T leaves zero point zero three. [CLICK 1] Both "
        "selectors reach zero point zero zero six; hindsight is zero. [CLICK 2] Switching closes seventy-nine point nine "
        "percent of that distance: a share of the decision gap, not an eighty percent cut in cost. [CLICK 3] Per vehicle, that is thirteen seconds and "
        "thirty-one grams of CO2 less than fixed D-T-T.",
    18: "Does the tree add anything? [CLICK 1] Both reach the same observed cost in all twenty-four contexts. [CLICK 2] "
        "They differ only in the names of tied policies, and both miss the three contexts where TECO-ten alone is best. Inside the grid, two thresholds match the tree.",
    19: "Now a harder test. [CLICK 1] We hold out the whole sixteen-eighty row and fit on the two lower levels: a demand "
        "never seen in training. In the earlier test, every demand level stayed in training.",
    20: "At sixteen-eighty, D-T-T is lowest in all eight test contexts. [CLICK 1] The tree's regret is zero point one "
        "four nine. [PAUSE] [CLICK 2] The fixed policy chosen on the training data, TECO-ten, scores zero point five "
        "eight. Fixed D-T-T scores zero, but only in hindsight: it was identified with the full benchmark in view.",
    21: "Over the three holdouts, the tree beats the training-chosen policy, zero point zero seven six against zero point "
        "two two, but trails hindsight D-T-T, at zero point zero three. The fold that breaks the tree is the unseen high demand.",
    22: "Now the validation. We added two demands on the same network, ten-eighty and thirteen-twenty: sixteen new "
        "contexts, one hundred and forty-four runs with new seeds, and every selector frozen beforehand. [CLICK 1] "
        "Mean regret: fixed D-T-T zero point zero five, R-two zero point zero one three, the tree zero point zero one, "
        "and a simple three-policy rule makes the same sixteen decisions as the tree. Frozen R-two beat fixed D-T-T at "
        "both demands, on average. [CLICK 2] Under arterial priority, TECO-ten ties S-P in six of eight contexts. With a central "
        "restriction, all three seeds favour S-P at ten-eighty and TECO-ten at thirteen-twenty, where D-T-T is best. Access to TECO-ten changes the outcome in two contexts only, once for the better and once for the worse.",
    23: "So the evidence covers three sampled demands plus two validation demands, on one synthetic network, with "
        "routing at departure and full compliance. There, we see when the preferred policy changes and what selection recovers. Beyond that range, on other networks, or with partial compliance and en-route rerouting, it is untested; a fixed fallback is a proposal to test.",
    24: "To conclude. S-P at low demand, D-T-T at high demand; in between, the signal plan and the restriction decide. "
        "Two thresholds close eighty percent of the gap and, frozen, still beat fixed D-T-T at the new demands. At an "
        "unseen high demand, the tree falls behind hindsight D-T-T. Next: beyond the sampled range, a calibrated network, and a tested "
        "fallback.",
    25: "Thank you. I am happy to take questions.",
}

TAIL = {
    5: "IF ASKED: This study compares the same policies under controlled conditions, measures the gain over one fixed "
       "policy, and tests transfer to new demands. The bulb is a schematic; the selector is R0, R2 or R4 (slide 11).",
    9: "IF ASKED: Is the comparison fair? Every configuration runs on the same network, demand manifest, signal plan, "
       "fleet and catalogue of 29 legal routes, and meets the same three seeds (8101-8103) in each context. All 432 runs "
       "completed and were kept. Routes are assigned once, at departure; DTT and TECO use the last complete 60-s "
       "interval. Not simulated: en-route rerouting and partial compliance.",
    13: "IF ASKED: How sure is the switch? Eight intervals, one per restriction and signal plan. Descriptive rule: "
        "SP-DTT margin above two standard errors over three seeds. With 1,080 and 1,320 veh/h (new seeds 8201-8203), "
        "7 of 8 intervals are resolved at both ends (6 of 8 before). Arterial priority: 1,320-1,680 with no, upper or "
        "lower restriction; 1,080-1,320 with the central restriction. Balanced timing, non-central: the supported "
        "interval stays 720-1,200 (at 1,080 one of three seeds still favours SP). Balanced, central: the mean changes "
        "sign between 720 and 1,080, but the 720 end is not established. Six contexts are exact SP = TECO10 ties, all "
        "under arterial priority.",
    14: "IF ASKED: 960 and 1,440 veh/h are fitted parameters of R2, not observed switch points. Counter-example: "
        "arterial priority with a central restriction, 1,320 veh/h (context E014): DTT has the lowest cost, R2 chooses "
        "SP, regret 0.183. The tree chose TECO10 there (regret 0.080).",
    20: "IF ASKED: Hindsight DTT is identified with the full benchmark in view; the training-chosen policy uses the two "
        "training levels only. Tree: TECO10 in 4 of 8 test contexts.",
    21: "IF ASKED: Per fold (tree / hindsight DTT / training-chosen fixed policy): 720 held out 0.02456 / 0.03422 / DTT "
        "0.03422; 1,200 held out 0.05633 / 0.05633 / DTT 0.05633; 1,680 held out 0.14856 / 0 / TECO10 0.58020. With "
        "demand in raw veh/h, the 1,200 fold falls exactly on a midpoint threshold and the pooled tree regret becomes "
        "0.15059 (0.07649 with demand in veh/s or thousands of veh/h).",
    22: "IF ASKED: By demand, mean regret (fixed DTT / R2 / tree): 1,080 veh/h 0.0558 / 0.0031 / 0.0098; 1,320 veh/h "
        "0.0438 / 0.0228 / 0.0101. Lowest-cost choices: fixed DTT 8, R2 14, tree 13 of 16. Central restriction, 1,080: "
        "SP 28 s faster and 71 g CO2 lower than TECO10 per vehicle, so the tree loses 0.054 against R2. Central, 1,320: "
        "TECO10 33 s faster and 182 g lower than SP, but DTT is best (tree 0.080, R2 0.183). Before the campaign, the "
        "three archived runs of D014 (seed 8101) were replayed and reproduced exactly.",
    23: "IF ASKED: Would this hold on a real network? The numbers do not transfer; the procedure does. One synthetic "
        "mesh, one primary O-D pair, three fitting demands and two validation demands, routing at departure, full "
        "compliance. Seed-block check: 60.8%, 67.7% and 90.2% of the gap closed.",
    24: "IF ASKED: The finer demand grid has been run: 144 simulations at 1,080 and 1,320 veh/h (8 restriction/plan "
        "combinations x 3 portfolio policies x 3 new paired seeds), all valid; slide 22. Frozen R2 mean regret 0.0031 "
        "and 0.0228 against 0.0558 and 0.0438 for fixed DTT.",
}

WORDS = lambda t: len(re.sub(r"\[[^\]]*\]", " ", t).split())


def apply(SL, SCRIPT=SCRIPT, TAIL=TAIL):
    old_tail = {}
    for i, s in enumerate(SL, 1):
        t = s.notes_slide.notes_text_frame.text
        m = re.search(r"\n(IF ASKED:|REFERENCES:)", t)
        old_tail[i] = t[m.start() + 1:] if m else ""
    words = {i: WORDS(SCRIPT[i]) for i in SCRIPT}
    total = sum(words.values())
    assert 1250 <= total <= 1300, total
    clicks = {i: len(re.findall(r"\[CLICK \d+\]", SCRIPT[i])) for i in SCRIPT}
    pauses = {i: SCRIPT[i].count("[PAUSE]") for i in SCRIPT}
    fixed = sum(1.2 * clicks[i] + 3 * pauses[i] + 1.5 for i in SCRIPT)
    rate = total / ((840 - fixed) / 60)               # words per minute so that the plan is 14:00
    t_end, out = 0.0, {}
    for i in range(1, 26):
        dur = words[i] / rate * 60 + 1.2 * clicks[i] + 3 * pauses[i] + 1.5
        t_end += dur
        out[i] = (round(dur), round(t_end))
    out[25] = (out[25][0] + 840 - out[25][1], 840)    # absorb rounding on the closing slide
    fm = lambda x: f"{x // 60}:{x % 60:02d}"
    for i, s in enumerate(SL, 1):
        tail = TAIL.get(i)
        if tail is None:
            tail = old_tail[i]
        elif "REFERENCES:" in old_tail[i]:
            tail += "\n" + old_tail[i][old_tail[i].index("REFERENCES:"):]
        head = (f"SLIDE {i:02d} / 25  |  {SECTION[i]}  |  planned {fm(out[i][0])}, ends at {fm(out[i][1])}  |  "
                f"clicks: {clicks[i]}  |  pauses: {pauses[i]}")
        script = SCRIPT[i].replace(" [CLICK", "\n[CLICK")
        s.notes_slide.notes_text_frame.text = head + "\nSCRIPT: " + script + ("\n" + tail if tail else "")
    print(f"notes: {total} spoken words, {rate:.0f} wpm, planned 14:00")
    return clicks
