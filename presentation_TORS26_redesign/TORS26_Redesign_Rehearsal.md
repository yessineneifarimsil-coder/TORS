# TORS’26 rehearsal script (redesigned deck)

IC_TORS’26, submission 769337 · *Regime-Dependent Selection of Urban Routing Policies: Decision Value and Generalisation Limits in a Signalised Network*

File: `TORS26_Conference_Redesigned.pptx`. Slide numbers below are the visible numbers (`01 / 24` … `24 / 24`, `A1` … `A6`). Physically, A1–A6 sit between 23 and 24 and are **hidden**: the ordinary slideshow and both custom shows go from 23 straight to 24.

- **Full route, 11:00**: custom show *Full talk 11:00* (01–24).
- **Short route, 7:30**: custom show *Short route 7:30* (01, 02, 03, 04, 06, 07, 09, 11, 12, 14, 15, 16, 18, 20, 23, 24).

**[CLICK n]** is the n-th click on the slide; **[PAUSE]** is two to three seconds of silence. Say *S-P*, *D-T-T* and *TECO-ten* letter by letter. Spoken numbers are rounded; slides carry exact values.

**Timing is estimated, not measured live**: 110 spoken words per minute, plus 1 s per click, 2.5 s per pause and 1.5 s per slide change. Rehearse twice aloud with a stopwatch and trim slides 05, 08 or 17 first if the full route runs long.

Estimated totals: full route **10:30** (1039 words, 25 clicks; target 10:15–10:30) · short route **6:46** (650 words, 23 clicks; target 6:45–7:00).

## 1. Full route

| Slide | Title | Clicks | Words | Time | Ends at |
|---|---|---:|---:|---:|---:|
| 01 | Cover | 0 | 40 | 0:23 | 0:23 |
| 02 | Outline | 0 | 35 | 0:20 | 0:44 |
| 03 | Same network, different demand | 3 | 63 | 0:41 | 1:25 |
| 04 | One policy per episode, one route per departure | 1 | 51 | 0:30 | 1:55 |
| 05 | One controlled signalised network | 0 | 38 | 0:22 | 2:17 |
| 06 | Three routing objectives, chosen once per episode | 2 | 39 | 0:25 | 2:41 |
| 07 | Twenty-four contexts, all known before the episode | 2 | 31 | 0:20 | 3:02 |
| 08 | Same traffic, six routing configurations | 0 | 50 | 0:28 | 3:30 |
| 09 | One score per context and policy: time and CO2 | 0 | 33 | 0:19 | 3:49 |
| 10 | Four reference points for choosing a policy | 0 | 44 | 0:25 | 4:15 |
| 11 | SP leads at 720, DTT at 1,680; the middle is mixed | 3 | 54 | 0:34 | 4:48 |
| 12 | Signal timing shifts where the order changes | 2 | 58 | 0:35 | 5:23 |
| 13 | R2: signal plan first, then one demand split | 1 | 38 | 0:23 | 5:46 |
| 14 | Within-grid test: one context out, 23 to fit | 1 | 32 | 0:20 | 6:06 |
| 15 | Your turn: which policy would you activate? | 3 | 61 | 0:40 | 6:46 |
| 16 | A selector recovers 79.9% of the decision headroom | 2 | 64 | 0:38 | 7:24 |
| 17 | The physical gain is real and modest | 0 | 45 | 0:26 | 7:50 |
| 18 | Two splits match the tree’s decision cost | 2 | 48 | 0:29 | 8:19 |
| 19 | A harder test: hold out a whole demand level | 1 | 26 | 0:17 | 8:36 |
| 20 | At an unseen 1,680 veh/h, the tree loses to fixed DTT | 2 | 40 | 0:28 | 9:04 |
| 21 | Pooled over three demand holdouts | 0 | 46 | 0:26 | 9:30 |
| 22 | What the evidence covers, and what comes next | 0 | 43 | 0:25 | 9:55 |
| 23 | The preferred policy depends on the regime | 0 | 50 | 0:28 | 10:23 |
| 24 | Thank you for your attention | 0 | 10 | 0:07 | 10:30 |

### 01 / 24 · Cover  (0:23, ends 0:23)

Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel; my co-authors are Ahmed Frikha and Nadir Farhi. This talk is about choosing a routing policy for a network, and where that choice stops being reliable.

### 02 / 24 · Outline  (0:20, ends 0:44)

Six stops: the problem, the experimental design, the regimes we observe, the value of choosing, how far it generalises, and the conclusion. The marker in the top corner shows where we are on this route.

### 03 / 24 · Same network, different demand  (0:41, ends 1:25)

Here is one signalised network at seven hundred and twenty vehicles per hour. [CLICK 1] Now raise demand to sixteen hundred and eighty, on the same roads and signals. Vehicles queue before they can even enter. [CLICK 2] Under shortest-path routing, the mean entry delay is four hundred and forty-seven seconds. Under travel-time routing, six. [PAUSE] [CLICK 3] So when should the operator switch policies, and what is it worth?

### 04 / 24 · One policy per episode, one route per departure  (0:30, ends 1:55)

Two decisions. Before the episode, the operator knows the scheduled demand, the announced restriction and the signal plan, and activates one policy. [CLICK 1] Then, at each departure, that policy assigns the route. We measure, on one controlled network, when the preferred policy changes, what a selector recovers, and where that value stops.

### 05 / 24 · One controlled signalised network  (0:22, ends 2:17)

The network is a synthetic three-by-four mesh: twelve signalised junctions, one primary origin–destination pair, twenty-nine legal routes and three restriction sites, at most one active. Three corridors have different speeds and lanes; the central one is the shortest.

### 06 / 24 · Three routing objectives, chosen once per episode  (0:25, ends 2:41)

Three established objectives. S-P, the violet circle, takes the shortest route. [CLICK 1] D-T-T, the amber triangle, minimises estimated travel time and can detour. [CLICK 2] TECO-ten, the green diamond, minimises estimated CO2 among routes within ten percent of the fastest estimated time.

### 07 / 24 · Twenty-four contexts, all known before the episode  (0:20, ends 3:02)

We vary what is known before the episode: three demand levels, [CLICK 1] four restriction settings [CLICK 2] and two signal plans. Twenty-four contexts. Each cell keeps its identity for the rest of the talk.

### 08 / 24 · Same traffic, six routing configurations  (0:28, ends 3:30)

Each context runs under six configurations: the three portfolio policies, two other TECO allowances as a sensitivity check, and pure eco-routing as a diagnostic. All six meet the same three paired seeds, so they face the same traffic. Averaging the seeds gives twenty-four decision cases, not four hundred and thirty-two.

### 09 / 24 · One score per context and policy: time and CO2  (0:19, ends 3:49)

One score: mean journey time and mean tailpipe CO2 per measured vehicle, each over a fixed reference, weighted equally. Lower is better, and the fixed references keep every context on one common scale.

### 10 / 24 · Four reference points for choosing a policy  (0:25, ends 4:15)

Four reference points: fixed D-T-T; R-two, a simple rule; R-four, a regression tree that predicts time and CO2 for each policy; and R-five, hindsight. Fixed D-T-T and hindsight are the two ends: a selector has to beat the first and cannot beat the second.

### 11 / 24 · SP leads at 720, DTT at 1,680; the middle is mixed  (0:34, ends 4:48)

Here is the lowest-cost policy in each context. [CLICK 1] At seven-twenty, S-P in all eight; at sixteen-eighty, D-T-T in all eight. [CLICK 2] At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, S-P tied with TECO-ten in three. Dashed outlines mark margins three seeds cannot settle. [CLICK 3] Watch these six cells: the lower restriction.

### 12 / 24 · Signal timing shifts where the order changes  (0:35, ends 5:23)

The same six cells, now on one demand axis, one strip per signal plan. [CLICK 1] Balanced: the order changes from S-P to D-T-T between seven-twenty and twelve hundred. [CLICK 2] Arterial priority: later, between twelve hundred and sixteen-eighty, as in three of the four restriction settings. The central restriction is the exception. We observe intervals between sampled levels, not switch points.

### 13 / 24 · R2: signal plan first, then one demand split  (0:23, ends 5:46)

That suggests a simple rule. Read the signal plan first. Balanced: S-P below nine hundred and sixty vehicles per hour, D-T-T above. [CLICK 1] Arterial priority: fourteen hundred and forty. These are fitted values, shown apart from the observed intervals.

### 14 / 24 · Within-grid test: one context out, 23 to fit  (0:20, ends 6:06)

To test a selector fairly, [CLICK 1] we take one context out with its three replications, fit on the other twenty-three, and let it choose. Twenty-four times: a new combination, not a new regime.

### 15 / 24 · Your turn: which policy would you activate?  (0:40, ends 6:46)

Your turn. Twelve hundred vehicles per hour, no restriction, balanced timing. Which policy? [PAUSE] [CLICK 1] R-two can choose S-P or D-T-T; R-four can also choose TECO-ten. Both chose D-T-T. [CLICK 2] The observed costs: S-P one point three two, D-T-T zero point eight nine five, TECO-ten zero point eight seven one. [CLICK 3] TECO-ten was best. That small gap, zero point zero two four, is the regret.

### 16 / 24 · A selector recovers 79.9% of the decision headroom  (0:38, ends 7:24)

Over the twenty-four held-out contexts, fixed D-T-T has a mean regret of zero point zero three. [CLICK 1] The selector: zero point zero zero six. [CLICK 2] Seventy-nine point nine percent of the decision headroom, with the lowest-cost choice in twenty-one of twenty-four. That is a share of decision headroom, not an eighty percent cut in time or CO2. Physically: thirteen seconds and thirty-one grams less per vehicle.

### 17 / 24 · The physical gain is real and modest  (0:26, ends 7:50)

Per measured vehicle, journey time falls from four hundred and twenty-five to four hundred and twelve seconds, and CO2 from eleven hundred and forty-five to eleven hundred and fifteen grams: about three percent in each unit. Real, and modest, because fixed D-T-T is already strong.

### 18 / 24 · Two splits match the tree’s decision cost  (0:29, ends 8:19)

Does the tree beat two splits? [CLICK 1] Same observed cost in all twenty-four contexts, and twenty-one lowest-cost choices each. [CLICK 2] In three ties they name different policies at the same cost, and both miss the same three contexts, where TECO-ten alone is best. Inside the grid, the tree buys nothing.

### 19 / 24 · A harder test: hold out a whole demand level  (0:17, ends 8:36)

Now a harder test. [CLICK 1] We hold out a whole demand level, all eight contexts at sixteen-eighty, and fit on the two lower levels: a new regime.

### 20 / 24 · At an unseen 1,680 veh/h, the tree loses to fixed DTT  (0:28, ends 9:04)

There, D-T-T is lowest everywhere, so fixed D-T-T has zero regret. [CLICK 1] The tree: zero point one five. It loses, picking TECO-ten in four of eight. [PAUSE] [CLICK 2] And the fixed policy the training levels point to, TECO-ten, scores zero point five eight.

### 21 / 24 · Pooled over three demand holdouts  (0:26, ends 9:30)

Pooled over the three holdouts: fixed D-T-T zero point zero three, the tree zero point zero seven six, and the fixed policy fitted inside each fold zero point two two. The tree beats what the training levels would fix, and trails the policy named with hindsight.

### 22 / 24 · What the evidence covers, and what comes next  (0:25, ends 9:55)

Frozen, the selectors were checked at two new levels, ten-eighty and thirteen-twenty, with a hundred and forty-four new runs: they still beat fixed D-T-T. Beyond this range, a fixed fallback is the next test; on another network, the numbers must be estimated again.

### 23 / 24 · The preferred policy depends on the regime  (0:28, ends 10:23)

So the preferred policy depends on the regime. Inside the grid, two fitted splits recover most of the value of switching, and they still do at the two validation levels. At an unseen high demand, the tree lost to fixed D-T-T. Test the next regime before trusting a selector there.

### 24 / 24 · Thank you for your attention  (0:07, ends 10:30)

Thank you for your attention. I'm happy to take questions.

## 2. Short route

| Slide | Title | Clicks | Words | Time | Ends at |
|---|---|---:|---:|---:|---:|
| 01 | Cover | 0 | 35 | 0:20 | 0:20 |
| 02 | Outline | 0 | 22 | 0:13 | 0:34 |
| 03 | Same network, different demand | 3 | 45 | 0:31 | 1:05 |
| 04 | One policy per episode, one route per departure | 1 | 46 | 0:27 | 1:32 |
| 06 | Three routing objectives, chosen once per episode | 2 | 37 | 0:24 | 1:56 |
| 07 | Twenty-four contexts, all known before the episode | 2 | 49 | 0:30 | 2:26 |
| 09 | One score per context and policy: time and CO2 | 0 | 26 | 0:16 | 2:42 |
| 11 | SP leads at 720, DTT at 1,680; the middle is mixed | 3 | 45 | 0:29 | 3:10 |
| 12 | Signal timing shifts where the order changes | 2 | 36 | 0:23 | 3:33 |
| 14 | Within-grid test: one context out, 23 to fit | 1 | 44 | 0:26 | 4:00 |
| 15 | Your turn: which policy would you activate? | 3 | 54 | 0:36 | 4:36 |
| 16 | A selector recovers 79.9% of the decision headroom | 2 | 50 | 0:30 | 5:06 |
| 18 | Two splits match the tree’s decision cost | 2 | 49 | 0:30 | 5:36 |
| 20 | At an unseen 1,680 veh/h, the tree loses to fixed DTT | 2 | 57 | 0:37 | 6:13 |
| 23 | The preferred policy depends on the regime | 0 | 45 | 0:26 | 6:39 |
| 24 | Thank you for your attention | 0 | 10 | 0:07 | 6:46 |

Skipped: 05, 08, 10, 13, 17, 19, 21, 22. Their essentials are carried by 07 (network, paired seeds, 432 runs), 14 (the methods compared), 15 (eligible outputs), 16 (physical gains), 18 (both fitted splits), 20 (whole-level holdout) and 23 (scope).

### 01 / 24 · Cover  (0:20, ends 0:20)

Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel, with Ahmed Frikha and Nadir Farhi. This talk is about choosing a routing policy, and where that choice stops being reliable.

### 02 / 24 · Outline  (0:13, ends 0:34)

Six stops: the problem, the experimental design, the regimes we observe, the value of choosing, how far it generalises, and the conclusion.

### 03 / 24 · Same network, different demand  (0:31, ends 1:05)

Here is one signalised network at seven hundred and twenty vehicles per hour. [CLICK 1] At sixteen-eighty, on the same roads, vehicles queue to enter. [CLICK 2] Four hundred and forty-seven seconds under shortest path, six under travel-time routing. [PAUSE] [CLICK 3] So when should we switch, and what is it worth?

### 04 / 24 · One policy per episode, one route per departure  (0:27, ends 1:32)

Before the episode, the operator knows the demand, the restriction and the signal plan, and picks one policy for the whole episode. [CLICK 1] At each departure, that policy assigns the route. We measure when the preferred policy changes, what a selector recovers, and where that value stops.

### 06 / 24 · Three routing objectives, chosen once per episode  (0:24, ends 1:56)

Three established objectives. S-P: the shortest route. [CLICK 1] D-T-T: the lowest estimated travel time. [CLICK 2] TECO-ten: the lowest estimated CO2 within ten percent of the fastest estimated time. None is new; the question is which one to switch on.

### 07 / 24 · Twenty-four contexts, all known before the episode  (0:30, ends 2:26)

On a synthetic three-by-four mesh we vary three demand levels, [CLICK 1] four restriction settings [CLICK 2] and two signal plans: twenty-four contexts. Six configurations meet the same three paired seeds, so they face the same traffic: four hundred and thirty-two runs, but twenty-four decision cases, because seeds are averaged within a context.

### 09 / 24 · One score per context and policy: time and CO2  (0:16, ends 2:42)

One score: journey time and CO2 per vehicle, each over a fixed reference, weighted equally. Lower is better, and every context sits on one common scale.

### 11 / 24 · SP leads at 720, DTT at 1,680; the middle is mixed  (0:29, ends 3:10)

The lowest-cost policy per context. [CLICK 1] S-P everywhere at seven-twenty, D-T-T everywhere at sixteen-eighty. [CLICK 2] At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, S-P tied with TECO-ten in three. Dashed outlines mark margins three seeds cannot settle. [CLICK 3] Watch the six lower-restriction cells.

### 12 / 24 · Signal timing shifts where the order changes  (0:23, ends 3:33)

On one demand axis: [CLICK 1] balanced, the order changes between seven-twenty and twelve hundred; [CLICK 2] arterial priority, later, as in three of four restriction settings. The central restriction is the exception, and we observe intervals, not switch points.

### 14 / 24 · Within-grid test: one context out, 23 to fit  (0:26, ends 4:00)

We compare a fixed policy, a simple rule and a regression tree. [CLICK 1] Each context is held out with its three replications; the selector is fitted on the other twenty-three and chooses for the last one. Twenty-four times: a new combination, not a new regime.

### 15 / 24 · Your turn: which policy would you activate?  (0:36, ends 4:36)

Twelve hundred, no restriction, balanced. Your choice? [PAUSE] [CLICK 1] The rule can choose S-P or D-T-T, the tree also TECO-ten. Both chose D-T-T. [CLICK 2] The observed costs: S-P one point three two, D-T-T zero point eight nine five, TECO-ten zero point eight seven one. [CLICK 3] TECO-ten was best: that gap, zero point zero two four, is the regret.

### 16 / 24 · A selector recovers 79.9% of the decision headroom  (0:30, ends 5:06)

Averaged over all held-out contexts, fixed D-T-T scores zero point zero three. [CLICK 1] The selector, zero point zero zero six. [CLICK 2] Seventy-nine point nine percent of the headroom, twenty-one of twenty-four best choices: a share of headroom, not of emissions. Physically: thirteen seconds and thirty-one grams per vehicle, about three percent each.

### 18 / 24 · Two splits match the tree’s decision cost  (0:30, ends 5:36)

The simple rule is two fitted splits: nine-sixty for the balanced plan and fourteen-forty under arterial priority. [CLICK 1] It matches the tree: same observed cost in all twenty-four contexts, and twenty-one lowest-cost choices each. [CLICK 2] Three ties carry different names at the same cost. Inside the grid, the tree buys nothing.

### 20 / 24 · At an unseen 1,680 veh/h, the tree loses to fixed DTT  (0:37, ends 6:13)

Now a harder test: we hold out all eight contexts at sixteen-eighty and train on the two lower levels, a new regime. There, D-T-T is lowest everywhere, so fixed D-T-T scores zero. [CLICK 1] The tree: zero point one five. It loses, picking TECO-ten in four of eight. [PAUSE] [CLICK 2] The fixed policy the training levels suggest: zero point five eight.

### 23 / 24 · The preferred policy depends on the regime  (0:26, ends 6:39)

The preferred policy depends on the regime; inside the grid, two splits recover most of the value; at an unseen demand, the tree lost to fixed D-T-T. Our scope: one synthetic network and three demand levels. Test the next regime before trusting a selector there.

### 24 / 24 · Thank you for your attention  (0:07, ends 6:46)

Thank you for your attention. I'm happy to take questions.

## 3. Question slides A1–A6 (20–30 s answers)

Open them from the A1–A6 row on slide 24, or from the small teal pill on the related talk slide. On each annex, **‹ back** returns to the slide you came from (PowerPoint *last slide viewed*) and **closing 24 ›** jumps to the thank-you slide. In the PDF, both go to the last page, and the outline has a *24 · Thank you* bookmark.

### A1 · Paired design and cohort

*Likely question:* Is the comparison between the policies fair?

Every configuration runs on the same network, demand manifest, signal plan, fleet and catalogue of twenty-nine legal routes, and meets the same three seeds in each context. All 432 runs completed and were kept. Routes are assigned once, at departure; D-T-T and TECO use the last complete sixty-second interval. Open: en-route rerouting and partial compliance, which we did not simulate.

### A2 · Regime map and uncertainty

*Likely question:* How sure are you about where the preference switches?

Eight intervals, one per restriction and signal plan, each four hundred and eighty vehicles per hour wide because we sampled three levels. With a descriptive rule, an S-P versus D-T-T margin larger than two standard errors, six of the eight are resolved at both ends. Six contexts are exact S-P and TECO-ten ties, all under arterial priority. The exact switch point needs finer demand levels.

### A3 · All six selection methods

*Likely question:* If two splits are enough, why fit a tree at all?

The tree is a check, not the proposal. Under the same protocol one shared split recovers thirty-eight percent, a depth-one tree fifty-three, one split per signal plan and the depth-three tree both seventy-nine point nine. The tree's prediction error is forty-five seconds and eighty-two grams, yet its decisions match the two splits.

### A4 · Demand holdouts and baselines

*Likely question:* What exactly goes wrong when a demand level is missing?

With seven-twenty held out the tree beats fixed D-T-T; with twelve hundred held out they tie; with sixteen-eighty held out the tree picks TECO-ten in half of the contexts. One sensitivity: in raw vehicles per hour the twelve-hundred fold sits exactly on a midpoint split and pooled regret becomes zero point one five one. Records do not say when the unit was chosen, so we report it as a sensitivity.

### A5 · Weights and emission estimator

*Likely question:* Do journey time and CO2 really pull in different directions here?

Mostly not: within a context they correlate at about zero point nine six. Moving the time weight from zero to one keeps seventy-eight to eighty-two percent of the headroom and changes no selector decision. The emission estimator has a small average error but ordered routes correctly in only three of eight probe panels.

### A6 · Intermediate-demand validation

*Likely question:* Does the selector hold between the tested demand levels?

We froze the selectors on the original twenty-four contexts and simulated sixteen new ones at ten-eighty and thirteen-twenty vehicles per hour, a hundred and forty-four runs with new seeds. Every adaptive selector stays well below fixed D-T-T, about zero point zero one against zero point zero five. Access to TECO-ten changes eight decisions but only two outcomes: under the central restriction it is worse at ten-eighty and better at thirteen-twenty, where D-T-T is still best. The simple lookup rule makes exactly the tree's choices.

## 4. Delivery notes

- **03**: let 447.5 s and 6.3 s sit on screen before the question appears.
- **15**: ask the room, wait three seconds, then click. The three costs appear together; the regret bracket last.
- **16**: say “share of decision headroom” with 79.9%; the physical summary on the right stays visible throughout.
- **18**: keep “same observed cost in 24 of 24” separate from “21 of 24 lowest-cost choices”.
- **20**: pause after the tree’s value; this is the limit the talk was built to test.
- Presenting from the PDF: use the bookmark *24 · Thank you* or click the “23 / 24” number on page 23 to skip the annex pages.

## 5. Notes de préparation (français)

**Politiques de routage.** SP choisit l’itinéraire le plus court (ici le corridor central). DTT choisit l’itinéraire au temps de parcours estimé le plus faible (temps mesurés sur le dernier intervalle complet de 60 s). TECO10 choisit, parmi les itinéraires dont le temps estimé est au plus 10 % au-dessus du plus rapide, celui au CO₂ estimé le plus faible. Une seule politique est active pendant tout l’épisode ; elle attribue un itinéraire à chaque départ.

**Contextes et simulations.** 24 contextes = 3 niveaux de demande (720, 1 200, 1 680 véh/h) × 4 restrictions (aucune, haute, centrale, basse) × 2 plans de feux (équilibré, priorité à l’artère), tous connus avant l’épisode. Six configurations (SP, DTT, TECO05, TECO10, TECO15, ECO) × 3 graines appariées = 432 simulations ; la moyenne des graines donne 24 cas de décision.

**Sélecteurs.** R0 : politique fixe (DTT). R1 : un seuil de demande commun. R2 : un seuil par plan de feux, 960 véh/h (équilibré) et 1 440 véh/h (priorité artère), entre SP et DTT. R3 : arbre de profondeur 1. R4 : arbre de profondeur 3 qui prédit temps et CO₂ de chaque politique et choisit le coût prédit le plus faible. R5 : référence a posteriori.

**Coût et regret.** Coût = 0,5 × temps moyen / 542,844 s + 0,5 × CO₂ moyen / 1 263,515 g. Regret = coût de la politique choisie − coût observé le plus faible dans ce contexte. D009 : DTT choisi (0,89485), TECO10 meilleur (0,87096), regret 0,02389.

**Marge récupérée.** La politique fixe DTT laisse un regret moyen de 0,03018 ; le sélecteur 0,00606 ; la référence a posteriori 0. (0,03018 − 0,00606) / 0,03018 = 79,9 % de la marge de décision récupérée : ce n’est pas une baisse de 79,9 % du temps ou du CO₂. En unités physiques : −13,00 s (−3,06 %) et −30,71 g (−2,68 %) par véhicule mesuré.

**Limite de transfert.** Si l’on retire tout le niveau 1 680 véh/h de l’apprentissage, l’arbre obtient 0,14856 contre 0 pour DTT fixe, et la politique fixe choisie sur les deux niveaux d’apprentissage (TECO10) obtient 0,58020.
