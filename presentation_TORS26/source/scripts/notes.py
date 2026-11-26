"""Speaker scripts. FULL = 11-minute route over slides 01-24; SHORT = 7:30 custom show.
[CLICK n] marks the n-th click on that slide; [PAUSE] is a deliberate 2-3 s silence.
Spoken numbers are rounded; the slides carry the exact values."""

FULL = {
"s01": "Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel, with Ahmed Frikha "
       "and Nadir Farhi. Imagine you operate this signalised network. Before each traffic episode, you choose one "
       "routing policy for everyone travelling from O to D.",
"s02": "At seven hundred and twenty vehicles per hour, shortest-path routing does well: journeys are about eighteen "
       "seconds shorter than with travel-time routing. [CLICK 1] Now raise demand to sixteen hundred and eighty, on "
       "the same roads and signals. Vehicles queue before they can even enter. [CLICK 2] Under shortest path, the mean "
       "entry delay is four hundred and forty-seven seconds. Under travel-time routing, six. [PAUSE] [CLICK 3] So when "
       "should the operator switch, and what is switching worth?",
"s03": "Two decisions, which I keep apart. Before the episode, the operator knows the scheduled demand, the announced "
       "restriction and the signal plan, and activates one policy. [CLICK 1] Then, at each departure, that policy "
       "assigns the route. We evaluate the first decision only; the policies themselves are unchanged.",
"s04": "Three established policies, each with a colour and a symbol. S-P, the purple circle: the shortest route. "
       "[CLICK 1] D-T-T, the amber triangle: the lowest estimated travel time. [CLICK 2] TECO-ten, the green diamond: "
       "the lowest estimated CO2 among routes within ten percent of the fastest. None is new. The question is which "
       "one to switch on.",
"s05": "The test bed is a synthetic mesh: twelve signalised junctions, three corridors with different speeds, "
       "twenty-nine legal routes from O to D, and three restriction sites, at most one active.",
"s06": "We vary three things known in advance. Three demand levels. [CLICK 1] Four restriction settings. [CLICK 2] And "
       "two signal plans: balanced, or arterial priority. Twenty-four contexts. Keep this grid in mind: each cell is "
       "one context.",
"s07": "Each context runs under six routing configurations, with the same three paired seeds. [CLICK 1] Four hundred "
       "and thirty-two runs. But seeds are averaged within a context, so the selector is judged on twenty-four "
       "decision instances.",
"s08": "One score compares the policies: mean journey time and mean tailpipe CO2 of the measured vehicles, each "
       "divided by a fixed reference and weighted equally. Lower is better.",
"s09": "We compare six ways to choose: a fixed policy, demand splits, and regression trees that predict time and CO2 "
       "for each policy. R-five is hindsight: it knows the outcomes. [CLICK 1] Two will matter: R-two, the simple "
       "comparison, and R-four, the learned selector.",
"s10": "Here is the lowest-cost policy in each context. [CLICK 1] At seven-twenty: S-P in all eight; in three it ties "
       "with TECO-ten, the small diamond. [CLICK 2] At sixteen-eighty: D-T-T in all eight. [PAUSE] One policy does "
       "not fit every regime.",
"s11": "[CLICK 1] At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, and S-P tied with "
       "TECO-ten in three. Dashed outlines mark S-P versus D-T-T margins that three seeds cannot settle.",
"s12": "Take the lower restriction and put its cells on a demand axis. [CLICK 1] Under the balanced plan, the switch "
       "from S-P to D-T-T falls between seven-twenty and twelve hundred. [CLICK 2] Under arterial priority, it moves "
       "up, between twelve hundred and sixteen-eighty, as in three of the four restriction settings. The central "
       "restriction is the exception. We observe intervals, not the switch point.",
"s13": "A changing winner is not yet a reason to switch. We need a fair test. [CLICK 1] We take one context out, with "
       "its three replications, fit on the other twenty-three, and let the selector choose. [CLICK 2] Twenty-four "
       "times. Its demand, restriction and signal plan each still appear in training: a new combination, not a new "
       "regime.",
"s14": "Your turn. Twelve hundred vehicles per hour, no restriction, balanced timing. Which policy would you activate? "
       "[PAUSE] [CLICK 1] Both R-two and R-four choose D-T-T. [CLICK 2] The observed costs: S-P one point three two, "
       "D-T-T zero point eight nine five, TECO-ten zero point eight seven one. [CLICK 3] TECO-ten was best. The gap, "
       "zero point zero two four, is the regret of this choice.",
"s15": "Now average the regret over all twenty-four held-out contexts. [CLICK 1] Fixed D-T-T, the best single policy: "
       "zero point zero three. Hindsight scores zero, so that is all the headroom there is. [CLICK 2] The selector: "
       "zero point zero zero six. [CLICK 3] It recovers seventy-nine point nine percent of the decision headroom, with "
       "the lowest-cost choice in twenty-one of twenty-four. A share of headroom, not an eighty percent cut in time "
       "or CO2.",
"s16": "In physical units, per measured vehicle, against fixed D-T-T: thirteen seconds less journey time, three "
       "percent. [CLICK 1] And thirty-one grams less CO2, under three percent. [PAUSE] Real, and modest: fixed D-T-T "
       "is already strong.",
"s17": "The simple rule is two numbers. [CLICK 1] Balanced plan: S-P below nine hundred and sixty vehicles per hour, "
       "D-T-T above. [CLICK 2] Arterial priority: fourteen hundred and forty. The central restriction does not fit. "
       "These are fitted splits, halfway between sampled levels, not observed thresholds.",
"s18": "Does the tree beat two splits? [CLICK 1] Same mean regret, and the same observed cost in all twenty-four "
       "contexts. [CLICK 2] Both choose the lowest cost in twenty-one, and miss the same three, where TECO-ten alone "
       "wins. [CLICK 3] In three tied contexts they name different policies at the same cost. Inside the grid, the "
       "tree buys nothing.",
"s19": "Now a harder test. [CLICK 1] We hold out a whole demand level, all eight contexts at sixteen-eighty, and fit on "
       "the two lower levels. A new regime, not a new combination.",
"s20": "At sixteen-eighty, D-T-T is lowest everywhere, so fixed D-T-T has zero regret. [CLICK 1] The tree: zero point "
       "one five. It loses: beyond the highest demand it has seen, it chooses TECO-ten in four of eight. [PAUSE] "
       "[CLICK 2] And the fixed policy the training levels point to is TECO-ten: zero point five eight.",
"s21": "Pooled over the three demand holdouts, fixed D-T-T, named with hindsight, scores zero point zero three. "
       "[CLICK 1] The tree, zero point zero seven six; a fixed policy fitted in each fold, zero point two two. The "
       "tree beats one comparator and trails the other.",
"s22": "What transfers? The procedure: contexts known in advance, one score, regret against a strong fixed policy and "
       "hindsight, and tests on new combinations and new regimes. The intervals, the splits and the gains must be "
       "re-estimated. Our scope: one synthetic network, one O-D, three demand levels, three seeds.",
"s23": "So a selector comes with a tested range: here, three demand levels. [CLICK 1] Outside it, falling back to a "
       "fixed reference policy is the cautious option. That is an implication to validate, not something we tested.",
"s24": "From seven-twenty to sixteen-eighty vehicles per hour, the preferred policy changes. Inside the grid, two "
       "fitted splits recover most of the value of switching. At an unseen high demand, the tree lost to fixed D-T-T. "
       "Test the next regime before trusting a selector there. Thank you.",
}

SHORT = {
"s01": "Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel. Imagine you operate "
       "this signalised network and, before each traffic episode, choose one routing policy for everyone going from O to D.",
"s02": "At seven hundred and twenty vehicles per hour, shortest-path routing does well. [CLICK 1] At sixteen hundred and "
       "eighty, on the same roads, vehicles queue before they can enter. [CLICK 2] Mean entry delay: four hundred and "
       "forty-seven seconds under shortest path, six under travel-time routing. [PAUSE] [CLICK 3] So when should the "
       "operator switch, and what is it worth?",
"s03": "Two decisions. Before the episode, the operator picks one policy from the scheduled demand, the restriction and "
       "the signal plan. [CLICK 1] At each departure, that policy assigns the route. We evaluate the first decision only; "
       "the policies themselves are unchanged.",
"s04": "Three established policies. S-P, the purple circle: the shortest route. [CLICK 1] D-T-T, the amber triangle: the "
       "lowest estimated travel time. [CLICK 2] TECO-ten, the green diamond: the lowest estimated CO2 within ten percent "
       "of the fastest. None is new; the question is which one to switch on.",
"s06": "On a synthetic mesh with twelve signalised junctions, we vary three demand levels, [CLICK 1] four restriction "
       "settings [CLICK 2] and two signal plans: twenty-four contexts, known before the episode. Three paired seeds and "
       "six configurations give four hundred and thirty-two runs, but twenty-four decision instances. One score: time "
       "and CO2, each over a fixed reference, weighted equally. Lower is better.",
"s10": "The lowest-cost policy in each context. [CLICK 1] At seven-twenty, S-P in all eight; in three it ties with "
       "TECO-ten. [CLICK 2] At sixteen-eighty, D-T-T in all eight.",
"s11": "[CLICK 1] At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, S-P tied with TECO-ten in "
       "three. [PAUSE] The preferred policy depends on the regime, and within a restriction it often changes with the "
       "signal plan.",
"s12": "Take the lower restriction. [CLICK 1] Under the balanced plan, the switch from S-P to D-T-T falls between "
       "seven-twenty and twelve hundred. [CLICK 2] Under arterial priority it moves up, as in three of the four "
       "restriction settings. We observe intervals, not thresholds.",
"s13": "Is switching worth it? [CLICK 1] We hold out one context with its three replications, fit a rule on the other "
       "twenty-three, and let it choose. [CLICK 2] Twenty-four times. Its demand, restriction and signal plan each still "
       "appear in training: a new combination, not a new regime.",
"s14": "Your turn: twelve hundred vehicles per hour, no restriction, balanced timing. Which policy? [PAUSE] [CLICK 1] "
       "Both rules choose D-T-T. [CLICK 2] The observed costs: S-P one point three two, D-T-T zero point eight nine five, "
       "TECO-ten zero point eight seven one. [CLICK 3] TECO-ten was best. The gap, zero point zero two four, is the regret: "
       "selected cost minus the lowest observed cost.",
"s15": "Averaged over the held-out contexts: [CLICK 1] fixed D-T-T, the best single policy, zero point zero three; "
       "hindsight scores zero. [CLICK 2] The selector: zero point zero zero six. [CLICK 3] Seventy-nine point nine "
       "percent of the decision headroom, not of the emissions. In physical units: thirteen seconds and thirty-one grams "
       "less per vehicle, about three percent each. Real, and modest, because fixed D-T-T is already strong.",
"s18": "The rule can be very simple: one demand split per signal plan, nine hundred and sixty or fourteen hundred and "
       "forty. [CLICK 1] It matches the depth-three tree: same regret, same observed cost in all twenty-four contexts. "
       "[CLICK 2] Both miss the same three. [CLICK 3] In three ties they name different policies at the same cost.",
"s20": "Now we hold out all eight contexts at sixteen-eighty and fit on the lower levels: a new regime. Fixed D-T-T has "
       "zero regret there. [CLICK 1] The tree: zero point one five. It loses: beyond the highest demand it has "
       "seen, it chooses TECO-ten in four of eight contexts. [PAUSE] [CLICK 2] The fixed policy the training "
       "levels point to, TECO-ten: zero point five eight.",
"s23": "So a selector comes with a tested range: here, three demand levels. [CLICK 1] Outside it, a fixed fallback is the "
       "cautious option, still to be validated. The procedure transfers; the intervals, splits and gains must be "
       "re-estimated. Our scope: one synthetic network, one O-D, three demand levels.",
"s24": "Inside the grid, two fitted splits recover most of the value of switching. At an unseen high demand, the tree lost "
       "to fixed D-T-T. From seven-twenty to sixteen-eighty vehicles per hour, I would not keep the same policy, but I "
       "would test the next regime before trusting a selector there. Thank you.",
}

BACKUP = {
"A1": ("Is the comparison between the policies fair?",
       "What we measured: every configuration runs on the same network, demand manifest, signal plan, fleet and "
       "catalogue of twenty-nine legal routes, and meets the same three seeds in each context. All 432 runs completed "
       "and were kept. Routes are assigned once, at departure; D-T-T and TECO use the last complete sixty-second "
       "interval. What it supports: differences come from the routing objective. What remains open: en-route "
       "rerouting and partial compliance, which we did not simulate."),
"A2": ("How sure are you about where the preference switches?",
       "Eight switching intervals, one per restriction and signal plan, each four hundred and eighty vehicles per hour "
       "wide because we sampled three levels. With a descriptive rule, an S-P versus D-T-T margin larger than two "
       "standard errors over three seeds, six of the eight are resolved at both ends. Six contexts are exact S-P and "
       "TECO-ten ties, all under arterial priority. Open: the two central-restriction intervals and the exact switch "
       "point, which needs finer demand levels."),
"A3": ("If two splits are enough, why fit a tree at all?",
       "The tree is a check, not the proposal. Under the same held-out protocol, one shared split recovers "
       "thirty-eight percent of the headroom, a depth-one tree fifty-three, one split per signal plan and the "
       "depth-three tree both seventy-nine point nine. Extra capacity adds nothing on this grid. The tree's prediction "
       "error is forty-five seconds and eighty-two grams, yet its decisions are as good as the two splits. Both miss "
       "D009, D011 and D014, where TECO-ten alone is lowest."),
"A4": ("What exactly goes wrong when a demand level is missing?",
       "Fold by fold: with seven-twenty held out, the tree is better than fixed D-T-T; with twelve hundred held out, "
       "they are equal; with sixteen-eighty held out, the tree picks TECO-ten in half of the contexts and reaches "
       "zero point one four nine. One sensitivity: the archived analysis enters demand in thousands of vehicles per "
       "hour; in raw vehicles per hour the twelve-hundred fold sits exactly on a midpoint split and pooled regret "
       "becomes zero point one five one. We report it as a sensitivity; the records do not say when the unit was "
       "chosen."),
"A5": ("Do journey time and CO2 really pull in different directions here?",
       "Mostly they do not. Within a context the two criteria correlate at about zero point nine six across the three "
       "policies. Moving the time weight from zero to one keeps seventy-eight to eighty-two percent of the headroom "
       "and changes no selector decision. A caution on emissions: the estimator has a small average error but, in a "
       "separate route probe, ordered routes correctly in only three of eight panels. That is why pure eco-routing "
       "stays outside the portfolio."),
"A6": ("Would these results hold on a real network?",
       "The numbers do not generalise; the procedure does. This is one synthetic mesh with one primary O-D, three "
       "demand levels, three seeds, a homogeneous fleet, routing at departure and full compliance. The next "
       "experiments: a finer demand grid, two intermediate levels at one hundred and forty-four extra runs here; a "
       "calibrated multi-O-D network; partial compliance; and a simulated fallback outside the declared range. We "
       "make no claim about a real city."),
}

# French explanations for the rehearsal file (concise)
FR = [
("Contextes", "Un contexte = une combinaison connue avant l’épisode : niveau de demande (720, 1 200 ou 1 680 véh/h), "
 "restriction annoncée (aucune, haute, centrale, basse) et plan de feux (équilibré ou priorité à l’artère). 3 × 4 × 2 = "
 "24 contextes (D001 à D024). Chaque contexte est simulé avec 3 graines appariées ; on moyenne les graines, d’où 24 "
 "instances de décision."),
("Configurations de routage", "Six configurations : SP (plus court chemin), DTT (temps de parcours estimé le plus faible, "
 "intervalle de 60 s précédent), TECO10 (CO₂ estimé le plus faible parmi les routes à moins de 10 % du temps le plus "
 "rapide) forment le portefeuille ; TECO05 et TECO15 testent la tolérance ; ECO (éco-routage pur) est un diagnostic. "
 "24 × 6 × 3 = 432 simulations."),
("R0 à R5", "R0 : meilleure politique fixe sur les contextes d’apprentissage (DTT). R1 : un seuil de demande commun. "
 "R2 : un seuil de demande par plan de feux. R3 : arbre de régression multi-sorties de profondeur 1. R4 : arbre de "
 "profondeur 3, feuilles d’au moins 2 contextes. R5 : référence a posteriori (meilleure politique observée), pas une "
 "méthode."),
("R2 et R4", "R2 apprend deux seuils : 960 véh/h (plan équilibré) et 1 440 véh/h (priorité artère) ; il ne choisit "
 "qu’entre SP et DTT. R4 prédit temps et CO₂ de chaque politique et choisit le coût prédit le plus faible. Les deux ont "
 "le même regret moyen (0,00606) et le même coût observé dans les 24 contextes ; 21/24 choix de coût minimal ; dans "
 "3 contextes à égalité (D010, D012, D016) ils nomment des politiques différentes (SP contre TECO10) au même coût."),
("Regret", "Regret d’un choix = coût normalisé de la politique choisie − coût le plus faible observé dans ce contexte. "
 "Zéro = meilleur choix. Exemple D009 : DTT choisi (0,89485), TECO10 meilleur (0,87096), regret 0,02389."),
("Marge de décision (headroom)", "Regret moyen de la meilleure politique fixe (DTT, 0,03018) : c’est tout ce qu’un "
 "sélecteur peut gagner, puisque la référence a posteriori vaut 0. R4 ramène le regret à 0,00606 : (0,03018 − 0,00606) "
 "/ 0,03018 = 79,9 % de la marge récupérée. Ce n’est pas une baisse de 79,9 % du temps ou du CO₂ : en unités physiques, "
 "−13,00 s (−3,06 %) et −30,71 g (−2,68 %) par véhicule mesuré."),
]
