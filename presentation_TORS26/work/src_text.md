<!-- Slide number: 1 -->
![University of Sfax logo](logo_2)
![OLID Laboratory logo](logo_0)
![ISGI Sfax logo](logo_1)
![Université Gustave Eiffel, COSYS department logo](logo_3)
IC_TORS'26   ·   SUBMISSION 769337
When should an urban network switch routing policies?
O
D
Regime-Dependent Selection of Urban Routing Policies: Decision Value and Generalisation Limits in a Signalised Network
Mohamed Yessine Naifar ¹ ²  ·  Ahmed Frikha ¹  ·  Nadir Farhi ²
¹ OLID Laboratory, ISGIS, University of Sfax, Tunisia
² COSYS-GRETTIA, Université Gustave Eiffel, France
Synthetic signalised mesh  ·  primary flow from O to D

### Notes:
TIME 0:20  |  ends at 0:20  |  clicks on this slide: 0  |  7:30 route: 0:25
Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel.
You operate this signalised network. Before each traffic episode, you choose one routing policy for everyone travelling from O to D.
7:30 ROUTE (0:25): Good morning. I'm Yessine Naifar, from the University of Sfax and Université Gustave Eiffel. You operate this network and choose one routing policy for each traffic episode. At high demand, vehicles wait four hundred and forty-seven seconds to enter under shortest-path routing, and six seconds under travel-time routing. [PAUSE] So when is it worth switching policy?

<!-- Slide number: 2 -->
2
Outline
Introduction
Benchmark
Regimes
01
02
03
The question, the two decisions, three routing policies
Network, 24 traffic contexts, paired simulations, one score
Where the preferred policy changes
Decision value
Transfer limits
Conclusion
04
05
06
What switching is worth, and how simple the rule can be
What happens at a demand level never seen
What transfers, and the tested operating range
Six backup slides (A1 to A6) are kept for questions.

### Notes:
TIME 0:15  |  ends at 0:35  |  clicks on this slide: 0  |  7:30 route: SKIP
The talk has six parts. The question and the policies, then the benchmark. Then three results: where the preferred policy changes, what switching is worth, and where that value stops. And the conclusion.
7:30 ROUTE: this slide is skipped.

<!-- Slide number: 3 -->
3
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Opening question    |    Two decisions    |    Policies
The same network at two demand levels
720  veh/h
SP
journeys 17.9 s shorter than with DTT
1,680  veh/h
O
D
mean wait to enter the network
447.5 s
6.3 s
SP
DTT
SP = shortest path  ·  DTT = lowest estimated travel time
Would you keep the same routing policy?
Same roads  ·  same signals  ·  two simulated conditions
Source: paper, SP versus DTT decomposition (primary flow, means over the 8 contexts of each demand level)

### Notes:
TIME 0:30  |  ends at 1:05  |  clicks on this slide: 2  |  7:30 route: SKIP
At seven hundred and twenty vehicles per hour, shortest-path routing does well: journeys are eighteen seconds shorter than with travel-time routing.
[CLICK] At sixteen hundred and eighty, on the same network, vehicles wait four hundred and forty-seven seconds just to enter under shortest path. Under travel-time routing: six seconds. [PAUSE]
[CLICK] So would you keep the same routing policy? And when is switching worth it?
7:30 ROUTE: this slide is skipped.

<!-- Slide number: 4 -->
4
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Opening question    |    Two decisions    |    Policies
The policy choice comes before the trip
1   CHOOSE THE POLICY    before the episode
one policy for the whole episode
Scheduled demand
Policy selector
Restriction in place
SP
DTT
TECO10
Signal plan
active (example)
2   ASSIGN A PATH    at each departure
The active policy assigns its route
A vehicle departs
one route per vehicle (illustration)
This study evaluates decision 1. The three policies are used unchanged.
Source: paper, problem statement (two-level decision)

### Notes:
TIME 0:25  |  ends at 1:30  |  clicks on this slide: 1  |  7:30 route: 0:20
Two decisions, which I keep separate. Before the episode, the operator knows the scheduled demand, the restriction and the signal plan, and picks one policy.
[CLICK] Then, at each departure, that policy assigns the vehicle its route. This study evaluates the first decision only.
7:30 ROUTE (0:20): Two decisions. Before the episode, the operator picks one policy from the scheduled demand, the restriction and the signal plan. [CLICK] At each departure, that policy assigns the route. We evaluate the first decision only.

<!-- Slide number: 5 -->
5
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Opening question    |    Two decisions    |    Policies
Three routing policies
SP
DTT
TECO10
Shortest path
Dynamic travel time
Time-constrained eco-routing
Minimises distance
Minimises estimated travel time
Minimises estimated CO₂ among routes within 10% of the estimated fastest time
Uses: route lengths
Uses: travel times from the last complete 60-s interval
Uses: estimated CO₂ and travel time
One route per vehicle, assigned at departure. Colours and symbols stay the same on every slide.
Source: paper, routing policies and settings table

### Notes:
TIME 0:25  |  ends at 1:55  |  clicks on this slide: 2  |  7:30 route: 0:20
Three established policies, each with its own colour and symbol. S-P takes the shortest distance.
[CLICK] D-T-T takes the lowest estimated travel time.
[CLICK] TECO-ten takes the lowest estimated CO2 among routes within ten percent of the fastest. None is new. The question is which one to switch on.
7:30 ROUTE (0:20): Three established policies. S-P: the shortest distance. [CLICK] D-T-T: the lowest estimated travel time. [CLICK] TECO-ten: the lowest estimated CO2 within ten percent of the fastest time. None is new. The question is which one to switch on.

<!-- Slide number: 6 -->
6
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Network    |    Contexts    |    Simulations    |    Score
The simulated network
12
signalised junctions
upper site
40 km/h · 1 lane
29
legal routes from O to D
origin
destination
central site
50 km/h · 1 lane
O
D
3
candidate restriction sites, at most one active
lower site
60 km/h · 2 lanes
restriction site
background flow
signalised junction
Schematic redrawn from the paper's network figure and settings table

### Notes:
TIME 0:15  |  ends at 2:10  |  clicks on this slide: 0  |  7:30 route: SKIP
The test bed is a synthetic mesh: twelve signalised junctions, three corridors with different speeds, twenty-nine legal routes from O to D, and three possible restriction sites.
7:30 ROUTE: this slide is skipped.

<!-- Slide number: 7 -->
7
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Network    |    Contexts    |    Simulations    |    Score
The 24 traffic contexts
No restriction
Upper
Central
Lower
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
720  veh/h
1,200  veh/h
1,680  veh/h
3 demand levels   ×   4 restriction settings   ×   2 signal plans   =   24 contexts
Source: paper, experimental design. Signal plans share a 60-s cycle: balanced ≈ 26 s / 26 s green, arterial priority ≈ 36 s / 16 s

### Notes:
TIME 0:20  |  ends at 2:30  |  clicks on this slide: 2  |  7:30 route: 0:25
We vary three things. Three demand levels on the primary flow.
[CLICK] Four restriction settings.
[CLICK] And two signal plans: balanced, or priority to the arterial. That gives twenty-four traffic contexts. Remember this grid: each cell is one context.
7:30 ROUTE (0:25): Three demand levels, [CLICK] four restriction settings, [CLICK] and two signal plans: twenty-four contexts. Each is simulated with three paired seeds under every policy: four hundred and thirty-two runs, but the selector is judged on the twenty-four contexts. Remember this grid.

<!-- Slide number: 8 -->
8
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Network    |    Contexts    |    Simulations    |    Score
How the simulations were paired
24
×
6
×
3
=
432
traffic contexts
simulated settings
paired seeds
SUMO runs
The six settings simulated in every context
SP
DTT
TECO10
TECO05
TECO15
ECO
primary policy comparison
sensitivity and diagnostic only
Same context, same seed, every setting.
Differences come from the routing, not from the traffic draw.
The selector is evaluated on 24 contexts.
Seeds are averaged within a context: 432 runs are not 432 decisions.
Backup A1  ›
Source: paper, experimental design and run inventory

### Notes:
TIME 0:20  |  ends at 2:50  |  clicks on this slide: 1  |  7:30 route: SKIP
Each context is simulated under six routing settings: our three policies, plus three used only as checks.
[CLICK] Every setting meets the same three seeds. Four hundred and thirty-two runs in all, but the selector is judged on twenty-four contexts.
7:30 ROUTE: this slide is skipped.

<!-- Slide number: 9 -->
9
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Network    |    Contexts    |    Simulations    |    Score
The score combines journey time and CO₂
Measured vehicles of the primary flow, for each context and policy
Mean journey time
÷
fixed benchmark
time reference
×  ½
Normalised cost
lower is better
+
=
Mean tailpipe CO₂
÷
fixed benchmark
CO₂ reference
×  ½
Equal weights. Fixed references keep costs comparable from one context to another.
Backup A5  ›
Source: paper, cost definition

### Notes:
TIME 0:25  |  ends at 3:15  |  clicks on this slide: 1  |  7:30 route: 0:20
One score compares the policies. We take the mean journey time and the mean tailpipe CO2 of the measured vehicles.
[CLICK] Each is divided by a fixed reference, and the two are weighted equally. Lower is better, and fixed references keep costs comparable across contexts.
7:30 ROUTE (0:20): One score: the mean journey time and the mean CO2 of the measured vehicles, [CLICK] each divided by a fixed reference and weighted equally. Lower is better, and costs stay comparable across contexts.

<!-- Slide number: 10 -->
10
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Low and high demand    |    Middle demand    |    Signal timing
SP leads at low demand and DTT at high demand
No restriction
Upper
Central
Lower
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
720  veh/h
=
=
=
SP
SP
SP
SP
SP
SP
SP
SP
1,200  veh/h
1,680  veh/h
DTT
DTT
DTT
DTT
DTT
DTT
DTT
DTT
720 veh/h:  SP lowest in 8 of 8, tied with TECO10 in 3
1,680 veh/h:  DTT lowest in 8 of 8
SP and TECO10 tied: same observed cost
Dashed: SP–DTT margin within 2 standard errors, uncertain
=
Source: paper, regime map (lowest observed normalised cost per context, 3 paired seeds)

### Notes:
TIME 0:30  |  ends at 3:45  |  clicks on this slide: 2  |  7:30 route: SKIP
[CLICK] At seven-twenty, the top row, S-P has the lowest cost in all eight contexts. In three of them it ties with TECO-ten: that is the small green badge.
[CLICK] At sixteen-eighty, D-T-T is lowest in all eight. [PAUSE]
So no, I would not keep the same policy. The dashed outline marks an S-P against D-T-T margin that three seeds cannot settle.
7:30 ROUTE: this slide is skipped.

<!-- Slide number: 11 -->
11
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Low and high demand    |    Middle demand    |    Signal timing
The middle demand level has several winners
No restriction
Upper
Central
Lower
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
720  veh/h
=
=
=
SP
SP
SP
SP
SP
SP
SP
SP
1,200  veh/h
=
=
=
TECO10
SP
TECO10
SP
DTT
TECO10
DTT
SP
1,680  veh/h
DTT
DTT
DTT
DTT
DTT
DTT
DTT
DTT
At 1,200 veh/h
alone in 3
in 2
tied with TECO10 in 3
TECO10
DTT
SP
SP and TECO10 tied: same observed cost
Dashed: SP–DTT margin within 2 standard errors, uncertain
=
Backup A2  ›
Source: paper, regime map (lowest observed normalised cost per context, 3 paired seeds)

### Notes:
TIME 0:30  |  ends at 4:15  |  clicks on this slide: 1  |  7:30 route: 0:35
[CLICK] At twelve hundred, there is no single winner. TECO-ten alone is lowest in three contexts, D-T-T in two, and S-P ties with TECO-ten in three. [PAUSE]
This is the only level where TECO-ten wins alone. And look along the row: within one restriction, the winner often changes with the signal plan.
7:30 ROUTE (0:35): Here is the lowest-cost policy in every context. At seven-twenty, S-P in all eight. At sixteen-eighty, D-T-T in all eight. [CLICK] At twelve hundred, no single winner: TECO-ten alone in three, D-T-T in two, S-P tied with TECO-ten in three. [PAUSE] The preferred policy depends on the regime, and on the signal plan.

<!-- Slide number: 12 -->
12
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Low and high demand    |    Middle demand    |    Signal timing
Signal timing shifts the switch interval
Lower restriction
Balanced plan
SP → DTT switch in this interval
SP
DTT
DTT
Arterial priority
=
=
SP → DTT switch in this interval
SP
SP
DTT
720
1,200
1,680
Scheduled primary demand (veh/h)
Arterial priority moves the interval higher in 3 of 4 restriction settings.  The central restriction keeps 720 to 1,200. Intervals lie between sampled levels: the switch point is not observed.
Backup A2  ›
Source: paper, regime map and switching brackets

### Notes:
TIME 0:35  |  ends at 4:50  |  clicks on this slide: 2  |  7:30 route: 0:30
Take the lower restriction, and put its two columns on a demand axis.
[CLICK] Under the balanced plan, the switch from S-P to D-T-T falls between seven-twenty and twelve hundred.
[CLICK] Under arterial priority, it moves up, between twelve hundred and sixteen-eighty. This happens in three of the four restriction settings; the central restriction is the exception. We observe intervals, not the switch point itself.
7:30 ROUTE (0:30): For the lower restriction: [CLICK] under the balanced plan, the switch falls between seven-twenty and twelve hundred. [CLICK] Under arterial priority it moves to the upper interval, as in three of the four restriction settings. We observe intervals, not thresholds.

<!-- Slide number: 13 -->
13
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Regret    |    Held-out test    |    Gain    |    Simple rule
Regret is the cost of a missed choice
Normalised cost in one context (schematic)
Regret
selected
observed cost of the selected policy
minus the lowest observed cost in the same context
lowest observed cost
Zero when the selected policy is the lowest-cost one
Averaged over contexts: what a selection rule leaves on the table
SP
DTT
TECO10
Schematic: bar heights are illustrative, not measured values. Definition from the paper

### Notes:
TIME 0:30  |  ends at 5:20  |  clicks on this slide: 1  |  7:30 route: 0:20
A changing winner is not yet a reason to switch. We need a price.
[CLICK] Regret is the gap between the cost of the policy we selected and the lowest observed cost in that context. Zero means we chose the best. Averaged over contexts, it says what a selection rule leaves on the table. This drawing is a schematic.
7:30 ROUTE (0:20): Is switching worth it? We need a price. [CLICK] Regret: the cost of the selected policy minus the lowest observed cost in that context. Zero means we chose the best.

<!-- Slide number: 14 -->
14
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Regret    |    Held-out test    |    Gain    |    Simple rule
Testing one context at a time
No restriction
Upper
Central
Lower
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
720  veh/h
held out
1,200  veh/h
1,680  veh/h
Fit on 23 contexts   →   choose for the one held out   →   repeat for all 24
The held-out combination is new, but its demand level, restriction and signal plan each remain in training. Its three seeds stay together.
Source: paper, validation protocol (one held-out context per fold, 24 folds)

### Notes:
TIME 0:20  |  ends at 5:40  |  clicks on this slide: 1  |  7:30 route: SKIP
To test a selector fairly,
[CLICK] we hold out one context, fit on the other twenty-three, and let it choose. We repeat this twenty-four times. Its demand level, restriction and signal plan still appear in training. Keep that in mind.
7:30 ROUTE: this slide is skipped.

<!-- Slide number: 15 -->
15
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Regret    |    Held-out test    |    Gain    |    Simple rule
Switching cuts regret within the tested grid
Mean regret over the 24 held-out contexts (normalised cost units)
0.03018
Fixed DTT
the best single policy on this benchmark: its regret is the headroom available to any selector
0.03
0.02
Selector
chooses for each context without having seen it
0.01
0.00606
0
0
Fixed DTT
same policy everywhere
Selector
on held-out contexts
Hindsight
known only afterwards
Source: paper, decision-value results (held-out contexts)

### Notes:
TIME 0:35  |  ends at 6:15  |  clicks on this slide: 1  |  7:30 route: 0:35
The best single policy is fixed D-T-T. Its mean regret, zero point zero three, is all the headroom a selector can win.
[CLICK] The selector, choosing for contexts it has not seen, brings it down to zero point zero zero six. [PAUSE] Zero would be hindsight: knowing every winner in advance.
7:30 ROUTE (0:35): Each context is held out in turn, and the selector chooses without having seen it. Fixed D-T-T, the best single policy, has a mean regret of zero point zero three: all the headroom a selector can win. [CLICK] The selector: zero point zero zero six. [PAUSE] Zero would be hindsight.

<!-- Slide number: 16 -->
16
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Regret    |    Held-out test    |    Gain    |    Simple rule
What the 79.9% measures
Mean regret over the 24 held-out contexts (normalised cost units)
21 / 24
0.03018
0.03
79.9%
lowest-cost choices, counting observed ties
of the gap between fixed DTT and hindsight is closed
0.02
A share of decision headroom, in normalised cost units.
Not an 80% cut in journey time or CO₂.
0.01
0.00606
0
0
Fixed DTT
same policy everywhere
Selector
on held-out contexts
Hindsight
known only afterwards
Source: paper, decision-value results. (0.03018 − 0.00606) / 0.03018 = 79.9%

### Notes:
TIME 0:25  |  ends at 6:40  |  clicks on this slide: 1  |  7:30 route: 0:20
[CLICK] That closes seventy-nine point nine percent of the gap, with the lowest-cost choice in twenty-one of twenty-four contexts.
The three misses are contexts where TECO-ten alone is lowest. Be careful with this number: it is a share of decision headroom. It is not an eighty percent cut in time or CO2.
7:30 ROUTE (0:20): [CLICK] Seventy-nine point nine percent of the gap to hindsight is closed, with the lowest-cost choice in twenty-one of twenty-four contexts. A share of decision headroom, not a cut in time or CO2.

<!-- Slide number: 17 -->
17
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Regret    |    Held-out test    |    Gain    |    Simple rule
The difference per measured vehicle
Mean journey time
Mean tailpipe CO₂
−13.00 s
−30.71 g
−3.06%
−2.68%
Fixed DTT
425.17 s
Fixed DTT
1,145.36 g
Selector
412.17 s
Selector
1,114.64 g
Selector versus fixed DTT, simulated primary cohort. These physical differences are a separate quantity from the 79.9% headroom share.
Source: paper, decision-value results (selector versus fixed DTT, mean per vehicle of the primary flow)

### Notes:
TIME 0:25  |  ends at 7:05  |  clicks on this slide: 1  |  7:30 route: 0:20
In physical units, per measured vehicle and against fixed D-T-T: thirteen seconds less journey time,
[CLICK] and thirty-one grams less CO2. About three percent each. [PAUSE]
Real, and modest, because fixed D-T-T is already a strong choice.
7:30 ROUTE (0:20): In physical units: thirteen seconds less per vehicle, [CLICK] and thirty-one grams less CO2. About three percent each. Real, and modest: fixed D-T-T is already strong.

<!-- Slide number: 18 -->
18
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Regret    |    Held-out test    |    Gain    |    Simple rule
One fitted split for each signal plan
fitted split  960
Balanced plan
SP
DTT
fitted split  1,440
Arterial priority
SP
DTT
central restriction:
observed switch interval
720
1,200
1,680
Scheduled primary demand (veh/h)
Fitted splits, halfway between sampled levels: not observed thresholds.  Seven of the eight observed switch intervals contain their plan’s split; the central restriction under arterial priority does not.
Source: paper, rule ladder (one demand split per signal plan, fitted on the benchmark)

### Notes:
TIME 0:35  |  ends at 7:40  |  clicks on this slide: 2  |  7:30 route: 0:30
What does the selector look like? Two numbers.
[CLICK] Balanced plan: S-P below nine hundred and sixty vehicles per hour, D-T-T above.
[CLICK] Arterial priority: S-P below fourteen hundred and forty. [PAUSE]
These are fitted splits, halfway between sampled levels. They are not observed thresholds. And one case does not fit: with the central restriction under arterial priority, the observed switch is in the lower interval.
7:30 ROUTE (0:30): The selector is two numbers. [CLICK] Balanced plan: S-P below nine hundred and sixty, D-T-T above. [CLICK] Arterial priority: the split is at fourteen hundred and forty. These are fitted splits, not observed thresholds, and the central restriction is an exception.

<!-- Slide number: 19 -->
19
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Regret    |    Held-out test    |    Gain    |    Simple rule
The two splits match the tree's observed cost
Two fitted splits
Depth-3 regression tree
One fitted demand split per signal plan: 960 and 1,440 veh/h
Predicts time and CO₂ for each policy, scores them, picks the lowest predicted cost
same observed cost in
24 / 24
contexts
Mean regret
Mean regret
0.00606
0.00606
Lowest-cost choices
Lowest-cost choices
21 / 24
21 / 24
A tie in 3 contexts.  SP and TECO10 have the same observed cost there: the rule names SP, the tree names TECO10, the decision cost is identical.
SP
=
TECO10
Backup A3  ›
Source: paper, rule ladder on held-out contexts

### Notes:
TIME 0:30  |  ends at 8:10  |  clicks on this slide: 1  |  7:30 route: 0:25
Does a flexible model do better? A depth-three regression tree predicts time and CO2 for each policy and picks the lowest predicted cost.
[CLICK] Same mean regret, and the same observed cost in all twenty-four contexts. In three of them the two name different policies, S-P or TECO-ten, which tie. Inside the grid, the tree buys nothing.
7:30 ROUTE (0:25): A depth-three regression tree, which predicts time and CO2 for each policy and picks the lowest predicted cost, does no better. [CLICK] Same regret, and the same observed cost in all twenty-four contexts. Inside the grid, the tree buys nothing.

<!-- Slide number: 20 -->
20
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Demand holdout    |    High demand    |    Comparators
Testing without an entire demand level
No restriction
Upper
Central
Lower
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
Balanced
Arterial
720  veh/h
1,200  veh/h
held out
held out
held out
held out
held out
held out
held out
held out
1,680  veh/h
Fit on 720 and 1,200 veh/h (16 contexts)   →   choose at 1,680 veh/h (8 contexts)
Earlier: one new combination, every level still seen in training. Now: a demand level the selector has never seen. The next result is for the tree.
Source: paper, demand-level transfer protocol (one demand level held out per fold)

### Notes:
TIME 0:25  |  ends at 8:35  |  clicks on this slide: 1  |  7:30 route: 0:20
Now a harder test.
[CLICK] We hold out an entire demand level: all eight contexts at sixteen-eighty. The selector sees only the two lower levels. [PAUSE]
Not a new combination: a new regime. The result is for the tree.
7:30 ROUTE (0:20): Now a harder test. [CLICK] We hold out a whole demand level, sixteen-eighty, and fit on the two lower ones. A new regime, not a new combination.

<!-- Slide number: 21 -->
21
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Demand holdout    |    High demand    |    Comparators
The tree loses to fixed DTT at 1,680 veh/h
Mean regret over the 8 held-out contexts at 1,680 veh/h (normalised cost units)
Named fixed DTT
best fixed policy on the full benchmark
0
Tree selector
fitted without the 1,680 veh/h level
0.14856
Fixed policy fitted on the training folds
here TECO10
0.58020
0
0.2
0.4
0.6
DTT is lowest in all 8 held-out contexts, but the 16 training contexts point to TECO10 as their best fixed policy.  Above the highest demand it has seen, the tree repeats what it learned at 1,200 veh/h.
Source: paper, demand-level transfer (1,680 veh/h fold); fold-fitted comparator from the audited revision

### Notes:
TIME 0:45  |  ends at 9:20  |  clicks on this slide: 2  |  7:30 route: 0:40
At sixteen-eighty, D-T-T is lowest everywhere, so fixed D-T-T has zero regret.
[CLICK] The tree: zero point one five. It loses to the fixed policy. Above the highest demand it has seen, a tree repeats what it learned at twelve hundred. [PAUSE]
[CLICK] And a fixed policy chosen from the training contexts alone would be TECO-ten: zero point five eight. The training data did not point to the right policy.
7:30 ROUTE (0:40): At sixteen-eighty, fixed D-T-T has zero regret. [CLICK] The tree: zero point one five. It loses, because above the demand it has seen, a tree repeats what it learned at twelve hundred. [PAUSE] [CLICK] A fixed policy chosen from the training contexts would be TECO-ten: zero point five eight. The training data did not point to the right policy.

<!-- Slide number: 22 -->
22
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Demand holdout    |    High demand    |    Comparators
The fixed comparators answer different questions
Mean regret pooled over the three demand-level holdouts (normalised cost units)
Named fixed DTT
best fixed policy on the full benchmark
0.03018
The tree trails the best fixed policy named with hindsight
Tree selector
fitted without the held-out level
0.07649
The tree beats what could be fixed from the training folds
Fixed policy fitted inside each fold
chosen from the training folds only
0.22359
0
0.2
0.4
0.6
Neither comparator is the per-context hindsight minimum.
Backup A4  ›
Source: paper, demand-level transfer pooled over three folds (scaled demand input)

### Notes:
TIME 0:30  |  ends at 9:50  |  clicks on this slide: 2  |  7:30 route: 0:25
Over the three demand holdouts: fixed D-T-T, zero point zero three.
[CLICK] The tree: zero point zero seven six.
[CLICK] A fixed policy fitted inside each fold: zero point two two. The tree beats what you could fix from the training folds, and trails the policy that hindsight names. Two comparators, two questions.
7:30 ROUTE (0:25): Over the three holdouts: fixed D-T-T, zero point zero three. [CLICK] The tree, zero point zero seven six. [CLICK] The fold-fitted fixed policy, zero point two two. The tree beats one comparator and trails the other.

<!-- Slide number: 23 -->
23
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
What transfers    |    Operating range    |    Take-away
What can transfer to another network
Reusable procedure
Re-estimate on each network
1
Define the traffic contexts
Switch intervals
2
Score each policy on time and CO₂
Fitted split points (960 and 1,440 veh/h here)
3
Measure regret against a strong fixed policy
Size of the gains
4
Test held-out contexts and held-out regimes
Scope:  one synthetic network  ·  three demand levels  ·  one primary OD  ·  three seeds
Backup A6  ›
Source: paper, discussion and limitations

### Notes:
TIME 0:20  |  ends at 10:10  |  clicks on this slide: 1  |  7:30 route: 0:20
What transfers to another network? The procedure.
[CLICK] The switch intervals, the fitted splits and the gains must be estimated again. Our scope: one synthetic network, three demand levels, one O-D, three seeds.
7:30 ROUTE (0:20): The procedure transfers. [CLICK] The intervals, the splits and the gains do not. Our scope: one synthetic network, three demand levels, one O-D, three seeds.

<!-- Slide number: 24 -->
24
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
What transfers    |    Operating range    |    Take-away
A selector needs a tested operating range
Fixed reference policy: available at every demand level
Selector
tested
tested
tested
outside the tested range
fall back to the fixed reference
outside the tested range
fall back to the fixed reference
not sampled
not sampled
720
1,200
1,680
Scheduled primary demand (veh/h)
Tested at three demand levels only.  Between and beyond them, the selector is unvalidated. The fallback is a practical implication to test, not a tested intervention.
Practical implication drawn from the transfer results. The fallback was not simulated in this study

### Notes:
TIME 0:25  |  ends at 10:35  |  clicks on this slide: 1  |  7:30 route: SKIP
The practical reading: a selector comes with a tested range. Here, three demand levels.
[CLICK] Between them and beyond them, nothing was tested. Falling back to a fixed reference outside the range is the cautious option, and it remains to be validated.
7:30 ROUTE: this slide is skipped.

<!-- Slide number: 25 -->
25
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
What transfers    |    Operating range    |    Take-away
The value of switching depends on the regime
720  veh/h
SP
1,680  veh/h
DTT
O
D
On the tested grid, two fitted split points capture most of the value of switching.
Test the next regime before trusting a selector there.
Thank you for your attention
Questions welcome  ·  backup slides A1 to A6
One synthetic network  ·  three demand levels  ·  one primary OD  ·  three seeds

### Notes:
TIME 0:25  |  ends at 11:00  |  clicks on this slide: 0  |  7:30 route: 0:20
So: from seven-twenty to sixteen-eighty vehicles per hour, I would not keep the same policy.
On the tested grid, two fitted splits capture most of the value of switching. The tree's high-demand holdout shows why we test the next regime before trusting a selector there.
Thank you.
7:30 ROUTE (0:20): On the tested grid, two fitted splits capture most of the value of switching. The high-demand holdout shows why we test the next regime before trusting a selector there. Thank you.

<!-- Slide number: 26 -->
26
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Backup    A1    |    A2    |    A3    |    A4    |    A5    |    A6
A1  ·  Design and fair comparison
“Is the comparison between the policies fair?”
Identical conditions
Paired seeds
Policy objectives
Same network, demand, signal plan, fleet and catalogue of 29 legal routes for every policy
Every setting meets the same 3 seeds in each context. All 432 runs are kept: none missing, discarded or rerun
SP: distance. DTT: estimated travel time. TECO10: estimated CO₂ among routes within 1.10 × the fastest estimated time
Observation timing
Pre-trip assumptions
Routing behaviour
Estimated travel times come from the last complete 60-s interval. 600-s warm-up; primary demand generated until 2,400 s and followed to arrival
Demand is scheduled, the restriction is announced and the signal plan is known before the episode
One route assigned at departure, no en-route rerouting, full compliance
‹  Back to slide 8
Source: paper, benchmark design and settings table

### Notes:
BACKUP A1  |  show only if asked  |  return to slide 8
LIKELY QUESTION: Is the comparison between the policies fair?
ANSWER (20 to 30 seconds): What we measured: every policy runs on the same network, demand, signal plan, fleet and catalogue of twenty-nine legal routes, and meets the same three seeds in each context. Routes are assigned once, at departure, and nobody reroutes on the way. D-T-T and TECO-ten use travel times from the last complete sixty-second interval. What it supports: differences between policies come from the routing objective. What remains open: en-route rerouting and partial compliance, which we did not simulate.

<!-- Slide number: 27 -->
27
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Backup    A1    |    A2    |    A3    |    A4    |    A5    |    A6
A2  ·  Regime map and uncertainty
“How sure are you about where the preference switches?”
Observed SP → DTT switch intervals
None
Upper
Central
Lower
Bal.
Art.
Bal.
Art.
Bal.
Art.
Bal.
Art.
None
Bal.
=
=
=
Art.
720
Upper
Bal.
=
=
=
1,200
Art.
Central
Bal.
1,680
Art.
Lower
Bal.
SP
DTT
TECO10
lowest observed cost
Art.
SP and TECO10 tied (6 contexts, all under arterial priority)
=
uncertain end
720
1,200
1,680
SP–DTT margin within 2 standard errors (2 contexts)
8 intervals, each 480 veh/h wide. 6 are resolved at both ends; the 2 for the central restriction have one uncertain end.
‹  Back to slide 12
Source: paper, regime map and switching brackets. Margin rule is descriptive: |SP–DTT margin| > 2 SE over 3 paired seeds

### Notes:
BACKUP A2  |  show only if asked  |  return to slide 12
LIKELY QUESTION: How sure are you about where the preference switches?
ANSWER (20 to 30 seconds): What we measured: eight switching brackets, one per restriction and signal plan, each four hundred and eighty vehicles per hour wide because we sampled three levels. With a descriptive rule, an S-P against D-T-T margin larger than two standard errors, six of the eight are resolved at both ends. Six contexts are exact ties between S-P and TECO-ten, all under arterial priority. What it supports: the direction of the shift under arterial priority. What remains open: the two brackets for the central restriction, and the exact switch point, which needs finer demand levels.

<!-- Slide number: 28 -->
28
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Backup    A1    |    A2    |    A3    |    A4    |    A5    |    A6
A3  ·  Why a tree at all?
“If two thresholds are enough, why fit a tree?”

| Rule | Mean regret | Lowest-cost choices | Headroom closed |
| --- | --- | --- | --- |
| Best fixed policy (DTT) | 0.03018 | 10 / 24 | — |
| One demand threshold | 0.01878 | 18 / 24 | 37.8% |
| Depth-1 tree | 0.01417 | 17 / 24 | 53.1% |
| One split per signal plan | 0.00606 | 21 / 24 | 79.9% |
| Depth-3 tree | 0.00606 | 21 / 24 | 79.9% |
| Hindsight (not deployable) | 0 | 24 / 24 | 100% |

Capacity check
Beyond one split per signal plan, extra depth adds nothing on this grid
Three misses of the two-split rule
The contexts where TECO10 alone is lowest
432 runs, 24 instances
Seeds are averaged within a context, and each context is held out in turn
Prediction versus decision
Mean absolute errors of 44.6 s and 82.4 g, yet the ranking of policies is right in 21 contexts
‹  Back to slide 19
Source: paper, rule ladder table (all rules evaluated on held-out contexts)

### Notes:
BACKUP A3  |  show only if asked  |  return to slide 19
LIKELY QUESTION: If two thresholds are enough, why fit a tree?
ANSWER (20 to 30 seconds): The tree is a check, not the proposal. We built a ladder of rules under the same held-out protocol. One demand threshold closes thirty-eight percent of the headroom, a depth-one tree fifty-three, one split per signal plan eighty, and the depth-three tree also eighty. So extra capacity adds nothing here. The two-split rule misses three contexts, those where TECO-ten alone is lowest. And although there are four hundred and thirty-two runs, the learner sees twenty-four instances, because seeds are averaged within a context.

<!-- Slide number: 29 -->
29
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Backup    A1    |    A2    |    A3    |    A4    |    A5    |    A6
A4  ·  What fails on transfer?
“What exactly goes wrong when a demand level is missing?”

| Held-out demand level | Named fixed DTT | Tree selector | Fixed policy fitted in the fold |
| --- | --- | --- | --- |
| 720 veh/h | 0.03422 | 0.02456 | 0.03422 * |
| 1,200 veh/h | 0.05633 | 0.05633 | 0.05633 * |
| 1,680 veh/h | 0 | 0.14856 | 0.58020 (TECO10) |
| Pooled | 0.03018 | 0.07649 | 0.22359 |

At 1,680 veh/h
The tree picks TECO10 in half of the held-out contexts: above the highest demand seen, it repeats its 1,200 veh/h leaf
Unit sensitivity
With demand in veh/h instead of the scaled input, the 1,200 fold falls on the other side of a numerical split: pooled tree regret 0.15059 instead of 0.07649
How it is reported
Mean regret in normalised cost units, scaled demand input. * Implied by the pooled value: in these two folds the fold-fitted fixed policy coincides with DTT.
As a sensitivity. The input units were not chosen after seeing test results
‹  Back to slide 22
Source: paper, demand-level transfer; fold-fitted comparator and unit sensitivity from the audited revision

### Notes:
BACKUP A4  |  show only if asked  |  return to slide 22
LIKELY QUESTION: What exactly goes wrong when a demand level is missing?
ANSWER (20 to 30 seconds): Fold by fold: with seven-twenty held out, the tree is slightly better than fixed D-T-T. With twelve hundred held out, they are equal. With sixteen-eighty held out, the tree picks TECO-ten in half of the contexts and reaches zero point one four nine. One sensitivity to report: with demand expressed in vehicles per hour instead of the scaled input, the twelve-hundred fold falls on the other side of a numerical split and the pooled regret becomes zero point one five one. We report it as a sensitivity. We did not choose the units after seeing test results.

<!-- Slide number: 30 -->
30
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Backup    A1    |    A2    |    A3    |    A4    |    A5    |    A6
A5  ·  Do time and CO₂ really conflict?
“Do journey time and CO₂ really pull in different directions here?”
Cost  =  ½ × mean journey time ÷ 542.844 s   +   ½ × mean tailpipe CO₂ ÷ 1,263.515 g
References are benchmark-wide means, fixed for every context and policy
Weight sensitivity
Why weights matter little
Limits of the emissions estimate
Time weight moved from 0 to 1: 78.1% to 81.7% of the headroom is closed, and no selector decision changes
Within a context, journey time and CO₂ rank the policies almost identically. Adding stop time as a third criterion changes the preferred policy in 2 of 24 contexts
Average error is acceptable (WAPE 14.71%, bias −0.32%), but the lowest-estimated route was the best observed in only 3 of 8 route panels. Pure eco-routing matched SP in 21 of 24 contexts and stays outside the portfolio
‹  Back to slide 9
Source: paper, cost definition, weight sensitivity and eco-routing diagnostic

### Notes:
BACKUP A5  |  show only if asked  |  return to slide 9
LIKELY QUESTION: Do journey time and CO₂ really pull in different directions here?
ANSWER (20 to 30 seconds): Mostly they do not. Within a context the two criteria rank the policies almost identically, so the equal weighting is not what drives the result. Moving the time weight from zero to one keeps the headroom closed between seventy-eight and eighty-two percent and changes no selector decision. A caution on emissions: the estimate used for routing has an acceptable average error, but it orders routes poorly. That is why pure eco-routing stays outside the portfolio. [If asked for the correlation: about 0.96 within contexts in the audited revision; confirm in the final paper before quoting it.]

<!-- Slide number: 31 -->
31
Introduction
Benchmark
Regimes
Decision value
Transfer limits
Conclusion
Backup    A1    |    A2    |    A3    |    A4    |    A5    |    A6
A6  ·  How far does this generalise?
“Would these results hold on a real network?”
What this benchmark is
What validation elsewhere requires
One synthetic 3 × 4 signalised mesh, one primary OD
Three demand levels 480 veh/h apart, three paired seeds
Homogeneous fleet (HBEFA3, petrol Euro 4 passenger car)
Routing at departure, full compliance, announced restriction
Headline values: measured vehicles of the primary flow only
A calibrated network with its own traffic contexts
The same procedure: score, regret, held-out contexts and regimes
Re-estimated switch intervals, split points and gains
A finer demand grid: two intermediate levels cost 144 extra simulations here
A declared operating range, with the fallback tested outside it
No claim is made about a city-wide or real-world improvement
‹  Back to slide 23
Source: paper, limitations and boundary-resolution estimate

### Notes:
BACKUP A6  |  show only if asked  |  return to slide 23
LIKELY QUESTION: Would these results hold on a real network?
ANSWER (20 to 30 seconds): The numbers do not generalise. The procedure does. This is one synthetic mesh with one primary O-D, three demand levels, three seeds, a homogeneous fleet, routing at departure and full compliance. All headline values concern the measured vehicles of the primary flow. To use this elsewhere, one would run the same steps on a calibrated network and re-estimate the intervals, the split points and the gains. A finer demand grid is the first addition: two intermediate levels would cost one hundred and forty-four extra simulations here. We make no claim about a real city.
