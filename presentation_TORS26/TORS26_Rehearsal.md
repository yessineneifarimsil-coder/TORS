# TORS’26 rehearsal script

IC_TORS’26, submission 769337. *Regime-Dependent Selection of Urban Routing Policies: Decision Value and Generalisation Limits in a Signalised Network.*

Two routes use the same 30-slide master file, `TORS26_Conference_Animated.pptx`:

- **Full route, 11:00**: slides 01–24, custom show *Full talk 11:00*.
- **Short route, 7:30**: custom show *Short route 7:30* (slides 01, 02, 03, 04, 06, 10, 11, 12, 13, 14, 15, 18, 20, 23, 24).
  Every build on these slides still plays, so the short script has a cue for each click.

Notation: **[CLICK n]** = the n-th click on that slide; **[PAUSE]** = two to three seconds of silence. Say *S-P*, *D-T-T* and *TECO-ten* letter by letter. Spoken numbers are rounded; the slides carry the exact values.

**Timing basis.** The times below are estimates, not a measured rehearsal: 110 spoken words per minute, plus 1 s per click, 2.5 s per pause and 1.5 s per slide change. Rehearse aloud with a stopwatch twice. If the full route overruns, shorten slides 05, 07 and 08 first (their content is repeated on 06, A1 and A5); keep the transfer result (slide 20) and the scope statement (slides 22–23) in both routes.

Estimated totals: full route **10:58** (1064 words, 34 clicks); short route **7:18** (700 words, 27 clicks).

## 1. Full route, 11:00

| Slide | Title | Clicks | Words | Time | Ends at |
|---|---|---:|---:|---:|---:|
| 01 | When should an urban network switch routing policies? | 0 | 42 | 0:24 | 0:24 |
| 02 | Same roads, same signals, two demand levels | 3 | 71 | 0:45 | 1:10 |
| 03 | The policy is chosen before the trips begin | 1 | 46 | 0:27 | 1:37 |
| 04 | Three established routing policies | 2 | 53 | 0:32 | 2:09 |
| 05 | One controlled benchmark network | 0 | 30 | 0:18 | 2:27 |
| 06 | Twenty-four contexts, all known in advance | 2 | 33 | 0:21 | 2:48 |
| 07 | Six routing configurations, three paired seeds | 1 | 34 | 0:21 | 3:09 |
| 08 | One score per context and policy: time and CO2 | 0 | 28 | 0:17 | 3:26 |
| 09 | Six selection methods, one evaluation | 1 | 41 | 0:25 | 3:50 |
| 10 | SP leads at low demand, DTT at high demand | 2 | 36 | 0:26 | 4:16 |
| 11 | The middle demand level has several winners | 1 | 32 | 0:20 | 4:36 |
| 12 | Signal timing shifts the observed switch interval | 2 | 60 | 0:36 | 5:12 |
| 13 | Within-grid test: hold out one context at a time | 2 | 54 | 0:33 | 5:44 |
| 14 | Your turn: which policy would you activate? | 3 | 58 | 0:38 | 6:23 |
| 15 | Switching recovers most of the decision headroom | 3 | 68 | 0:41 | 7:04 |
| 16 | The physical gain is real and modest | 1 | 32 | 0:22 | 7:26 |
| 17 | The simple rule: one fitted demand split per signal plan | 2 | 42 | 0:26 | 7:52 |
| 18 | Two numbers match the tree's decision cost | 3 | 53 | 0:33 | 8:26 |
| 19 | A harder test: hold out an entire demand level | 1 | 30 | 0:19 | 8:44 |
| 20 | At an unseen high demand, the tree loses to fixed DTT | 2 | 49 | 0:32 | 9:17 |
| 21 | Pooled over the three demand holdouts | 1 | 43 | 0:26 | 9:42 |
| 22 | What transfers to another network | 0 | 48 | 0:27 | 10:10 |
| 23 | A selector comes with a tested operating range | 1 | 35 | 0:21 | 10:31 |
| 24 | The preferred policy depends on the regime | 0 | 46 | 0:26 | 10:58 |

### 01 · When should an urban network switch routing policies?  (0:24, ends 0:24)

Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel, with Ahmed Frikha and Nadir Farhi. Imagine you operate this signalised network. Before each traffic episode, you choose one routing policy for everyone travelling from O to D.

### 02 · Same roads, same signals, two demand levels  (0:45, ends 1:10)

At seven hundred and twenty vehicles per hour, shortest-path routing does well: journeys are about eighteen seconds shorter than with travel-time routing. [CLICK 1] Now raise demand to sixteen hundred and eighty, on the same roads and signals. Vehicles queue before they can even enter. [CLICK 2] Under shortest path, the mean entry delay is four hundred and forty-seven seconds. Under travel-time routing, six. [PAUSE] [CLICK 3] So when should the operator switch, and what is switching worth?

### 03 · The policy is chosen before the trips begin  (0:27, ends 1:37)

Two decisions, which I keep apart. Before the episode, the operator knows the scheduled demand, the announced restriction and the signal plan, and activates one policy. [CLICK 1] Then, at each departure, that policy assigns the route. We evaluate the first decision only; the policies themselves are unchanged.

### 04 · Three established routing policies  (0:32, ends 2:09)

Three established policies, each with a colour and a symbol. S-P, the purple circle: the shortest route. [CLICK 1] D-T-T, the amber triangle: the lowest estimated travel time. [CLICK 2] TECO-ten, the green diamond: the lowest estimated CO2 among routes within ten percent of the fastest. None is new. The question is which one to switch on.

### 05 · One controlled benchmark network  (0:18, ends 2:27)

The test bed is a synthetic mesh: twelve signalised junctions, three corridors with different speeds, twenty-nine legal routes from O to D, and three restriction sites, at most one active.

### 06 · Twenty-four contexts, all known in advance  (0:21, ends 2:48)

We vary three things known in advance. Three demand levels. [CLICK 1] Four restriction settings. [CLICK 2] And two signal plans: balanced, or arterial priority. Twenty-four contexts. Keep this grid in mind: each cell is one context.

### 07 · Six routing configurations, three paired seeds  (0:21, ends 3:09)

Each context runs under six routing configurations, with the same three paired seeds. [CLICK 1] Four hundred and thirty-two runs. But seeds are averaged within a context, so the selector is judged on twenty-four decision instances.

### 08 · One score per context and policy: time and CO2  (0:17, ends 3:26)

One score compares the policies: mean journey time and mean tailpipe CO2 of the measured vehicles, each divided by a fixed reference and weighted equally. Lower is better.

### 09 · Six selection methods, one evaluation  (0:25, ends 3:50)

We compare six ways to choose: a fixed policy, demand splits, and regression trees that predict time and CO2 for each policy. R-five is hindsight: it knows the outcomes. [CLICK 1] Two will matter: R-two, the simple comparison, and R-four, the learned selector.

### 10 · SP leads at low demand, DTT at high demand  (0:26, ends 4:16)

Here is the lowest-cost policy in each context. [CLICK 1] At seven-twenty: S-P in all eight; in three it ties with TECO-ten, the small diamond. [CLICK 2] At sixteen-eighty: D-T-T in all eight. [PAUSE] One policy does not fit every regime.

### 11 · The middle demand level has several winners  (0:20, ends 4:36)

[CLICK 1] At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, and S-P tied with TECO-ten in three. Dashed outlines mark S-P versus D-T-T margins that three seeds cannot settle.

### 12 · Signal timing shifts the observed switch interval  (0:36, ends 5:12)

Take the lower restriction and put its cells on a demand axis. [CLICK 1] Under the balanced plan, the switch from S-P to D-T-T falls between seven-twenty and twelve hundred. [CLICK 2] Under arterial priority, it moves up, between twelve hundred and sixteen-eighty, as in three of the four restriction settings. The central restriction is the exception. We observe intervals, not the switch point.

### 13 · Within-grid test: hold out one context at a time  (0:33, ends 5:44)

A changing winner is not yet a reason to switch. We need a fair test. [CLICK 1] We take one context out, with its three replications, fit on the other twenty-three, and let the selector choose. [CLICK 2] Twenty-four times. Its demand, restriction and signal plan each still appear in training: a new combination, not a new regime.

### 14 · Your turn: which policy would you activate?  (0:38, ends 6:23)

Your turn. Twelve hundred vehicles per hour, no restriction, balanced timing. Which policy would you activate? [PAUSE] [CLICK 1] Both R-two and R-four choose D-T-T. [CLICK 2] The observed costs: S-P one point three two, D-T-T zero point eight nine five, TECO-ten zero point eight seven one. [CLICK 3] TECO-ten was best. The gap, zero point zero two four, is the regret of this choice.

### 15 · Switching recovers most of the decision headroom  (0:41, ends 7:04)

Now average the regret over all twenty-four held-out contexts. [CLICK 1] Fixed D-T-T, the best single policy: zero point zero three. Hindsight scores zero, so that is all the headroom there is. [CLICK 2] The selector: zero point zero zero six. [CLICK 3] It recovers seventy-nine point nine percent of the decision headroom, with the lowest-cost choice in twenty-one of twenty-four. A share of headroom, not an eighty percent cut in time or CO2.

### 16 · The physical gain is real and modest  (0:22, ends 7:26)

In physical units, per measured vehicle, against fixed D-T-T: thirteen seconds less journey time, three percent. [CLICK 1] And thirty-one grams less CO2, under three percent. [PAUSE] Real, and modest: fixed D-T-T is already strong.

### 17 · The simple rule: one fitted demand split per signal plan  (0:26, ends 7:52)

The simple rule is two numbers. [CLICK 1] Balanced plan: S-P below nine hundred and sixty vehicles per hour, D-T-T above. [CLICK 2] Arterial priority: fourteen hundred and forty. The central restriction does not fit. These are fitted splits, halfway between sampled levels, not observed thresholds.

### 18 · Two numbers match the tree's decision cost  (0:33, ends 8:26)

Does the tree beat two splits? [CLICK 1] Same mean regret, and the same observed cost in all twenty-four contexts. [CLICK 2] Both choose the lowest cost in twenty-one, and miss the same three, where TECO-ten alone wins. [CLICK 3] In three tied contexts they name different policies at the same cost. Inside the grid, the tree buys nothing.

### 19 · A harder test: hold out an entire demand level  (0:19, ends 8:44)

Now a harder test. [CLICK 1] We hold out a whole demand level, all eight contexts at sixteen-eighty, and fit on the two lower levels. A new regime, not a new combination.

### 20 · At an unseen high demand, the tree loses to fixed DTT  (0:32, ends 9:17)

At sixteen-eighty, D-T-T is lowest everywhere, so fixed D-T-T has zero regret. [CLICK 1] The tree: zero point one five. It loses: beyond the highest demand it has seen, it chooses TECO-ten in four of eight. [PAUSE] [CLICK 2] And the fixed policy the training levels point to is TECO-ten: zero point five eight.

### 21 · Pooled over the three demand holdouts  (0:26, ends 9:42)

Pooled over the three demand holdouts, fixed D-T-T, named with hindsight, scores zero point zero three. [CLICK 1] The tree, zero point zero seven six; a fixed policy fitted in each fold, zero point two two. The tree beats one comparator and trails the other.

### 22 · What transfers to another network  (0:27, ends 10:10)

What transfers? The procedure: contexts known in advance, one score, regret against a strong fixed policy and hindsight, and tests on new combinations and new regimes. The intervals, the splits and the gains must be re-estimated. Our scope: one synthetic network, one O-D, three demand levels, three seeds.

### 23 · A selector comes with a tested operating range  (0:21, ends 10:31)

So a selector comes with a tested range: here, three demand levels. [CLICK 1] Outside it, falling back to a fixed reference policy is the cautious option. That is an implication to validate, not something we tested.

### 24 · The preferred policy depends on the regime  (0:26, ends 10:58)

From seven-twenty to sixteen-eighty vehicles per hour, the preferred policy changes. Inside the grid, two fitted splits recover most of the value of switching. At an unseen high demand, the tree lost to fixed D-T-T. Test the next regime before trusting a selector there. Thank you.

## 2. Short route, 7:30

| Slide | Title | Clicks | Words | Time | Ends at |
|---|---|---:|---:|---:|---:|
| 01 | When should an urban network switch routing policies? | 0 | 36 | 0:21 | 0:21 |
| 02 | Same roads, same signals, two demand levels | 3 | 53 | 0:36 | 0:57 |
| 03 | The policy is chosen before the trips begin | 1 | 39 | 0:24 | 1:20 |
| 04 | Three established routing policies | 2 | 44 | 0:27 | 1:48 |
| 06 | Twenty-four contexts, all known in advance | 2 | 57 | 0:34 | 2:22 |
| 10 | SP leads at low demand, DTT at high demand | 2 | 24 | 0:16 | 2:38 |
| 11 | The middle demand level has several winners | 1 | 37 | 0:25 | 3:03 |
| 12 | Signal timing shifts the observed switch interval | 2 | 39 | 0:25 | 3:28 |
| 13 | Within-grid test: hold out one context at a time | 2 | 44 | 0:27 | 3:55 |
| 14 | Your turn: which policy would you activate? | 3 | 57 | 0:38 | 4:33 |
| 15 | Switching recovers most of the decision headroom | 3 | 61 | 0:38 | 5:10 |
| 18 | Two numbers match the tree's decision cost | 3 | 51 | 0:32 | 5:42 |
| 20 | At an unseen high demand, the tree loses to fixed DTT | 2 | 60 | 0:38 | 6:21 |
| 23 | A selector comes with a tested operating range | 1 | 46 | 0:27 | 6:48 |
| 24 | The preferred policy depends on the regime | 0 | 52 | 0:30 | 7:18 |

Not in the short route: 05, 07, 08, 09, 16, 17, 19, 21, 22. Their essentials are folded into slides 06 (network, runs, score), 13 (fair test), 15 (physical gain), 18 (the two splits), 20 (whole-level holdout) and 23 (procedure and scope).

### 01 · When should an urban network switch routing policies?  (0:21, ends 0:21)

Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel. Imagine you operate this signalised network and, before each traffic episode, choose one routing policy for everyone going from O to D.

### 02 · Same roads, same signals, two demand levels  (0:36, ends 0:57)

At seven hundred and twenty vehicles per hour, shortest-path routing does well. [CLICK 1] At sixteen hundred and eighty, on the same roads, vehicles queue before they can enter. [CLICK 2] Mean entry delay: four hundred and forty-seven seconds under shortest path, six under travel-time routing. [PAUSE] [CLICK 3] So when should the operator switch, and what is it worth?

### 03 · The policy is chosen before the trips begin  (0:24, ends 1:20)

Two decisions. Before the episode, the operator picks one policy from the scheduled demand, the restriction and the signal plan. [CLICK 1] At each departure, that policy assigns the route. We evaluate the first decision only; the policies themselves are unchanged.

### 04 · Three established routing policies  (0:27, ends 1:48)

Three established policies. S-P, the purple circle: the shortest route. [CLICK 1] D-T-T, the amber triangle: the lowest estimated travel time. [CLICK 2] TECO-ten, the green diamond: the lowest estimated CO2 within ten percent of the fastest. None is new; the question is which one to switch on.

### 06 · Twenty-four contexts, all known in advance  (0:34, ends 2:22)

On a synthetic mesh with twelve signalised junctions, we vary three demand levels, [CLICK 1] four restriction settings [CLICK 2] and two signal plans: twenty-four contexts, known before the episode. Three paired seeds and six configurations give four hundred and thirty-two runs, but twenty-four decision instances. One score: time and CO2, each over a fixed reference, weighted equally. Lower is better.

### 10 · SP leads at low demand, DTT at high demand  (0:16, ends 2:38)

The lowest-cost policy in each context. [CLICK 1] At seven-twenty, S-P in all eight; in three it ties with TECO-ten. [CLICK 2] At sixteen-eighty, D-T-T in all eight.

### 11 · The middle demand level has several winners  (0:25, ends 3:03)

[CLICK 1] At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, S-P tied with TECO-ten in three. [PAUSE] The preferred policy depends on the regime, and within a restriction it often changes with the signal plan.

### 12 · Signal timing shifts the observed switch interval  (0:25, ends 3:28)

Take the lower restriction. [CLICK 1] Under the balanced plan, the switch from S-P to D-T-T falls between seven-twenty and twelve hundred. [CLICK 2] Under arterial priority it moves up, as in three of the four restriction settings. We observe intervals, not thresholds.

### 13 · Within-grid test: hold out one context at a time  (0:27, ends 3:55)

Is switching worth it? [CLICK 1] We hold out one context with its three replications, fit a rule on the other twenty-three, and let it choose. [CLICK 2] Twenty-four times. Its demand, restriction and signal plan each still appear in training: a new combination, not a new regime.

### 14 · Your turn: which policy would you activate?  (0:38, ends 4:33)

Your turn: twelve hundred vehicles per hour, no restriction, balanced timing. Which policy? [PAUSE] [CLICK 1] Both rules choose D-T-T. [CLICK 2] The observed costs: S-P one point three two, D-T-T zero point eight nine five, TECO-ten zero point eight seven one. [CLICK 3] TECO-ten was best. The gap, zero point zero two four, is the regret: selected cost minus the lowest observed cost.

### 15 · Switching recovers most of the decision headroom  (0:38, ends 5:10)

Averaged over the held-out contexts: [CLICK 1] fixed D-T-T, the best single policy, zero point zero three; hindsight scores zero. [CLICK 2] The selector: zero point zero zero six. [CLICK 3] Seventy-nine point nine percent of the decision headroom, not of the emissions. In physical units: thirteen seconds and thirty-one grams less per vehicle, about three percent each. Real, and modest, because fixed D-T-T is already strong.

### 18 · Two numbers match the tree's decision cost  (0:32, ends 5:42)

The rule can be very simple: one demand split per signal plan, nine hundred and sixty or fourteen hundred and forty. [CLICK 1] It matches the depth-three tree: same regret, same observed cost in all twenty-four contexts. [CLICK 2] Both miss the same three. [CLICK 3] In three ties they name different policies at the same cost.

### 20 · At an unseen high demand, the tree loses to fixed DTT  (0:38, ends 6:21)

Now we hold out all eight contexts at sixteen-eighty and fit on the lower levels: a new regime. Fixed D-T-T has zero regret there. [CLICK 1] The tree: zero point one five. It loses: beyond the highest demand it has seen, it chooses TECO-ten in four of eight contexts. [PAUSE] [CLICK 2] The fixed policy the training levels point to, TECO-ten: zero point five eight.

### 23 · A selector comes with a tested operating range  (0:27, ends 6:48)

So a selector comes with a tested range: here, three demand levels. [CLICK 1] Outside it, a fixed fallback is the cautious option, still to be validated. The procedure transfers; the intervals, splits and gains must be re-estimated. Our scope: one synthetic network, one O-D, three demand levels.

### 24 · The preferred policy depends on the regime  (0:30, ends 7:18)

Inside the grid, two fitted splits recover most of the value of switching. At an unseen high demand, the tree lost to fixed D-T-T. From seven-twenty to sixteen-eighty vehicles per hour, I would not keep the same policy, but I would test the next regime before trusting a selector there. Thank you.

## 3. Question slides A1–A6 (20–30 s answers)

Reach them from the small teal pill on the related talk slide, or from the A1–A6 index on slide 24. Each question slide has a ‹ back link to its talk slide and an A1–A6 bar to move between answers.

### A1 · Design, paired traffic and fair comparison

*Likely question:* Is the comparison between the policies fair?

What we measured: every configuration runs on the same network, demand manifest, signal plan, fleet and catalogue of twenty-nine legal routes, and meets the same three seeds in each context. All 432 runs completed and were kept. Routes are assigned once, at departure; D-T-T and TECO use the last complete sixty-second interval. What it supports: differences come from the routing objective. What remains open: en-route rerouting and partial compliance, which we did not simulate.

### A2 · Complete regime map, brackets, ties and uncertainty

*Likely question:* How sure are you about where the preference switches?

Eight switching intervals, one per restriction and signal plan, each four hundred and eighty vehicles per hour wide because we sampled three levels. With a descriptive rule, an S-P versus D-T-T margin larger than two standard errors over three seeds, six of the eight are resolved at both ends. Six contexts are exact S-P and TECO-ten ties, all under arterial priority. Open: the two central-restriction intervals and the exact switch point, which needs finer demand levels.

### A3 · All six selection methods

*Likely question:* If two splits are enough, why fit a tree at all?

The tree is a check, not the proposal. Under the same held-out protocol, one shared split recovers thirty-eight percent of the headroom, a depth-one tree fifty-three, one split per signal plan and the depth-three tree both seventy-nine point nine. Extra capacity adds nothing on this grid. The tree's prediction error is forty-five seconds and eighty-two grams, yet its decisions are as good as the two splits. Both miss D009, D011 and D014, where TECO-ten alone is lowest.

### A4 · Demand-level transfer: folds, baselines and provenance

*Likely question:* What exactly goes wrong when a demand level is missing?

Fold by fold: with seven-twenty held out, the tree is better than fixed D-T-T; with twelve hundred held out, they are equal; with sixteen-eighty held out, the tree picks TECO-ten in half of the contexts and reaches zero point one four nine. One sensitivity: the archived analysis enters demand in thousands of vehicles per hour; in raw vehicles per hour the twelve-hundred fold sits exactly on a midpoint split and pooled regret becomes zero point one five one. We report it as a sensitivity; the records do not say when the unit was chosen.

### A5 · Weights, criteria and the emission estimator

*Likely question:* Do journey time and CO2 really pull in different directions here?

Mostly they do not. Within a context the two criteria correlate at about zero point nine six across the three policies. Moving the time weight from zero to one keeps seventy-eight to eighty-two percent of the headroom and changes no selector decision. A caution on emissions: the estimator has a small average error but, in a separate route probe, ordered routes correctly in only three of eight panels. That is why pure eco-routing stays outside the portfolio.

### A6 · Generalisation limits and next validation experiments

*Likely question:* Would these results hold on a real network?

The numbers do not generalise; the procedure does. This is one synthetic mesh with one primary O-D, three demand levels, three seeds, a homogeneous fleet, routing at departure and full compliance. The next experiments: a finer demand grid, two intermediate levels at one hundred and forty-four extra runs here; a calibrated multi-O-D network; partial compliance; and a simulated fallback outside the declared range. We make no claim about a real city.

## 4. Delivery notes

- **Slide 02**: let 447.5 s and 6.3 s register (pause) before the question appears.
- **Slide 14**: ask the room, wait three seconds, then click. The costs appear together; the regret gap last.
- **Slide 15**: say “share of decision headroom” every time you say 79.9%. It is not a 79.9% cut in time or CO2.
- **Slide 18**: keep “same observed cost in 24 of 24” separate from “lowest-cost choice in 21 of 24”.
- **Slide 20**: pause after the tree’s value; it is the result the talk was built to test.
- If you are behind at slide 13, use the short-route sentences for 16–18 and skip 21 (pooled values are in A4).

## 5. Explications en français (préparation)

**Contextes.** Un contexte = une combinaison connue avant l’épisode : niveau de demande (720, 1 200 ou 1 680 véh/h), restriction annoncée (aucune, haute, centrale, basse) et plan de feux (équilibré ou priorité à l’artère). 3 × 4 × 2 = 24 contextes (D001 à D024). Chaque contexte est simulé avec 3 graines appariées ; on moyenne les graines, d’où 24 instances de décision.

**Configurations de routage.** Six configurations : SP (plus court chemin), DTT (temps de parcours estimé le plus faible, intervalle de 60 s précédent), TECO10 (CO₂ estimé le plus faible parmi les routes à moins de 10 % du temps le plus rapide) forment le portefeuille ; TECO05 et TECO15 testent la tolérance ; ECO (éco-routage pur) est un diagnostic. 24 × 6 × 3 = 432 simulations.

**R0 à R5.** R0 : meilleure politique fixe sur les contextes d’apprentissage (DTT). R1 : un seuil de demande commun. R2 : un seuil de demande par plan de feux. R3 : arbre de régression multi-sorties de profondeur 1. R4 : arbre de profondeur 3, feuilles d’au moins 2 contextes. R5 : référence a posteriori (meilleure politique observée), pas une méthode.

**R2 et R4.** R2 apprend deux seuils : 960 véh/h (plan équilibré) et 1 440 véh/h (priorité artère) ; il ne choisit qu’entre SP et DTT. R4 prédit temps et CO₂ de chaque politique et choisit le coût prédit le plus faible. Les deux ont le même regret moyen (0,00606) et le même coût observé dans les 24 contextes ; 21/24 choix de coût minimal ; dans 3 contextes à égalité (D010, D012, D016) ils nomment des politiques différentes (SP contre TECO10) au même coût.

**Regret.** Regret d’un choix = coût normalisé de la politique choisie − coût le plus faible observé dans ce contexte. Zéro = meilleur choix. Exemple D009 : DTT choisi (0,89485), TECO10 meilleur (0,87096), regret 0,02389.

**Marge de décision (headroom).** Regret moyen de la meilleure politique fixe (DTT, 0,03018) : c’est tout ce qu’un sélecteur peut gagner, puisque la référence a posteriori vaut 0. R4 ramène le regret à 0,00606 : (0,03018 − 0,00606) / 0,03018 = 79,9 % de la marge récupérée. Ce n’est pas une baisse de 79,9 % du temps ou du CO₂ : en unités physiques, −13,00 s (−3,06 %) et −30,71 g (−2,68 %) par véhicule mesuré.
