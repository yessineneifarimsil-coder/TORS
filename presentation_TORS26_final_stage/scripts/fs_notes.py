"""Speaker notes for the 24 talk slides of TORS26_Conference_Final_Stage.pptx and the six hidden backups.
Spoken English; [CLICK] just before each reveal, [PAUSE] at the three moments the audience should think;
details and jury answers under [IF ASKED]. Planned time per slide = spoken words at one rate + 1.2 s per click +
2.5 s per pause + 1.5 s for a slide that builds by itself + 1 s per slide change; the rate is solved so that the
talk, thank-you included, plans 14:00."""
import re

P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"

SCRIPT = {
    1: "Good morning. I am Yassine Neifar, and this is joint work with my supervisors, Ahmed Frikha and Nadir Farhi. "
       "It asks a simple operational question: which routing policy should a city run, and when should it switch?",
    2: "The talk follows one route with three stops: when the preferred policy changes, what we gain by switching, "
       "and whether the rule holds at demand levels it has never seen.",
    3: "Picture yourself as the operator of this network: twelve signalised junctions, and a main flow from O to D "
       "over three corridors. Before traffic starts, you switch on one policy for that flow. [CLICK] Shortest path, "
       "SP, takes the shortest route. Dynamic travel time, DTT, takes the fastest route on recent travel times. "
       "TECO10 takes the lowest estimated CO2 route within ten percent of the fastest. [CLICK] Why does the route "
       "matter? Distance, stops at signals and waiting in queues shape travel time, energy use and emissions. We "
       "measure two of them: journey time and tailpipe CO2.",
    4: "Here is one situation: twelve hundred vehicles per hour, lower corridor restricted, and the balanced plan, "
       "twenty-six seconds of green each way. [CLICK] DTT has the lowest cost, clearly ahead of SP.",
    5: "Now I change only the green split: thirty-six seconds east–west, sixteen north–south. Same demand, same "
       "restriction. Now SP beats DTT, and SP and TECO10 are exactly tied: same routes, same cost. [PAUSE] [CLICK] So "
       "if the same traffic needs a different policy, when should we switch?",
    6: "That is our decision. Before the episode, the operator knows the scheduled demand, the planned "
        "restriction and the signal plan. A selector turns that into one policy. For each policy, the tree "
        "predicts journey time and tailpipe CO₂. We combine those predictions using the same cost formula and "
        "choose the policy with the lowest predicted cost. [CLICK] The policy then assigns the routes, unchanged; "
        "we evaluate only the choice. [CLICK] Previous studies showed that routing performance depends on traffic "
        "conditions and on signal control. We ask whether an operator can use information available before "
        "traffic starts to choose a routing policy, and how much that saves compared with one policy everywhere.",
    7: "The benchmark is a full factorial: three demand levels, four restriction settings and two signal plans give "
       "twenty-four contexts. SP, DTT and TECO10 are the portfolio. [CLICK] Each context gets six routing "
       "configurations, the three policies plus three checks, with three paired seeds: eighteen runs. A seed gives "
       "every policy the same traffic. [CLICK] Four hundred and thirty-two simulations, but only twenty-four "
       "decisions: each context is one choice, and its runs are the evidence.",
    8: "To compare policies we need one score: equal weight on journey time and tailpipe CO2, each divided by a fixed "
       "reference. Regret is the extra cost of the policy we chose. [CLICK] Run fixed DTT everywhere: the mean cost "
       "is about 0.845. [CLICK] Pick the best policy in each context with hindsight: about 0.815. [CLICK] The "
       "difference, 0.030, is the regret of fixed DTT: all the room a selector can win.",
    9: "Here is the best policy in each of the twenty-four contexts. [CLICK] At low demand, SP wins everywhere, three "
       "times tied with TECO10. [CLICK] At high demand, DTT wins everywhere. [CLICK] In the middle, it depends on the "
       "restriction and the signal plan. Green bars are exact ties; dashed frames are margins three seeds cannot "
       "resolve. Every policy wins somewhere.",
    10: "Where does SP hand over to DTT? With three tested levels, we can only place the switch inside an interval. "
        "[CLICK] Under the balanced plan, it lies between seven-twenty and twelve hundred. [CLICK] Under arterial "
        "priority, it moves to the next interval in three of four settings. [CLICK] The central restriction is the "
        "exception. The size of the shift was not measured.",
    11: "Why does SP lose at high demand? [CLICK] At low demand it is faster: its routes are shorter. At twelve "
        "hundred it is already about a hundred seconds slower. [CLICK] At sixteen-eighty, about a hundred and "
        "fourteen extra seconds are spent in the network... [CLICK] ...and four hundred and forty-one before "
        "entering it, out of five hundred and fifty-five. At the highest demand, SP's routes are still shorter, "
        "but most of its extra journey time is spent waiting to enter the network.",
    12: "So the preferred policy does change. What do we gain by switching?",
    13: "To measure that gain honestly, the selector must choose for contexts it has not seen. [CLICK] Each "
        "context takes its turn as the test case, with its three seeds held out together; here, D009. We refit "
        "the selector using the other 23 contexts. To compare decisions on a common scale, the main analysis uses "
        "the same scoring references in every fold.",
    14: "First, the fixed policies. Fixed SP and fixed TECO10 have large regrets; fixed DTT is the best fixed choice. "
        "[CLICK] The gap between the worst and the best fixed policy is almost ten times the room left for adapting. "
        "So pick the right fixed policy first. [CLICK] Now let us zoom on fixed DTT and the selector.",
    15: "On this zoomed axis, the selector's regret is 0.006, against 0.030 for fixed DTT. [CLICK] That is 79.9 "
        "percent of fixed DTT's regret avoided, with the lowest cost in twenty-one of twenty-four contexts. It is a "
        "share of decision regret, not a cut in time or emissions. [CLICK] The gain comes from seven-twenty and "
        "twelve hundred; at sixteen-eighty, DTT was already right.",
    16: "What does it mean physically? [CLICK] About thirteen seconds less journey time per vehicle than fixed DTT, "
        "around three percent. [CLICK] And about thirty-one grams less tailpipe CO2 per vehicle. Real, but modest: "
        "fixed DTT is already a strong choice.",
    17: "Do we need a tree for this? Under the balanced plan the rule is: SP up to nine-sixty vehicles per hour, "
        "DTT above. [CLICK] Under arterial priority, the threshold moves to fourteen-forty. Two thresholds in "
        "total, fitted parameters, not measured switch points. [CLICK] This rule, R2, matches the tree: the same "
        "cost in each of the twenty-four original contexts, and the lowest cost in the same twenty-one. That "
        "agreement was observed on the original grid. Does it survive when we test a new demand level?",
    18: "So, the third stop: validation.",
    19: "So far, the test context's demand level was always in training. What if an entire demand level is new? "
        "[CLICK] We train on the sixteen contexts of two levels and test on the eight of the third, three times.",
    20: "Here the verdict depends on the comparator. [CLICK] With sixteen-eighty held out, fixed DTT, the best "
        "single policy on the full benchmark, has zero regret. The tree, fitted on the two other levels, loses "
        "about fifteen hundredths. And TECO10, the fixed policy those same training levels would select, loses "
        "almost sixty hundredths. [CLICK] Over the three folds the order is the same: about three, eight and "
        "twenty-two hundredths. At seven-twenty the tree slightly beats fixed DTT; at twelve hundred they tie. So "
        "the tree beats the fixed policy you could pick from the training data; fixed DTT wins only because it "
        "was named knowing the held-out level.",
    21: "Then a stricter check on the same network: one hundred and forty-four new runs at ten-eighty and "
        "thirteen-twenty, new seeds, selectors frozen beforehand. [CLICK] Fixed DTT: regret about five hundredths, "
        "best in eight of sixteen. Rule R2: about 0.013, best in fourteen. [CLICK] The tree: about 0.010, lower "
        "regret, but best in only thirteen. [PAUSE] So R2 wins more often, yet the tree loses less. [CLICK] The size "
        "of the mistakes explains it: one of R2's two misses is large.",
    22: "Here is that miss: arterial priority, central corridor restricted. The rule says SP up to fourteen-forty. "
        "[CLICK] A new demand arrives: thirteen-twenty. Which policy will the rule pick? [PAUSE] [CLICK] It falls in "
        "the SP zone, so R2 picks SP. [CLICK] But DTT has the lowest cost, and SP the highest: a regret of about "
        "eighteen hundredths. [CLICK] At ten-eighty, SP was still best. So the real switch lies between ten-eighty and "
        "thirteen-twenty, below the fitted threshold.",
    23: "Three things to remember. One: on this network, the signal plan alone can reverse the best routing policy. "
        "[CLICK] Two: knowing the demand and the signal plan is enough to recover most of the gain on the original "
        "grid, about thirteen seconds and thirty-one grams of CO2 per vehicle versus fixed DTT. [CLICK] Three: new "
        "demands confirm the value and show one identifiable limit, at thirteen-twenty with the central restriction. "
        "This is one synthetic network, one main flow and three paired seeds; outside the studied range, falling back "
        "to a fixed policy is a strategy still to test.",
    24: "Thank you for your attention. I am happy to take your questions.",
}

EXTRA = {
    1: "[IF ASKED] Submitted and programme title: Regime-Dependent Selection of Urban Routing Policies: Decision "
        "Value and Generalisation Limits in a Signalised Network (IC_TORS'26, submission 769337). Mohamed Yassine "
        "Neifar: OLID Laboratory, ISGI, University of Sfax, and COSYS-GRETTIA, Université Gustave Eiffel.",
    3: "[IF ASKED] 29 legal O–D paths; one route per vehicle at departure, full compliance, no en-route rerouting. "
       "Eco-routing alone (ECO) is a check, not a portfolio policy: backup A6.\nSOURCE: paper §4.1, §4.2, Tables 1–2.",
    4: "[IF ASKED] Context D015 (balanced): cost SP 1.315, TECO10 0.991, DTT 0.896. Margin SP − DTT = +0.4196 ± 0.0334 "
       "over 3 paired seeds.",
    5: "[IF ASKED] Context D016 (arterial priority): SP 0.5999, TECO10 0.5999, DTT 0.6954; margin −0.0954 ± 0.0129. "
       "SP and TECO10 assign the same routes in every seed, hence identical cost.\nSOURCE: paper Table 3; archived "
       "runs.",
    6: "[IF ASKED] The selector is a depth-3 regression tree on the three known inputs; it predicts journey time "
        "and tailpipe CO₂ for each policy, applies the cost of slide 8 to those predictions and picks the lowest "
        "predicted cost. Prediction errors are large (44.6 s, 82.4 g), yet 21 of 24 choices are right: decision "
        "quality, not prediction accuracy (backup A4). Falek et al. (2021, J. Intell. Transp. Syst.): real-time "
        "re-routing pays off mainly in rush hours, on long routes. Xie et al. (2014, Transp. Res. Rec. 2466): "
        "route-choice models perform differently under coordinated (SYNCHRO) and adaptive (SURTRAC) signal "
        "control. Algorithm selection: Rice (1976).",
    7: "[IF ASKED] The three checks are TECO05, TECO15 and ECO. A margin is called resolved when it exceeds two standard "
       "errors over three seeds: descriptive, not a significance test; 22 of 24 margins are resolved.",
    8: "[IF ASKED] Exact references: 542.8443345 s and 1,263.5148274 g, the benchmark means over all contexts and "
       "portfolio policies, fixed for every context. Full precision: 0.84486 − 0.81467 = 0.03019; the paper reports "
       "0.03018 from per-context costs. Hindsight = best choice in each context separately; fixed DTT = best single "
       "policy over the whole benchmark.",
    9: "[IF ASKED] Exact SP = TECO10 ties: D002, D004, D008 at 720 and D010, D012, D016 at 1,200, all arterial. "
       "Unresolved SP–DTT margins (dashed): balanced central at 720 (−0.0195 ± 0.0220) and arterial central at 1,200 "
       "(+0.0488 ± 0.0423).",
    10: "[IF ASKED] 480 veh/h is the spacing of the original grid (720, 1,200, 1,680), not a measured shift. Mean margin "
        "SP − DTT at 1,200 veh/h: +0.5209 balanced, −0.0763 arterial. Interval widths: backup A2.",
    11: "[IF ASKED] Exact: Δjourney −17.9 / +102.8 / +554.9 s; Δinsertion (waiting to enter) 0.0 / +18.1 / +441.2 "
        "s; in-network difference at 1,680: +113.7 s. Speeds 720 → 1,680: SP 37.8 → 18.3 km/h, DTT 38.4 → 23.8 "
        "km/h. Waiting to enter at 1,680: SP 447.5 s, DTT 6.3 s. A decomposition, not a causal proof.\nSOURCE: "
        "paper Table 4, §6.6.",
    13: "[IF ASKED] Fitted on the training fold, where it applies: the selector's parameters, its internal "
        "scales, the rule thresholds and the choice of the training fixed policy. The two normalisation "
        "references of the main evaluation (542.844 s and 1,263.515 g) stay fixed in every fold. The variant that "
        "also recomputes the evaluation references on the training contexts gives 79.8 % of the gap avoided, "
        "against 79.9 % in the main analysis (backup A3).",
    14: "[IF ASKED] Fixed SP 0.31825, fixed TECO10 0.20757, fixed DTT 0.03018, tree 0.00606. 0.31825 − 0.03018 = "
        "0.28807 = 9.5 × 0.03018.",
    15: "[IF ASKED] (0.03018 − 0.00606) / 0.03018 = 79.9 %. Per level, fixed DTT → tree: 0.03422 → 0, 0.05633 → "
        "0.01818, 0 → 0. The two axes have their own graduations; no zoom factor is claimed.",
    16: "[IF ASKED] Exact: 425.17 s → 412.17 s (−13.00 s, −3.06 %); 1,145.36 g → 1,114.64 g (−30.71 g, −2.68 %). "
        "Hindsight reference: 409.25 s and 1,106.12 g (lowest combined cost per context, not lowest time or CO2 "
        "separately).",
    17: "[IF ASKED] 'Matches': R2 and the depth-3 tree reach the same cost in each of the 24 original contexts "
        "(mean 0.00606, max 0.11545) and the lowest cost in the same 21. In three exact ties (D010, D012, D016) "
        "R2 names SP and the tree names TECO10, at identical cost. Both miss D009, D011 and D014, where TECO10 "
        "alone is best. R1 (one threshold) 0.01878; R3 (depth 1) 0.01417: backup A4.",
    19: "SOURCE: paper §4.6, §5.1 (E3), §6.7.",
    20: "[IF ASKED] Full precision, per held-out level (fixed DTT on the full benchmark / tree / fixed policy "
        "selected on the training levels): 720: 0.03422 / 0.02456 / DTT 0.03422; 1,200: 0.05633 / 0.05633 / DTT "
        "0.05633; 1,680: 0 / 0.14856 / TECO10 0.58020; means 0.03018 / 0.07649 / 0.22359.\nSOURCE: paper §6.7, "
        "paragraph 'Demand-level transfer', which reports 0.58020 and 0.22359; the values were also reproduced "
        "from the archived per-level results.",
    21: "[IF ASKED] Exact: fixed DTT 0.04977 (8/16), R2 0.01298 (14/16), full tree R4 0.00995 (13/16). A six-cell "
        "lookup rule reproduces all 16 decisions of the full tree. R2's misses: E007 (0.025) and E014 (0.183); the "
        "tree's: E006 (0.054), E007 (0.025), E014 (0.080). Seeds 8201–8203; D014 replayed exactly before the "
        "campaign.\nSOURCE: additional campaign E5, extended version of the paper §6.8, Table 7.",
    22: "[IF ASKED] E014 (1,320, central, arterial): cost DTT 0.794, TECO10 0.875, SP 0.977; R2 regret 0.18277; the "
        "full tree picks TECO10 (regret 0.0805). E006 (1,080): SP 0.622, TECO10 0.676, DTT 0.706. In six of the eight "
        "arterial contexts SP and TECO10 take exactly the same routes; they differ only with the central restriction. "
        "Margins SP − DTT: −0.0845 ± 0.0078 at 1,080 and +0.1828 ± 0.0551 at 1,320.",
    23: "[IF ASKED] 'Most of the gain' = 79.9 % of fixed DTT's regret under leave-one-context-out. The fallback is the "
        "paper's recommendation outside the tested range; it was not itself simulated. Scope: backup A5.",
    24: "[IF ASKED] Backups A1–A6 are hidden slides: advancing past this slide ends the show. Click a button at the "
        "bottom right: it zooms into that backup; '← Thank you' on each backup zooms back here. Without the mouse: "
        "type the slide number (25–30) and press Enter.\nQ&A MAP (number, then Enter): 3 network and policies · 4–5 "
        "the signal flip · 7 benchmark · 8 cost and regret · 9 matrix · 10 switch intervals · 11 waiting to enter · "
        "13 one context out · 14–15 regret and zoom · 16 13 s and 31 g · 17 rule R2 · 19–20 held-out level · 21 new "
        "runs · 22 the 1,320 exception · 23 takeaways.",
}

WORDS = lambda t: len(re.sub(r"\[[^\]]*\]", " ", t).split())
fm = lambda x: f"{int(x) // 60}:{int(x) % 60:02d}"


def apply(SL, total_s=840):
    words = {i: WORDS(SCRIPT[i]) for i in SCRIPT}
    tot = sum(words.values())
    clicks = {i: SCRIPT[i].count("[CLICK]") for i in SCRIPT}
    pauses = {i: SCRIPT[i].count("[PAUSE]") for i in SCRIPT}
    assert sum(pauses.values()) == 3
    auto = {}
    for i in SCRIPT:
        t = SL[i - 1]._element.find(P + "timing")
        auto[i] = bool(t is not None and any(c.get("evt") == "onBegin" for c in t.iter(P + "cond")))
    fixed = sum(1.2 * clicks[i] + 2.5 * pauses[i] + (1.5 if auto[i] else 0) + 1.0 for i in SCRIPT)
    rate = tot / ((total_s - fixed) / 60)
    end, plan = 0.0, {}
    for i in range(1, 25):
        d = words[i] / rate * 60 + 1.2 * clicks[i] + 2.5 * pauses[i] + (1.5 if auto[i] else 0) + 1.0
        start = end
        end += d
        plan[i] = (round(end) - round(start), round(end))
    for i in range(1, 25):
        head = (f"TIME {fm(plan[i][0])}  |  ends at {fm(plan[i][1])}  |  clicks: {clicks[i]}  |  pauses: {pauses[i]}"
                + ("  (builds by itself)" if auto[i] else ""))
        body = SCRIPT[i].replace(" [CLICK]", "\n[CLICK]")
        SL[i - 1].notes_slide.notes_text_frame.text = head + "\n" + body + ("\n" + EXTRA[i] if i in EXTRA else "")
    for k in range(6):
        nf = SL[24 + k].notes_slide.notes_text_frame
        t = nf.text
        t = t.replace("‘↩ Thank you’", "‘← Thank you’").replace("'↩ Thank you'", "'← Thank you'")
        nf.text = t
    print(f"notes: {tot} spoken words, {rate:.0f} words/min, plan {fm(plan[24][1])} with Thank you, "
          f"{sum(clicks.values())} clicks")
    return plan
