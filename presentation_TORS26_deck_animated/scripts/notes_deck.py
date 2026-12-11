"""Speaker notes for the 24 talk slides (spoken English, [CLICK] and [PAUSE] cues, [IF ASKED] details) and the six
backups. Planned time per slide = spoken words at one rate + 1.2 s per click + 2.5 s per pause + 1.5 s for a slide
that builds by itself + 1 s per slide change; the rate is solved so that the talk, Thank you included, plans 14:00."""
import re

P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"

SCRIPT = {
    1: "Good morning. I am Yassine Neifar, from the University of Sfax and Université Gustave Eiffel, and this is joint "
       "work with Ahmed Frikha and Nadir Farhi. The talk is about a choice that route guidance usually takes for "
       "granted: which routing policy to run. Let me put you in the operator's seat.",
    2: "You operate this network: twelve signalised junctions, and traffic from O to D over three corridors with "
       "different speeds and lane counts. Dashed lines are cross traffic; the pink marks are possible restriction "
       "sites. [CLICK] Before each episode, you switch on one of three established policies. S-P takes the shortest "
       "path. D-T-T takes the lowest recent travel time. TECO-ten takes the lowest estimated CO2 among routes within "
       "ten percent of the fastest. Each vehicle gets one route, at departure. So which one would you pick?",
    3: "Here is one situation from our benchmark: twelve hundred vehicles per hour, with the lower corridor restricted. "
       "Under the balanced plan, D-T-T has the lowest cost. [CLICK] Now change only the green split: thirty-six "
       "seconds east–west, sixteen for the cross streets. Same demand, same restriction, and now S-P has the lowest "
       "cost, tied exactly with TECO-ten, which picks the same routes. [PAUSE] [CLICK] So which policy do you switch "
       "on, and what is switching worth?",
    4: "These pills are the portfolio the selector chooses from. It sees only what is known before the episode: "
       "scheduled demand, planned restriction and signal plan. [CLICK] Level one: from that information, the selector "
       "chooses one policy for the whole episode. [CLICK] Level two: that policy assigns each vehicle its route. We "
       "evaluate level one only; the policies themselves are unchanged. In Rice's terms, this is algorithm selection.",
    5: "Three questions follow. Where does the preferred policy change? What is adapting worth? And does it hold on "
       "contexts the selector has never seen? We answer them with decision regret, not prediction error.",
    6: "The benchmark crosses three demand levels, four restriction settings and two signal plans: twenty-four traffic "
       "contexts. [CLICK] Each context runs in SUMO under six routing settings with three paired seeds: four hundred and "
       "thirty-two runs, all completed. Three settings form the decision portfolio; the others are checks. Paired means "
       "one seed gives the same demand to every policy. The unit of decision is the context: twenty-four instances.",
    7: "One score compares the policies: journey time and tailpipe CO2, each divided by a fixed benchmark mean and "
       "weighted one half. Lower is better. [CLICK] Fixed D-T-T: four hundred and twenty-five seconds and eleven hundred "
       "and forty-five grams per vehicle, a cost of zero point eight four five. [CLICK] The best policy in every "
       "context, in hindsight, gives zero point eight one five. [CLICK] The gap, zero point zero three, is the regret "
       "of fixed D-T-T.",
    8: "First question: where does the preferred policy change?",
    9: "This is the lowest-cost policy in each of the twenty-four contexts. [CLICK] At seven-twenty, S-P wins all "
       "eight, three of them tied exactly with TECO-ten. [CLICK] At sixteen-eighty, D-T-T wins all eight. [PAUSE] "
       "[CLICK] At twelve hundred the answer splits: TECO-ten alone in three contexts, D-T-T in two, and S-P tied with "
       "TECO-ten in three. The dashed cells are a different thing: there, the S-P versus D-T-T margin is within two "
       "standard errors. So where exactly is the switch?",
    10: "For each restriction and plan, here is where S-P hands over to D-T-T. With three tested levels, we see "
        "intervals, not thresholds. [CLICK] Under the balanced plan, between seven-twenty and twelve hundred, in all "
        "four settings. [CLICK] Under arterial priority, the observed switch moves to the next demand interval, twelve "
        "hundred to sixteen-eighty, in three of four settings. [CLICK] The exception is the central restriction, whose "
        "interval rests on a margin the seeds do not agree on.",
    11: "Why does it flip? S-P's route is about two hundred and seventy metres shorter at every level; what changes is "
        "the price of using it. At seven-twenty, S-P is eighteen seconds faster. [CLICK] At twelve hundred, it is a "
        "hundred and three seconds slower. [CLICK] At sixteen-eighty, five hundred and fifty-five seconds slower, mostly "
        "waiting to enter the network. That is a decomposition, not a causal proof.",
    12: "Second question: what is adapting worth?",
    13: "First, how we test a selector. We fit it on twenty-three contexts, [CLICK] and let it choose for the "
        "twenty-fourth, which it has not seen. We repeat this for every context: twenty-four folds. The test context is "
        "a new combination, but its demand level, restriction and plan all appear in training.",
    14: "Start with fixed policies. Fixed S-P leaves a mean regret of zero point three two, TECO-ten zero point two "
        "one, D-T-T zero point zero three. [CLICK] The gap between the worst and the best fixed choice is nine and a half "
        "times the whole headroom that adaptation competes for. [CLICK] The tree selector leaves zero point zero zero "
        "six. Let me zoom in.",
    15: "Same three bars, with the axis ten times larger. [CLICK] The tree avoids seventy-nine point nine percent of "
        "fixed D-T-T's regret, and picks a lowest-cost policy in twenty-one of twenty-four contexts. [PAUSE] This is a "
        "share of the decision gap, not a cut in time or CO2. [CLICK] And it is concentrated: all of it at "
        "seven-twenty, about two thirds at twelve hundred, nothing to win at sixteen-eighty.",
    16: "In physical units, per measured vehicle and against fixed D-T-T: thirteen seconds less journey time, about "
        "three percent. [CLICK] And thirty point seven grams less tailpipe CO2, under three percent. The hindsight "
        "choice, which minimises the combined cost, would gain sixteen seconds and thirty-nine grams. Real, but modest.",
    17: "Do we need a learned model? Rule R-two uses one demand threshold per signal plan: S-P up to nine-sixty under "
        "balanced timing, up to fourteen-forty under arterial priority, and D-T-T above. [CLICK] Under the same "
        "held-out test, one shared threshold helps, a depth-one tree helps more, and R-two matches the depth-three "
        "tree. [CLICK] Same mean regret, zero point zero zero six, and a lowest-cost choice in the same twenty-one "
        "contexts. The value comes from the regime structure, not from model capacity.",
    18: "So far, each test held out one context. Now, two harder tests.",
    19: "Second protocol: hide a whole demand level. Here, sixteen-eighty. The tree is fitted on the sixteen contexts of "
        "the two lower levels, [CLICK] and must choose for the eight it has never seen. We repeat this for each level, "
        "and compare with two fixed references: D-T-T, the best single policy over the whole benchmark, and the fixed "
        "policy chosen on the fold's own training levels.",
    20: "Fold by fold. With seven-twenty or twelve hundred held out, the training data point to D-T-T, and the tree is "
        "as good or slightly better. [CLICK] With sixteen-eighty held out, D-T-T is best in all eight contexts. The "
        "tree, never trained this high, picks TECO-ten in half of them: zero point one five. The training levels would "
        "fix TECO-ten: zero point five eight. [PAUSE] [CLICK] On average, the tree beats the training-chosen policy, "
        "zero point zero seven six against zero point two two. Hindsight D-T-T is best, at zero point zero three, but "
        "it was named with the held-out level in view.",
    21: "Third protocol: new simulations. A hundred and forty-four runs at ten-eighty and thirteen-twenty vehicles per "
        "hour, on the same simulated network, with new seeds. Five selectors were frozen before any new run. [CLICK] "
        "Inside the range, the value holds: fixed D-T-T, zero point zero five; R-two, zero point zero one three; the "
        "tree with TECO-ten, zero point zero one.",
    22: "The new levels also narrow the switch. Grey bars are the original intervals; the dashed line is the fitted "
        "R-two threshold, a parameter, not an observation. [CLICK] Under arterial priority, three of four settings now "
        "switch between thirteen-twenty and sixteen-eighty. [CLICK] The central restriction switches earlier, between "
        "ten-eighty and thirteen-twenty. D-T-T is already best at thirteen-twenty, below the fitted fourteen-forty, so "
        "R-two picks S-P, with a regret of zero point one eight.",
    23: "So what does this benchmark justify? One: commit first to the right fixed policy. Here that is D-T-T; the "
        "wrong fixed choice costs nearly ten times what adaptation can win. [CLICK] Two: add one demand threshold per "
        "signal plan, refitted on each network. [CLICK] Three: declare the demand range you tested. Falling back to the "
        "fixed policy outside it is a strategy we still have to test. All of this is one synthetic network, one "
        "origin–destination flow and three seeds.",
    24: "Thank you. I am happy to take questions.",
}

EXTRA = {
    2: "SOURCE: manuscript §4.1, §4.2, Table 1, Table 2, Fig. 1.",
    3: "[IF ASKED] Both margins exceed two standard errors over the paired seeds: m = cost(SP) − cost(DTT) = +0.4196 "
       "(SE 0.0334) balanced, −0.0954 (SE 0.0129) arterial. In this arterial context (D016) TECO10 assigns the same "
       "routes as SP: identical cost in every seed.\nSOURCE: Table 3; archived runs for the tie.",
    4: "SOURCE: manuscript §1, §3.1; Rice (1976), doi:10.1016/S0065-2458(08)60520-3.",
    6: "[IF ASKED] A margin counts as resolved when its mean exceeds two standard errors over three seeds: descriptive, "
       "not a significance test. 22 of 24 margins are resolved. Seed-block hold-out keeps 60.8, 67.7 and 90.2 % of the "
       "headroom.\nSOURCE: manuscript §5.1, §5.2.",
    7: "[IF ASKED] Why this cost: backup A1. Check: 0.5 × 425.17/542.844 + 0.5 × 1145.36/1263.515 = 0.84486; hindsight "
       "0.81467; difference 0.03019 against 0.03018 in the paper.",
    9: "[IF ASKED] Exact SP = TECO10 ties (same routes, same cost in every seed): D002, D004, D008 at 720 veh/h and D010, "
       "D012, D016 at 1,200 veh/h, all under arterial priority. Unresolved SP–DTT margins (dashed): balanced central at "
       "720 (−0.0195 ± 0.0220) and arterial central at 1,200 (+0.0488 ± 0.0423). Intervals: backup A2.",
    10: "[IF ASKED] 480 veh/h is the spacing of the original grid (720, 1,200, 1,680), not a measured shift: the "
        "observations only place the switch inside an interval. Mean margin SP − DTT at 1,200 veh/h: +0.52 balanced, "
        "−0.08 arterial.\nSOURCE: Table 3, Fig. 3a, §6.2.",
    11: "SOURCE: Table 5 (Δdistance −250.3 / −288.0 / −277.2 m; Δjourney −17.9 / +102.8 / +554.9 s; Δinsertion 0.0 / "
        "+18.1 / +441.2 s); §6.6 speeds; §6.1 insertion delay 447.5 s vs 6.3 s.",
    13: "[IF ASKED] Everything the selector uses is refitted inside each fold; the three seeds of a context are always "
        "held out together. Leakage: backup A3.",
    14: "SOURCE: §6.4: fixed DTT 0.03018, fixed TECO10 0.20757, fixed SP 0.31825; best–worst 0.28807 = 9.5 × 0.03018.",
    15: "[IF ASKED] (0.03018 − 0.00606) / 0.03018 = 79.9 %: the share of fixed DTT's regret that switching avoids. Per "
        "level, fixed DTT → tree: 0.03422 → 0, 0.05633 → 0.01818, 0 → 0.",
    16: "[IF ASKED] 412.17 s and 1,114.64 g against 425.17 s and 1,145.36 g: −13.00 s (−3.06 %) and −30.71 g (−2.68 %). "
        "The hindsight reference (409.25 s, 1,106.12 g) is the lowest combined cost in each context, not the lowest "
        "time or the lowest CO2 separately.",
    17: "[IF ASKED] Two thresholds in total: 960 veh/h under the balanced plan and 1,440 veh/h under arterial priority; "
        "SP at or below the threshold, DTT above. R2 and the tree reach the same observed cost in all 24 contexts; in "
        "three tied contexts (D010, D012, D016) R2 names SP and the tree names TECO10, at the same cost. Both miss D009, "
        "D011 and D014, where TECO10 alone is best. Ladder: backup A4.",
    19: "SOURCE: §4.6, §5.1 (E3), §6.7.",
    20: "[IF ASKED] Per fold (hindsight DTT / tree / training-chosen): 720 held out 0.03422 / 0.02456 / DTT 0.03422; "
        "1,200 held out 0.05633 / 0.05633 / DTT 0.05633; 1,680 held out 0 / 0.14856 / TECO10 0.58020; mean 0.03018 / "
        "0.07649 / 0.22359. Fixed DTT is named on all 24 contexts, including the held-out level: the strongest fixed "
        "reference, not one an operator could pick from the training levels alone.\nSOURCE: §6.7, Fig. 4c; the "
        "training-chosen policy is recomputed per fold from the archived per-level regrets.",
    21: "[IF ASKED] Lowest-cost choices over the 16 new contexts: fixed DTT 8, R2 14, tree and lookup rule 13. Under "
        "arterial priority fixed DTT is best in only 1 of 8. All 144 runs completed without collision or teleport; D014 "
        "was replayed exactly before the campaign.\nSOURCE: §5.3, §6.8, Table 7.",
    22: "[IF ASKED] Arterial central: margin −0.0845 ± 0.0078 at 1,080 and +0.1828 ± 0.0551 at 1,320 veh/h; R2 regret "
        "0.18277. Access to TECO10 changes eight arterial decisions but outcomes in only two; mean regret 0.01298 → "
        "0.00995. Balanced: margins positive at 1,080 in all four cells, resolved in one, so the interval stays 720–1,200."
        "\nSOURCE: Table 4, §6.3, Table 7.",
    23: "[IF ASKED] The fallback is the paper's practical recommendation; it was not itself simulated. Scope: backup A5."
        "\nSOURCE: §6.11, §7.",
    24: "[IF ASKED] Backups A1–A6 are hidden slides: advancing past this slide ends the show, so they never appear "
        "by accident. Click a button at the bottom right (cost, intervals, leakage, rules, scope, eco-routing): it "
        "zooms into that backup. '← Thank you' at the top right of each backup zooms back here. Without the mouse: "
        "type the backup's slide number (25–30) and press Enter.\nQ&A MAP (type the number, then Enter): 2 network and "
        "policies · 3 the flip at 1,200 veh/h · 6 benchmark · 7 cost and regret · 9 preference matrix · 10 switch "
        "intervals · 11 why it flips · 13 one context out · 14 regret by fixed policy · 15 79.9 % · 16 per-vehicle "
        "gains · 17 rule R2 · 19–20 held-out demand level · 21 new runs · 22 new levels · 23 takeaways.",
}

WORDS = lambda t: len(re.sub(r"\[[^\]]*\]", " ", t).split())
fm = lambda x: f"{int(x) // 60}:{int(x) % 60:02d}"


def apply(SL, total_s=840):
    words = {i: WORDS(SCRIPT[i]) for i in SCRIPT}
    tot = sum(words.values())
    assert 1350 <= tot <= 1450, tot
    clicks = {i: SCRIPT[i].count("[CLICK]") for i in SCRIPT}
    pauses = {i: SCRIPT[i].count("[PAUSE]") for i in SCRIPT}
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
    for k in range(6):                                    # backups: how to reach them
        nf = SL[24 + k].notes_slide.notes_text_frame
        t = nf.text
        t = re.sub(r"\|\s*linked from slides? [0-9, ]+", "| hidden slide, opened from the Thank-you slide (A buttons); ‘← Thank you’ returns",
                   t)
        if "Thank-you slide" not in t.split("\n")[0]:
            first, _, rest = t.partition("\n")
            t = first + " | hidden slide, opened from the Thank-you slide (A buttons); ‘← Thank you’ returns\n" + rest
        nf.text = t
    print(f"notes: {tot} spoken words, {rate:.0f} words/min, plan {fm(plan[24][1])} with Thank you")
    return plan
