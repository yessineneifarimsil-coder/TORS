"""Speaker script for the Morph_Avance deck: the Creative script with the reworked slides rewritten."""
import notes as N

SCRIPT = dict(N.SCRIPT)
TAIL = dict(N.TAIL)

SCRIPT.update({
    2: "The talk follows this avenue: six stops. Motivation, study design, when to switch, the value of switching, "
       "its validation, and the conclusion. The tabs at the top of each slide show where we are.",
    3: "Same origin, same destination, on a small signalised network. [CLICK 1] Route A is shorter, but it crosses "
       "queues and repeated stops. [CLICK 2] Route B is longer, with smoother flow. [CLICK 3] Follow two vehicles: on "
       "route A one waits at two signals; on route B the other keeps moving and arrives first. Distance, stops and speed "
       "shape journey time, energy use and CO2; we measure journey time and tailpipe CO2. [CLICK 4] So the better "
       "objective can change with demand, the signal plan or a restriction. When should another policy be chosen?",
    5: "Here is the decision we study, drawn as a light bulb made of roads. Before the episode, the operator knows three "
       "things. [CLICK 1] Demand, the announced restriction and the signal plan feed one policy selector. [CLICK 2] The "
       "selector lights one policy, here D-T-T, for the whole episode. Then, at each departure, that policy assigns the "
       "vehicle its route. This is an illustration; the policies themselves are not changed.",
    6: "Now that mini-network at full scale: a synthetic mesh with twelve signalised junctions, one main "
       "origin-destination pair and twenty-nine legal routes. The central corridor is the shortest; the upper and lower "
       "corridors differ in speed and lanes. At most one of three marked restrictions is active.",
    9: "Follow this one context. [CLICK 1] Three candidate policies run in it, [CLICK 2] plus two other TECO allowances "
       "and pure eco-routing as checks. [CLICK 3] Each configuration meets the same three paired seeds, so every "
       "configuration faces the same traffic. Averaging the seeds turns four hundred and thirty-two runs into "
       "twenty-four decision cases.",
    11: "Four rules, read from left to right: inputs, decision, portfolio. R-zero fixes the best training policy. R-two "
        "reads the signal plan and one fitted demand threshold. R-four is a depth-three tree that predicts the cost of "
        "all three policies. R-five, hindsight, is only an evaluation floor.",
    13: "Demand stays at twelve hundred with the lower restriction; only the signal plan changes. Balanced timing is "
        "active: D-T-T is lowest. [CLICK 1] Switch to arterial priority: S-P beats D-T-T and ties TECO-ten, on the same "
        "axis from zero. The ranking reverses. [PAUSE] [CLICK 2] Across demand, under arterial priority the switch moves "
        "up, to between thirteen-twenty and sixteen-eighty, in three of four settings. With a central restriction, it "
        "lies between ten-eighty and thirteen-twenty.",
    14: "That suggests R-two. Its thresholds are fitted parameters; the intervals are experimental results. Balanced: "
        "S-P up to nine-sixty, D-T-T above. [CLICK 1] Arterial priority: the fitted threshold is fourteen-forty, and the "
        "observed change lies above thirteen-twenty. [CLICK 2] But with a central restriction, D-T-T already leads at "
        "thirteen-twenty, and R-two still selects S-P.",
    16: "Here is that held-out case. Which policy would you activate? [PAUSE] [CLICK 1] The rule can output S-P or "
        "D-T-T. [CLICK 2] The tree can also output TECO-ten. [PAUSE] [CLICK 3] Both choose D-T-T. [CLICK 4] Observed, "
        "TECO-ten is best, at zero point eight seven one. [CLICK 5] The difference, zero point zero two four, is the "
        "regret.",
    17: "Averaged over the twenty-four held-out contexts, fixed D-T-T leaves zero point zero three. [CLICK 1] Both "
        "selectors reach zero point zero zero six; hindsight is zero. [CLICK 2] The first bracket is the gain: "
        "switching closes seventy-nine point nine percent of that gap. [CLICK 3] The second is what remains, zero point "
        "zero zero six. [CLICK 4] Per vehicle, that is thirteen seconds and thirty-one grams of CO2 less than fixed "
        "D-T-T.",
    19: "Now a harder test. [CLICK 1] We hold out the whole sixteen-eighty row, eight contexts, and fit on the two lower "
        "levels: a demand never seen in training. In the earlier test, every demand level stayed in training.",
    20: "At sixteen-eighty, D-T-T is lowest in all eight test contexts. [CLICK 1] Hindsight fixed D-T-T: zero. The "
        "tree: zero point one four nine. [PAUSE] [CLICK 2] The fixed policy chosen on the training data, TECO-ten: zero "
        "point five eight.",
    21: "Pooled over the three holdouts: the training-chosen fixed policy, zero point two two; the tree, zero point zero "
        "seven six; hindsight D-T-T, zero point zero three. The tree beats what training alone would fix, and the fold "
        "that breaks it is the unseen high demand.",
    22: "Now the validation. Two more demands on the same network, ten-eighty and thirteen-twenty: sixteen new "
        "contexts, one hundred and forty-four runs with new paired seeds. The selectors were frozen before these runs. "
        "[CLICK 1] What transfers: at ten-eighty, R-two zero point zero zero three against zero point zero five six for "
        "fixed D-T-T; at thirteen-twenty, zero point zero two three against zero point zero four four. Over all sixteen, "
        "the tree and a simple three-policy rule make the same decisions. [CLICK 2] Where it gets harder: the central "
        "restriction under arterial priority. At ten-eighty, all three seeds favour S-P over TECO-ten. At "
        "thirteen-twenty, all three favour TECO-ten, but D-T-T is best of the three.",
    23: "So the evidence covers five discrete demands on one synthetic network: three sampled levels and these two "
        "validation levels, with routing at departure and full compliance. Beyond that range, or with partial "
        "compliance and rerouting, it is untested.",
    24: "To conclude. S-P at low demand, D-T-T at high demand; in between, the signal plan and the restriction decide. "
        "Two thresholds close eighty percent of the gap and, frozen, R-two still beats fixed D-T-T at both new demands. "
        "At an unseen high demand, the tree falls behind hindsight D-T-T. [CLICK 1] The route reaches its destination. Next: beyond the sampled range, a "
        "calibrated network, and a tested fallback.",
})

TAIL.update({
    3: "IF ASKED: The two vehicles are an illustration of the mechanism (motion paths), not simulation output.",
    6: "IF ASKED: Network details: junction spacing 400 m between columns, 300 m between rows; corridors 40 km/h one lane "
       "(upper), 50 km/h one lane (central, shortest), 60 km/h two lanes (lower); restriction segment 150 m at speed "
       "ratio 0.35; four background streams of 200 veh/h each.",
    11: "IF ASKED: R1 (one threshold for both plans) closes 37.8% of the gap and R3 (a depth-1 tree) 53.1%; R2 and R4 "
        "both reach 79.9%. R0, R2 and R4 use pre-episode information only and are refitted in every fold; R5 sees the "
        "observed costs and is not a selector.",
    14: "IF ASKED: 960 and 1,440 veh/h are fitted R2 parameters; R2 selects SP up to and including the threshold, DTT "
        "above. Balanced: the mean changes sign between 720 and 1,200 in all four restriction settings; supported at "
        "both ends in 3 of 4 (central: the 720 end is uncertain). Counter-example: arterial priority, central "
        "restriction, 1,320 veh/h (E014): DTT has the lowest cost, R2 selects SP (regret 0.183); the tree chose TECO10 "
        "(0.080).",
    16: "IF ASKED: R4 could choose TECO10 for D009 and chose DTT. Over the 24 tests, R2 and R4 reach the same observed "
        "cost in every context and 21 of 24 lowest-cost choices each; three decisions differ in name only, in ties.",
    17: "IF ASKED: 79.9% is the share of the regret gap between fixed DTT and the hindsight choice that switching closes. "
        "Per measured primary-flow vehicle: fixed DTT 425.17 s and 1,145.36 g; R2 and R4 412.17 s and 1,114.64 g "
        "(-13.00 s, -30.71 g).",
    22: "IF ASKED: Lowest-cost choices over the 16 contexts: fixed DTT 8, R2 14, R4 full and the 3-policy rule 13. "
        "Restricted to SP and DTT, R4 takes the same decisions as R2 on these 16 contexts. Access to TECO10 lowers the "
        "mean regret here (0.01298 to 0.00995) but loses one optimal choice. Under arterial priority SP and TECO10 tie "
        "exactly in 6 of 8 contexts. Central restriction: J(SP) - J(TECO10) = -0.054 at 1,080 (SP 28 s faster, 71 g "
        "lower) and +0.102 at 1,320 (TECO10 33 s faster, 182 g lower; DTT best). D014 (seed 8101) was replayed and "
        "reproduced exactly before the campaign.",
    24: "IF ASKED: Validation = two additional demand levels (1,080 and 1,320 veh/h) on the same synthetic network, new "
        "seeds 8201-8203, 144 runs, all valid. Frozen R2 mean regret 0.0031 and 0.0228 against 0.0558 and 0.0438 for "
        "fixed DTT.",
})
