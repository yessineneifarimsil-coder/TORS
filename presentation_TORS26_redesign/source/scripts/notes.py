"""Speaker scripts for the redesigned deck. FULL = 11-minute route (slides 01-24), SHORT = 7:30 custom show.
[CLICK n] = n-th click on that slide; [PAUSE] = 2-3 s of silence. Spoken numbers are rounded; slides are exact."""

FULL = {
"s01": "Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel; my co-authors are "
       "Ahmed Frikha and Nadir Farhi. This talk is about choosing a routing policy for a network, and where that choice "
       "stops being reliable.",
"s02": "Six stops: the problem, the experimental design, the regimes we observe, the value of choosing, how far it "
       "generalises, and the conclusion. The marker in the top corner shows where we are on this route.",
"s03": "Here is one signalised network at seven hundred and twenty vehicles per hour. [CLICK 1] Now raise demand to "
       "sixteen hundred and eighty, on the same roads and signals. Vehicles queue before they can even enter. [CLICK 2] "
       "Under shortest-path routing, the mean entry delay is four hundred and forty-seven seconds. Under travel-time "
       "routing, six. [PAUSE] [CLICK 3] So when should the operator switch policies, and what is it worth?",
"s04": "Two decisions. Before the episode, the operator knows the scheduled demand, the announced restriction and the "
       "signal plan, and activates one policy. [CLICK 1] Then, at each departure, that policy assigns the route. We "
       "measure, on one controlled network, when the preferred policy changes, what a selector recovers, and where "
       "that value stops.",
"s05": "The network is a synthetic three-by-four mesh: twelve signalised junctions, one primary origin–destination "
       "pair, twenty-nine legal routes and three restriction sites, at most one active. Three corridors have different speeds "
       "and lanes; the central one is the shortest.",
"s06": "Three established objectives. S-P, the violet circle, takes the shortest route. [CLICK 1] D-T-T, the amber "
       "triangle, minimises estimated travel time and can detour. [CLICK 2] TECO-ten, the green diamond, minimises "
       "estimated CO2 among routes within ten percent of the fastest estimated time.",
"s07": "We vary what is known before the episode: three demand levels, [CLICK 1] four restriction settings [CLICK 2] "
       "and two signal plans. Twenty-four contexts. Each cell keeps its identity for the rest of the talk.",
"s08": "Each context runs under six configurations: the three portfolio policies, two other TECO allowances as a "
       "sensitivity check, and pure eco-routing as a diagnostic. All six meet the same three paired seeds, so they face the "
       "same traffic. Averaging the seeds gives twenty-four decision cases, not four hundred and thirty-two.",
"s09": "One score: mean journey time and mean tailpipe CO2 per measured vehicle, each over a fixed reference, "
       "weighted equally. Lower is better, and the fixed references keep every context on one common scale.",
"s10": "Four reference points: fixed D-T-T; R-two, a simple rule; R-four, a regression tree that predicts time and CO2 "
       "for each policy; and R-five, hindsight. Fixed D-T-T and hindsight are the two ends: a selector has to beat the "
       "first and cannot beat the second.",
"s11": "Here is the lowest-cost policy in each context. [CLICK 1] At seven-twenty, S-P in all eight; at sixteen-eighty, "
       "D-T-T in all eight. [CLICK 2] At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, S-P "
       "tied with TECO-ten in three. Dashed outlines mark margins three seeds cannot settle. [CLICK 3] Watch these six "
       "cells: the lower restriction.",
"s12": "The same six cells, now on one demand axis, one strip per signal plan. [CLICK 1] Balanced: the order changes "
       "from S-P to D-T-T between seven-twenty and twelve hundred. [CLICK 2] Arterial priority: later, between twelve "
       "hundred and sixteen-eighty, as in three of the four restriction settings. The central restriction is the "
       "exception. We observe intervals between sampled levels, not switch points.",
"s13": "That suggests a simple rule. Read the signal plan first. Balanced: S-P below nine hundred and sixty vehicles per "
       "hour, D-T-T above. [CLICK 1] Arterial priority: fourteen hundred and forty. These are fitted values, shown apart "
       "from the observed intervals.",
"s14": "To test a selector fairly, [CLICK 1] we take one context out with its three replications, fit on the other "
       "twenty-three, and let it choose. Twenty-four times: a new combination, not a new regime.",
"s15": "Your turn. Twelve hundred vehicles per hour, no restriction, balanced timing. Which policy? [PAUSE] [CLICK 1] "
       "R-two can choose S-P or D-T-T; R-four can also choose TECO-ten. Both chose D-T-T. [CLICK 2] The observed costs: "
       "S-P one point three two, D-T-T zero point eight nine five, TECO-ten zero point eight seven one. [CLICK 3] "
       "TECO-ten was best. That small gap, zero point zero two four, is the regret.",
"s16": "Over the twenty-four held-out contexts, fixed D-T-T has a mean regret of zero point zero three. [CLICK 1] The "
       "selector: zero point zero zero six. [CLICK 2] Seventy-nine point nine percent of the decision headroom, with the "
       "lowest-cost choice in twenty-one of twenty-four. That is a share of decision headroom, not an eighty percent cut in "
       "time or CO2. Physically: thirteen seconds and thirty-one grams less per vehicle.",
"s17": "Per measured vehicle, journey time falls from four hundred and twenty-five to four hundred and twelve seconds, "
       "and CO2 from eleven hundred and forty-five to eleven hundred and fifteen grams: about three percent in each unit. "
       "Real, and modest, because fixed D-T-T is already strong.",
"s18": "Does the tree beat two splits? [CLICK 1] Same observed cost in all twenty-four contexts, and twenty-one "
       "lowest-cost choices each. [CLICK 2] In three ties they name different policies at the same cost, and both miss the "
       "same three contexts, where TECO-ten alone is best. Inside the grid, the tree buys nothing.",
"s19": "Now a harder test. [CLICK 1] We hold out a whole demand level, all eight contexts at sixteen-eighty, and fit on "
       "the two lower levels: a new regime.",
"s20": "There, D-T-T is lowest everywhere, so fixed D-T-T has zero regret. [CLICK 1] The tree: zero point one five. It "
       "loses, picking TECO-ten in four of eight. [PAUSE] [CLICK 2] And the fixed policy the training levels point to, "
       "TECO-ten, scores zero point five eight.",
"s21": "Pooled over the three holdouts: fixed D-T-T zero point zero three, the tree zero point zero seven six, and the "
       "fixed policy fitted inside each fold zero point two two. The tree beats what the training levels would fix, and "
       "trails the policy named with hindsight.",
"s22": "Frozen, the selectors were checked at two new levels, ten-eighty and thirteen-twenty, with a hundred and "
       "forty-four new runs: they still beat fixed D-T-T. Beyond this range, a fixed fallback is the next test; on "
       "another network, the numbers must be estimated again.",
"s23": "So the preferred policy depends on the regime. Inside the grid, two fitted splits recover most of the value of "
       "switching, and they still do at the two validation levels. At an unseen high demand, the tree lost to fixed D-T-T. Test the next regime before trusting a "
       "selector there.",
"s24": "Thank you for your attention. I'm happy to take questions.",
}

SHORT = {
"s01": "Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel, with Ahmed Frikha "
       "and Nadir Farhi. This talk is about choosing a routing policy, and where that choice stops being reliable.",
"s02": "Six stops: the problem, the experimental design, the regimes we observe, the value of choosing, how far it "
       "generalises, and the conclusion.",
"s03": "Here is one signalised network at seven hundred and twenty vehicles per hour. [CLICK 1] At sixteen-eighty, on the same "
       "roads, vehicles queue to enter. [CLICK 2] Four hundred and forty-seven seconds under shortest path, six under "
       "travel-time routing. [PAUSE] [CLICK 3] So when should we switch, and what is it worth?",
"s04": "Before the episode, the operator knows the demand, the restriction and the signal plan, and picks one policy "
       "for the whole episode. "
       "[CLICK 1] At each departure, that policy assigns the route. We measure when the preferred policy changes, what a "
       "selector recovers, and where that value stops.",
"s06": "Three established objectives. S-P: the shortest route. [CLICK 1] D-T-T: the lowest estimated travel time. "
       "[CLICK 2] TECO-ten: the lowest estimated CO2 within ten percent of the fastest estimated time. None is new; the "
       "question is which one to switch on.",
"s07": "On a synthetic three-by-four mesh we vary three demand levels, [CLICK 1] four restriction settings [CLICK 2] and "
       "two signal plans: twenty-four contexts. Six configurations meet the same three paired seeds, so they face the "
       "same traffic: four hundred and thirty-two runs, but twenty-four decision cases, because seeds are averaged within a "
       "context.",
"s09": "One score: journey time and CO2 per vehicle, each over a fixed reference, weighted equally. Lower is better, "
       "and every context sits on one common scale.",
"s11": "The lowest-cost policy per context. [CLICK 1] S-P everywhere at seven-twenty, D-T-T everywhere at sixteen-eighty. "
       "[CLICK 2] At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, S-P tied with TECO-ten in "
       "three. Dashed outlines mark margins three seeds cannot settle. [CLICK 3] Watch the six lower-restriction cells.",
"s12": "On one demand axis: [CLICK 1] balanced, the order changes between seven-twenty and twelve hundred; [CLICK 2] "
       "arterial priority, later, as in three of four restriction settings. The central restriction is the exception, "
       "and we observe intervals, not switch points.",
"s14": "We compare a fixed policy, a simple rule and a regression tree. [CLICK 1] Each context is held out with its three "
       "replications; the selector is fitted on the other twenty-three and chooses for the last one. Twenty-four times: a "
       "new combination, not a new regime.",
"s15": "Twelve hundred, no restriction, balanced. Your choice? [PAUSE] [CLICK 1] The rule can choose S-P or D-T-T, the "
       "tree also TECO-ten. Both chose D-T-T. [CLICK 2] The observed costs: S-P one point three two, D-T-T zero point eight "
       "nine five, TECO-ten zero point eight seven one. [CLICK 3] TECO-ten was best: that gap, zero "
       "point zero two four, is the regret.",
"s16": "Averaged over all held-out contexts, fixed D-T-T scores zero point zero three. [CLICK 1] The selector, zero point "
       "zero zero six. [CLICK 2] Seventy-nine point nine percent of the headroom, twenty-one of twenty-four best choices: "
       "a share of headroom, not of emissions. Physically: thirteen seconds and thirty-one grams per vehicle, about three "
       "percent each.",
"s18": "The simple rule is two fitted splits: nine-sixty for the balanced plan and fourteen-forty under arterial priority. [CLICK 1] It matches the tree: same observed "
       "cost in all twenty-four contexts, and twenty-one lowest-cost choices each. [CLICK 2] Three ties carry different "
       "names at the same cost. Inside the grid, the tree buys nothing.",
"s20": "Now a harder test: we hold out all eight contexts at sixteen-eighty and train on the two lower levels, a new "
       "regime. There, D-T-T is lowest everywhere, so fixed D-T-T scores zero. "
       "[CLICK 1] The tree: zero point one five. It loses, picking TECO-ten in four of eight. [PAUSE] [CLICK 2] The fixed policy the training levels suggest: zero "
       "point five eight.",
"s23": "The preferred policy depends on the regime; inside the grid, two splits recover most of the value; at an unseen "
       "demand, the tree lost to fixed D-T-T. Our scope: one synthetic network and three demand levels. Test the next "
       "regime before trusting a selector there.",
"s24": "Thank you for your attention. I'm happy to take questions.",
}

BACKUP = {
"A1": ("Is the comparison between the policies fair?",
       "Every configuration runs on the same network, demand manifest, signal plan, fleet and catalogue of twenty-nine "
       "legal routes, and meets the same three seeds in each context. All 432 runs completed and were kept. Routes are "
       "assigned once, at departure; D-T-T and TECO use the last complete sixty-second interval. Open: en-route "
       "rerouting and partial compliance, which we did not simulate."),
"A2": ("How sure are you about where the preference switches?",
       "Eight intervals, one per restriction and signal plan, each four hundred and eighty vehicles per hour wide because "
       "we sampled three levels. With a descriptive rule, an S-P versus D-T-T margin larger than two standard errors, six "
       "of the eight are resolved at both ends. Six contexts are exact S-P and TECO-ten ties, all under arterial "
       "priority. The exact switch point needs finer demand levels."),
"A3": ("If two splits are enough, why fit a tree at all?",
       "The tree is a check, not the proposal. Under the same protocol one shared split recovers thirty-eight percent, a "
       "depth-one tree fifty-three, one split per signal plan and the depth-three tree both seventy-nine point nine. The "
       "tree's prediction error is forty-five seconds and eighty-two grams, yet its decisions match the two splits."),
"A4": ("What exactly goes wrong when a demand level is missing?",
       "With seven-twenty held out the tree beats fixed D-T-T; with twelve hundred held out they tie; with sixteen-eighty "
       "held out the tree picks TECO-ten in half of the contexts. One sensitivity: in raw vehicles per hour the twelve-"
       "hundred fold sits exactly on a midpoint split and pooled regret becomes zero point one five one. Records do not "
       "say when the unit was chosen, so we report it as a sensitivity."),
"A5": ("Do journey time and CO2 really pull in different directions here?",
       "Mostly not: within a context they correlate at about zero point nine six. Moving the time weight from zero to one "
       "keeps seventy-eight to eighty-two percent of the headroom and changes no selector decision. The emission "
       "estimator has a small average error but ordered routes correctly in only three of eight probe panels."),
"A6": ("Does the selector hold between the tested demand levels?",
       "We froze the selectors on the original twenty-four contexts and simulated sixteen new ones at ten-eighty and "
       "thirteen-twenty vehicles per hour, a hundred and forty-four runs with new seeds. Every adaptive selector stays well "
       "below fixed D-T-T, about zero point zero one against zero point zero five. Access to TECO-ten changes eight "
       "decisions but only two outcomes: under the central restriction it is worse at ten-eighty and better at "
       "thirteen-twenty, where D-T-T is still best. The simple lookup rule makes exactly the tree's choices."),
}

FR = [
("Politiques de routage", "SP choisit l’itinéraire le plus court (ici le corridor central). DTT choisit l’itinéraire au "
 "temps de parcours estimé le plus faible (temps mesurés sur le dernier intervalle complet de 60 s). TECO10 choisit, "
 "parmi les itinéraires dont le temps estimé est au plus 10 % au-dessus du plus rapide, celui au CO₂ estimé le plus "
 "faible. Une seule politique est active pendant tout l’épisode ; elle attribue un itinéraire à chaque départ."),
("Contextes et simulations", "24 contextes = 3 niveaux de demande (720, 1 200, 1 680 véh/h) × 4 restrictions (aucune, "
 "haute, centrale, basse) × 2 plans de feux (équilibré, priorité à l’artère), tous connus avant l’épisode. Six "
 "configurations (SP, DTT, TECO05, TECO10, TECO15, ECO) × 3 graines appariées = 432 simulations ; la moyenne des graines "
 "donne 24 cas de décision."),
("Sélecteurs", "R0 : politique fixe (DTT). R1 : un seuil de demande commun. R2 : un seuil par plan de feux, 960 véh/h "
 "(équilibré) et 1 440 véh/h (priorité artère), entre SP et DTT. R3 : arbre de profondeur 1. R4 : arbre de profondeur 3 "
 "qui prédit temps et CO₂ de chaque politique et choisit le coût prédit le plus faible. R5 : référence a posteriori."),
("Coût et regret", "Coût = 0,5 × temps moyen / 542,844 s + 0,5 × CO₂ moyen / 1 263,515 g. Regret = coût de la politique "
 "choisie − coût observé le plus faible dans ce contexte. D009 : DTT choisi (0,89485), TECO10 meilleur (0,87096), "
 "regret 0,02389."),
("Marge récupérée", "La politique fixe DTT laisse un regret moyen de 0,03018 ; le sélecteur 0,00606 ; la référence a "
 "posteriori 0. (0,03018 − 0,00606) / 0,03018 = 79,9 % de la marge de décision récupérée : ce n’est pas une baisse de "
 "79,9 % du temps ou du CO₂. En unités physiques : −13,00 s (−3,06 %) et −30,71 g (−2,68 %) par véhicule mesuré."),
("Limite de transfert", "Si l’on retire tout le niveau 1 680 véh/h de l’apprentissage, l’arbre obtient 0,14856 contre 0 "
 "pour DTT fixe, et la politique fixe choisie sur les deux niveaux d’apprentissage (TECO10) obtient 0,58020."),
]
