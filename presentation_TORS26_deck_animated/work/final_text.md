<!-- Slide number: 1 -->
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\imgs\img_title.jpg](hero)
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\ov_left.png](overlay)
IC TORS'26
Context-Dependent Selection of Urban Routing Policies
Regime effects, decision value and generalisation limits
Mohamed Yessine Naifar1, 2    Ahmed Frikha1    Nadir Farhi2
1 OLID Laboratory, ISGIS, University of Sfax, Tunisia
2 COSYS-GRETTIA, Université Gustave Eiffel, France

### Notes:
TIME 0:31  |  ends at 0:31  |  clicks: 0  |  pauses: 0  (builds by itself)
Good morning. I am Yessine Naifar, from the University of Sfax and Université Gustave Eiffel, and this is joint work with Ahmed Frikha and Nadir Farhi. The talk is about a choice that route guidance usually takes for granted: which routing policy to run. Let me put you in the operator's seat.
[IF ASKED] Names and affiliations are spelled as on the cover. The project files use several spellings of the first author's name (Yessine/Yassine, Naifar/Neifar): confirm the official spelling before the talk.

<!-- Slide number: 2 -->
THE OPERATOR'S QUESTION
Which routing policy should this network run?
Before each traffic episode, you switch on one policy for the primary flow from O to D.
Shortest path
minimum static route length
SP
upper corridor  40 km/h · 1 lane
Dynamic travel time
minimum travel time on the last completed 60 s interval
central corridor  50 km/h · 1 lane
O
D
DTT
lower corridor  60 km/h · 2 lanes
Time-constrained eco-routing
minimum estimated CO₂ among routes within 10 % of the fastest estimated time
TECO10
dashed: north–south cross traffic   ·   pink: candidate restriction sites
12
signalised junctions
29
legal O→D paths
3
restriction sites, at most one active
One route per vehicle, at departure; no rerouting.
Source: manuscript §4.1, §4.2, Table 1, Table 2, Fig. 1.
2

### Notes:
TIME 0:48  |  ends at 1:19  |  clicks: 1  |  pauses: 0
You operate this network: twelve signalised junctions, and traffic from O to D over three corridors with different speeds and lane counts. Dashed lines are cross traffic; the pink marks are possible restriction sites.
[CLICK] Before each episode, you switch on one of three established policies. S-P takes the shortest path. D-T-T takes the lowest recent travel time. TECO-ten takes the lowest estimated CO2 among routes within ten percent of the fastest. Each vehicle gets one route, at departure. So which one would you pick?
SOURCE: manuscript §4.1, §4.2, Table 1, Table 2, Fig. 1.

<!-- Slide number: 3 -->
A FIRST SURPRISE
Change only the green split, and the best policy flips
O
D
1,200 veh/h on the primary flow  ·  lower corridor restricted  ·  lowest observed cost over 3 paired seeds
1,200 veh/h · lower corridor restricted
Balanced plan
Arterial priority
60 s signal cycle
60 s signal cycle
east–west 26 s
north–south 26 s
east–west 36 s
north–south 16 s
Lowest observed cost
Lowest observed cost
DTT
SP
SP − DTT = +0.42 cost units
SP − DTT = −0.10 cost units
TECO10 ties SP exactly here: same routes, same cost
Which policy do you switch on, and what is switching worth?
Source: manuscript Table 3 (margins +0.4196 ± 0.0334 and −0.0954 ± 0.0129 SE), Fig. 3b; SP = TECO10 in context D016 (archived runs). Cost units: slide 7.
3

### Notes:
TIME 0:46  |  ends at 2:05  |  clicks: 2  |  pauses: 1
Here is one situation from our benchmark: twelve hundred vehicles per hour, with the lower corridor restricted. Under the balanced plan, D-T-T has the lowest cost.
[CLICK] Now change only the green split: thirty-six seconds east–west, sixteen for the cross streets. Same demand, same restriction, and now S-P has the lowest cost, tied exactly with TECO-ten, which picks the same routes. [PAUSE]
[CLICK] So which policy do you switch on, and what is switching worth?
[IF ASKED] Both margins exceed two standard errors over the paired seeds: m = cost(SP) − cost(DTT) = +0.4196 (SE 0.0334) balanced, −0.0954 (SE 0.0129) arterial. In this arterial context (D016) TECO10 assigns the same routes as SP: identical cost in every seed.
SOURCE: Table 3; archived runs for the tie.

<!-- Slide number: 4 -->
THE DECISION
The selector picks a policy; the policy picks routes
Only Level 1 is evaluated here. The three policies are used unchanged.
KNOWN BEFORE THE EPISODE
LEVEL 1
LEVEL 2
Policy selector
Active policy
scheduled demand
planned restriction
signal plan
chooses one policy for the whole episode
assigns each vehicle one of the 29 legal paths, at departure
SP
DTT
TECO10
No realised travel time, queue or emission
Algorithm selection in the sense of Rice (1976): the object selected is a policy, not a route.
Source: manuscript §1, §3.1. Rice, J.R. (1976) The algorithm selection problem, Advances in Computers 15, 65–118, doi:10.1016/S0065-2458(08)60520-3.
4

### Notes:
TIME 0:39  |  ends at 2:44  |  clicks: 2  |  pauses: 0
These pills are the portfolio the selector chooses from. It sees only what is known before the episode: scheduled demand, planned restriction and signal plan.
[CLICK] Level one: from that information, the selector chooses one policy for the whole episode.
[CLICK] Level two: that policy assigns each vehicle its route. We evaluate level one only; the policies themselves are unchanged. In Rice's terms, this is algorithm selection.
SOURCE: manuscript §1, §3.1; Rice (1976), doi:10.1016/S0065-2458(08)60520-3.

<!-- Slide number: 5 -->
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\imgs\img_control.jpg](agimg)
THREE QUESTIONS
What this talk answers
01
Where does the preferred policy change?
02
What is adapting worth?
03
Does it hold on contexts never seen?
Measured on 432 completed SUMO simulations, with decision regret rather than prediction error.
5

### Notes:
TIME 0:21  |  ends at 3:05  |  clicks: 0  |  pauses: 0  (builds by itself)
Three questions follow. Where does the preferred policy change? What is adapting worth? And does it hold on contexts the selector has never seen? We answer them with decision regret, not prediction error.

<!-- Slide number: 6 -->
THE BENCHMARK
24 traffic contexts, 432 paired SUMO runs
A full factorial on one fixed network. Each context is one decision instance.
3
demand levels
720 · 1,200 · 1,680 veh/h
4
restriction settings
none · upper · central · lower
2
signal plans
balanced 26/26 s · arterial 36/16 s
24
contexts
on one 3 × 4 signalised mesh
×
×
=
EVERY CONTEXT
6 routing settings × 3 paired seeds
= 432  runs, all completed
SP
DTT
TECO10
Decision portfolio
Checks only: TECO05 · TECO15 · ECO
Paired: one seed gives the same demand under every policy.
The unit of decision is the context: 24 instances, not 432.
Source: manuscript §5.1, §5.2, Tables 1–2. SUMO: Lopez et al. (2018), ITSC, doi:10.1109/ITSC.2018.8569938.
6

### Notes:
TIME 0:40  |  ends at 3:45  |  clicks: 1  |  pauses: 0  (builds by itself)
The benchmark crosses three demand levels, four restriction settings and two signal plans: twenty-four traffic contexts.
[CLICK] Each context runs in SUMO under six routing settings with three paired seeds: four hundred and thirty-two runs, all completed. Three settings form the decision portfolio; the others are checks. Paired means one seed gives the same demand to every policy. The unit of decision is the context: twenty-four instances.
[IF ASKED] A margin counts as resolved when its mean exceeds two standard errors over three seeds: descriptive, not a significance test. 22 of 24 margins are resolved. Seed-block hold-out keeps 60.8, 67.7 and 90.2 % of the headroom.
SOURCE: manuscript §5.1, §5.2.

<!-- Slide number: 7 -->
THE SCORE
One cost for time and CO₂; regret prices a choice
Lower is better. Fixed references keep costs comparable from one context to another.
cost  =  ½ × journey time ÷ 542.844 s   +   ½ × tailpipe CO₂ ÷ 1,263.515 g
means per measured vehicle of the primary flow; references = benchmark means over all contexts and portfolio policies, fixed for every context
Worked example · mean over the 24 contexts
journey time
CO₂ per vehicle
cost
Fixed DTT in every context
425.17 s
1,145.36 g
0.392 + 0.453 = 0.845
Best policy in each context (hindsight)
409.25 s
1,106.12 g
0.377 + 0.438 = 0.815
Regret of fixed DTT  =  0.845 − 0.815  =  0.030
In each context: cost of the chosen policy minus the lowest observed cost. Zero means the best choice.
Source: manuscript Eq. (1), §4.3, §6.4. Costs computed here from the reported means; the paper gives 0.03018 for the mean regret of fixed DTT.
7

### Notes:
TIME 0:44  |  ends at 4:29  |  clicks: 3  |  pauses: 0
One score compares the policies: journey time and tailpipe CO2, each divided by a fixed benchmark mean and weighted one half. Lower is better.
[CLICK] Fixed D-T-T: four hundred and twenty-five seconds and eleven hundred and forty-five grams per vehicle, a cost of zero point eight four five.
[CLICK] The best policy in every context, in hindsight, gives zero point eight one five.
[CLICK] The gap, zero point zero three, is the regret of fixed D-T-T.
[IF ASKED] Why this cost: backup A1. Check: 0.5 × 425.17/542.844 + 0.5 × 1145.36/1263.515 = 0.84486; hindsight 0.81467; difference 0.03019 against 0.03018 in the paper.

<!-- Slide number: 8 -->
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\imgs\img_grid.jpg](divimg)
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\ov_soft.png](overlay)
01
Where does the preferred policy change?
Regimes of demand and signal timing
8

### Notes:
TIME 0:07  |  ends at 4:36  |  clicks: 0  |  pauses: 0  (builds by itself)
First question: where does the preferred policy change?

<!-- Slide number: 9 -->
01 · WHERE THE PREFERENCE CHANGES
SP wins low, DTT wins high, the middle is mixed
Policy with the lowest observed cost in each of the 24 contexts (mean over 3 paired seeds)
no restriction
upper
central
lower
balanced
arterial
balanced
arterial
balanced
arterial
balanced
arterial
SP
SP
= TECO10
SP
SP
= TECO10
SP
SP
SP
SP
= TECO10
720
veh/h
SP 8 of 8 (3 ties)
TECO10
SP
= TECO10
TECO10
SP
= TECO10
DTT
TECO10
DTT
SP
= TECO10
TECO10 3
DTT 2
SP = TECO10 3
1,200
veh/h
DTT
DTT
DTT
DTT
DTT
DTT
DTT
DTT
1,680
veh/h
DTT 8 of 8
margin SP − DTT within 2 standard errors (not resolved)
exact tie SP = TECO10 (6 contexts, all arterial)
All three policies win somewhere: the portfolio is complementary.
Source: manuscript Fig. 3b, §6.2, Table 3. Dashed: balanced central at 720 veh/h (−0.0195 ± 0.0220) and arterial central at 1,200 veh/h (+0.0488 ± 0.0423). Ties: archived runs.
9

### Notes:
TIME 0:49  |  ends at 5:25  |  clicks: 3  |  pauses: 1
This is the lowest-cost policy in each of the twenty-four contexts.
[CLICK] At seven-twenty, S-P wins all eight, three of them tied exactly with TECO-ten.
[CLICK] At sixteen-eighty, D-T-T wins all eight. [PAUSE]
[CLICK] At twelve hundred the answer splits: TECO-ten alone in three contexts, D-T-T in two, and S-P tied with TECO-ten in three. The dashed cells are a different thing: there, the S-P versus D-T-T margin is within two standard errors. So where exactly is the switch?
[IF ASKED] Exact SP = TECO10 ties (same routes, same cost in every seed): D002, D004, D008 at 720 veh/h and D010, D012, D016 at 1,200 veh/h, all under arterial priority. Unresolved SP–DTT margins (dashed): balanced central at 720 (−0.0195 ± 0.0220) and arterial central at 1,200 (+0.0488 ± 0.0423). Intervals: backup A2.

<!-- Slide number: 10 -->
01 · WHERE THE PREFERENCE CHANGES
Arterial priority pushes the switch to higher demand
Interval where SP − DTT changes sign, per restriction and plan. Only 720, 1,200 and 1,680 veh/h were tested.
Balanced plan  26 s / 26 s
Arterial priority  36 s / 16 s
SP → DTT
SP → DTT
no restriction
no restriction
SP → DTT
SP → DTT
upper
upper
SP → DTT
SP → DTT
central
central
SP → DTT
SP → DTT
lower
lower
720
1,200
1,680
720
1,200
1,680
Mean margin SP − DTT at 1,200 veh/h:   +0.52 balanced   ·   −0.08 arterial
Under arterial priority, the observed switch moves to the next demand interval in three of four restriction settings. Dashed: one end of the interval within 2 standard errors.
Source: manuscript Table 3, Fig. 3a, §6.2 (mean margins +0.5209 balanced vs −0.0763 arterial).
10

### Notes:
TIME 0:45  |  ends at 6:10  |  clicks: 3  |  pauses: 0
For each restriction and plan, here is where S-P hands over to D-T-T. With three tested levels, we see intervals, not thresholds.
[CLICK] Under the balanced plan, between seven-twenty and twelve hundred, in all four settings.
[CLICK] Under arterial priority, the observed switch moves to the next demand interval, twelve hundred to sixteen-eighty, in three of four settings.
[CLICK] The exception is the central restriction, whose interval rests on a margin the seeds do not agree on.
[IF ASKED] 480 veh/h is the spacing of the original grid (720, 1,200, 1,680), not a measured shift: the observations only place the switch inside an interval. Mean margin SP − DTT at 1,200 veh/h: +0.52 balanced, −0.08 arterial.
SOURCE: Table 3, Fig. 3a, §6.2.

<!-- Slide number: 11 -->
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\imgs\img_queue.jpg](qimg)
01 · WHY IT FLIPS
Congestion erodes SP's distance advantage
Journey time SP minus DTT, mean over the 8 contexts of each demand level (s per vehicle). Positive = SP slower.
720 veh/h
−17.9 s  SP faster
1,200 veh/h
+102.8 s
441.2 s waiting to enter
1,680 veh/h
+554.9 s
0
in-network time
waiting to enter the network
Route length
SP is 250–288 m shorter at every level (≈ 8 %)
Speed, 720 → 1,680 veh/h
SP 37.8 → 18.3 km/h (−52 %)
DTT 38.4 → 23.8 km/h (−38 %)
Waiting to enter, 1,680
SP 447.5 s  ·  DTT 6.3 s
Decomposition, not causal proof. Source: manuscript Table 5, §6.1, §6.6 (84.8 + 18.1 rounds to 102.9; Table 5 prints 102.8).
11

### Notes:
TIME 0:39  |  ends at 6:49  |  clicks: 2  |  pauses: 0
Why does it flip? S-P's route is about two hundred and seventy metres shorter at every level; what changes is the price of using it. At seven-twenty, S-P is eighteen seconds faster.
[CLICK] At twelve hundred, it is a hundred and three seconds slower.
[CLICK] At sixteen-eighty, five hundred and fifty-five seconds slower, mostly waiting to enter the network. That is a decomposition, not a causal proof.
SOURCE: Table 5 (Δdistance −250.3 / −288.0 / −277.2 m; Δjourney −17.9 / +102.8 / +554.9 s; Δinsertion 0.0 / +18.1 / +441.2 s); §6.6 speeds; §6.1 insertion delay 447.5 s vs 6.3 s.

<!-- Slide number: 12 -->
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\imgs\img_grid.jpg](divimg)
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\ov_soft.png](overlay)
02
What is adapting worth?
Decision regret against the best fixed policy and against hindsight
12

### Notes:
TIME 0:06  |  ends at 6:55  |  clicks: 0  |  pauses: 0  (builds by itself)
Second question: what is adapting worth?

<!-- Slide number: 13 -->
Protocol 1 · one context out
02 · WHAT ADAPTING IS WORTH
Each context is chosen for without being seen
Leave-one-context-out: fit on 23 contexts, choose for the 24th, repeat for all 24 (the 3 seeds of a context always move together)
no restriction
upper
central
lower
balanced
arterial
balanced
arterial
balanced
arterial
balanced
arterial
D001
D002
D003
D004
D005
D006
D007
D008
fit
23 contexts
720
veh/h
?
D009
D009
D010
D011
D012
D013
D014
D015
D016
test
1 context, not seen in fitting
1,200
veh/h
D017
D018
D019
D020
D021
D022
D023
D024
1,680
veh/h
Repeated 24 times: each context is the test once. Its demand level, restriction and plan still appear in training.
Source: manuscript §4.4, §4.6, Table 6 (leave-one-context-out, 24 folds).
18

### Notes:
TIME 0:30  |  ends at 7:25  |  clicks: 1  |  pauses: 0
First, how we test a selector. We fit it on twenty-three contexts,
[CLICK] and let it choose for the twenty-fourth, which it has not seen. We repeat this for every context: twenty-four folds. The test context is a new combination, but its demand level, restriction and plan all appear in training.
[IF ASKED] Everything the selector uses is refitted inside each fold; the three seeds of a context are always held out together. Leakage: backup A3.

<!-- Slide number: 14 -->
02 · WHAT ADAPTING IS WORTH
Picking the right fixed policy matters most
Mean decision regret over the 24 contexts (cost units). Zero = the lowest-cost policy in every context.
Fixed SP
0.318
Fixed TECO10
0.208
0.288
between the worst and the best fixed policy
= 9.5 × the whole headroom an adaptive selector competes for (0.030)
Fixed DTT
0.030
Tree selector
0.006
Hindsight
0
zoom ×10
Selector: depth-3 regression tree, leave-one-context-out (24 folds). Source: manuscript §6.4, Table 6. 0.31825 − 0.03018 = 0.28807 = 9.5 × 0.03018.
13

### Notes:
TIME 0:38  |  ends at 8:03  |  clicks: 2  |  pauses: 0  (builds by itself)
Start with fixed policies. Fixed S-P leaves a mean regret of zero point three two, TECO-ten zero point two one, D-T-T zero point zero three.
[CLICK] The gap between the worst and the best fixed choice is nine and a half times the whole headroom that adaptation competes for.
[CLICK] The tree selector leaves zero point zero zero six. Let me zoom in.
SOURCE: §6.4: fixed DTT 0.03018, fixed TECO10 0.20757, fixed SP 0.31825; best–worst 0.28807 = 9.5 × 0.03018.

<!-- Slide number: 15 -->
02 · WHAT ADAPTING IS WORTH
Adapting avoids 79.9 % of fixed DTT's regret
Same quantity, axis zoomed ×10. Leave-one-context-out: each context is chosen for without being seen.
axis ×10
79.9 %
of fixed DTT's regret avoided
(0.03018 − 0.00606) / 0.03018
Fixed DTT
0.03018
Tree selector
0.00606
Hindsight
0
21 of 24  lowest-cost choices
0.02412 avoided
Regret by demand level: fixed DTT → tree
720 veh/h
0.034 → 0
1,200 veh/h
0.056 → 0.018
1,680 veh/h
0 → 0
A share of decision headroom, not a 79.9 % cut in time or CO₂.
Source: manuscript §6.4, Eq. (2), Table 6, Fig. 4b. The denominator 0.03018 is fixed DTT's mean regret, i.e. the whole decision headroom.
14

### Notes:
TIME 0:42  |  ends at 8:45  |  clicks: 2  |  pauses: 1
Same three bars, with the axis ten times larger.
[CLICK] The tree avoids seventy-nine point nine percent of fixed D-T-T's regret, and picks a lowest-cost policy in twenty-one of twenty-four contexts. [PAUSE] This is a share of the decision gap, not a cut in time or CO2.
[CLICK] And it is concentrated: all of it at seven-twenty, about two thirds at twelve hundred, nothing to win at sixteen-eighty.
[IF ASKED] (0.03018 − 0.00606) / 0.03018 = 79.9 %: the share of fixed DTT's regret that switching avoids. Per level, fixed DTT → tree: 0.03422 → 0, 0.05633 → 0.01818, 0 → 0.

<!-- Slide number: 16 -->
02 · WHAT ADAPTING IS WORTH
Per vehicle: 13.00 s and 30.71 g of CO₂ less than fixed DTT
Tree selector versus fixed DTT, measured vehicles of the primary flow, mean over the 24 held-out contexts
Mean journey time
Mean tailpipe CO₂
−13.00 s   −3.06 %
−30.71 g   −2.68 %
fixed DTT 425.17 s  →  tree 412.17 s
fixed DTT 1,145.36 g  →  tree 1,114.64 g
hindsight choice (lowest combined cost): 409.25 s, 15.92 s below fixed DTT
hindsight choice (lowest combined cost): 1,106.12 g, 39.24 g below fixed DTT
Real but modest: fixed DTT is already a strong choice. Two separate physical gains; the 79.9 % is a share of decision regret. Hindsight minimises the combined cost, not time or CO₂ alone.
Source: manuscript §6.4 (412.17 s and 1,114.64 g vs 425.17 s and 1,145.36 g; hindsight 409.25 s and 1,106.12 g).
15

### Notes:
TIME 0:29  |  ends at 9:14  |  clicks: 1  |  pauses: 0  (builds by itself)
In physical units, per measured vehicle and against fixed D-T-T: thirteen seconds less journey time, about three percent.
[CLICK] And thirty point seven grams less tailpipe CO2, under three percent. The hindsight choice, which minimises the combined cost, would gain sixteen seconds and thirty-nine grams. Real, but modest.
[IF ASKED] 412.17 s and 1,114.64 g against 425.17 s and 1,145.36 g: −13.00 s (−3.06 %) and −30.71 g (−2.68 %). The hindsight reference (409.25 s, 1,106.12 g) is the lowest combined cost in each context, not the lowest time or the lowest CO2 separately.

<!-- Slide number: 17 -->
02 · WHAT ADAPTING IS WORTH
One demand threshold per signal plan matches the tree
Rule R2: one demand threshold per signal plan. SP up to and including the threshold, DTT above.
Mean regret, leave-one-context-out
960 veh/h
SP
DTT
Balanced plan
Fixed DTT
0.0302
One threshold, both plans
0.0188 · 37.8 %
1,440 veh/h
SP
DTT
Arterial priority
Tree, depth 1
0.0142 · 53.1 %
One per signal plan (R2)
0.0061 · 79.9 %
720
1,200
1,680
tested levels (veh/h)  ·  fitted rule parameters, not observed switch points
Tree, depth 3
0.0061 · 79.9 %
R2 and the depth-3 tree: same mean regret (0.00606), same maximum (0.11545), lowest cost in the same 21 of 24 contexts.
In all 24 folds the tree splits at 1,440 veh/h, then on the signal plan, then at 960 veh/h: the value comes from the regime structure, not from model capacity.
Source: manuscript Table 6, §4.5, §6.7. Elmachtoub & Grigas (2022), Management Science 68(1), doi:10.1287/mnsc.2020.3922, on prediction versus decision quality.
16

### Notes:
TIME 0:47  |  ends at 10:01  |  clicks: 2  |  pauses: 0
Do we need a learned model? Rule R-two uses one demand threshold per signal plan: S-P up to nine-sixty under balanced timing, up to fourteen-forty under arterial priority, and D-T-T above.
[CLICK] Under the same held-out test, one shared threshold helps, a depth-one tree helps more, and R-two matches the depth-three tree.
[CLICK] Same mean regret, zero point zero zero six, and a lowest-cost choice in the same twenty-one contexts. The value comes from the regime structure, not from model capacity.
[IF ASKED] Two thresholds in total: 960 veh/h under the balanced plan and 1,440 veh/h under arterial priority; SP at or below the threshold, DTT above. R2 and the tree reach the same observed cost in all 24 contexts; in three tied contexts (D010, D012, D016) R2 names SP and the tree names TECO10, at the same cost. Both miss D009, D011 and D014, where TECO10 alone is best. Ladder: backup A4.

<!-- Slide number: 18 -->
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\imgs\img_edge.jpg](divimg)
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\ov_soft.png](overlay)
03
Does it hold on contexts never seen?
So far one context was held out at a time: its demand level, restriction and plan all appeared in training. Now, two harder tests.
17

### Notes:
TIME 0:09  |  ends at 10:10  |  clicks: 0  |  pauses: 0  (builds by itself)
So far, each test held out one context. Now, two harder tests.

<!-- Slide number: 19 -->
Protocol 2 · one demand level out
03 · CONTEXTS NEVER SEEN
Harder test: hide a whole demand level
Leave-one-demand-out: fit on two levels (16 contexts), choose for the third (8 contexts the selector has never seen)
no restriction
upper
central
lower
balanced
arterial
balanced
arterial
balanced
arterial
balanced
arterial
SP
SP
= TECO10
SP
SP
= TECO10
SP
SP
SP
SP
= TECO10
720
veh/h
fit
16 contexts
TECO10
SP
= TECO10
TECO10
SP
= TECO10
DTT
TECO10
DTT
SP
= TECO10
1,200
veh/h
?
?
?
?
?
?
?
?
choose
8 contexts, never seen
1,680
veh/h
Repeated for each level: 3 folds. Two fixed references: DTT, best on all 24 contexts (hindsight), and the fixed policy chosen on each fold's training levels.
Source: manuscript §4.6, §5.1 (E3), §6.7.
18

### Notes:
TIME 0:38  |  ends at 10:48  |  clicks: 1  |  pauses: 0
Second protocol: hide a whole demand level. Here, sixteen-eighty. The tree is fitted on the sixteen contexts of the two lower levels,
[CLICK] and must choose for the eight it has never seen. We repeat this for each level, and compare with two fixed references: D-T-T, the best single policy over the whole benchmark, and the fixed policy chosen on the fold's own training levels.
SOURCE: §4.6, §5.1 (E3), §6.7.

<!-- Slide number: 20 -->
Protocol 2 · one demand level out
03 · CONTEXTS NEVER SEEN
The tree beats the training-chosen policy, not hindsight DTT
Leave one demand level out (3 folds). Mean regret in cost units; lower is better. Two fixed references.
1,680 held out
DTT is best in all 8 contexts. The tree, never trained this high, picks TECO10 in 4 of 8: 0.149. The training levels favour TECO10 as a fixed policy: 0.580.
0.03422
720 held out
0.02456
0.03422 · DTT
0.05633
1,200 held out
0.05633
0.05633 · DTT
0
1,680 held out
0.14856
Tree 0.076 < training-chosen 0.224
Hindsight DTT is best on average (0.030), but it was named with the held-out level in view.
0.58020 · TECO10  (axis broken)
0.03018
Mean, 3 folds
0.07649
0.22359
fixed DTT, best on all 24 contexts (hindsight)
tree R4
fixed policy chosen on the fold's training levels
Source: manuscript §6.7, Fig. 4c (tree, fixed DTT). Training-chosen fixed policy: recomputed per fold from the archived per-level regrets (DTT, DTT, TECO10).
19

### Notes:
TIME 1:01  |  ends at 11:49  |  clicks: 2  |  pauses: 1  (builds by itself)
Fold by fold. With seven-twenty or twelve hundred held out, the training data point to D-T-T, and the tree is as good or slightly better.
[CLICK] With sixteen-eighty held out, D-T-T is best in all eight contexts. The tree, never trained this high, picks TECO-ten in half of them: zero point one five. The training levels would fix TECO-ten: zero point five eight. [PAUSE]
[CLICK] On average, the tree beats the training-chosen policy, zero point zero seven six against zero point two two. Hindsight D-T-T is best, at zero point zero three, but it was named with the held-out level in view.
[IF ASKED] Per fold (hindsight DTT / tree / training-chosen): 720 held out 0.03422 / 0.02456 / DTT 0.03422; 1,200 held out 0.05633 / 0.05633 / DTT 0.05633; 1,680 held out 0 / 0.14856 / TECO10 0.58020; mean 0.03018 / 0.07649 / 0.22359. Fixed DTT is named on all 24 contexts, including the held-out level: the strongest fixed reference, not one an operator could pick from the training levels alone.
SOURCE: §6.7, Fig. 4c; the training-chosen policy is recomputed per fold from the archived per-level regrets.

<!-- Slide number: 21 -->
Protocol 3 · frozen, 144 new runs
03 · CONTEXTS NEVER SEEN
New runs inside the range confirm the value
Independent campaign on the same simulated network at intermediate demand, scored with selectors frozen beforehand
1,080 veh/h
1,320 veh/h
144  new SUMO runs
1,080 and 1,320 veh/h · all 8 restriction × plan cells · SP, DTT, TECO10
Mean regret over the 16 new contexts (cost units)
Fixed DTT
0.0498 · 8/16
One per signal plan (R2)
0.0130 · 14/16
New seeds  8201–8203
no traffic realisation shared with the 432 runs
Tree, SP and DTT only
0.0130 · 14/16
Tree, with TECO10
0.0100 · 13/16
5  selectors frozen
on the 24 original contexts, before any new run
Lookup rule, with TECO10
0.0100 · 13/16
“8/16” = contexts where the rule chose a lowest-cost policy (ties counted).
Under arterial priority, fixed DTT is best in only 1 of 8 new contexts.
Source: manuscript §5.3, §6.8, Table 7. All 144 runs completed without collision or teleport.
20

### Notes:
TIME 0:34  |  ends at 12:23  |  clicks: 1  |  pauses: 0
Third protocol: new simulations. A hundred and forty-four runs at ten-eighty and thirteen-twenty vehicles per hour, on the same simulated network, with new seeds. Five selectors were frozen before any new run.
[CLICK] Inside the range, the value holds: fixed D-T-T, zero point zero five; R-two, zero point zero one three; the tree with TECO-ten, zero point zero one.
[IF ASKED] Lowest-cost choices over the 16 new contexts: fixed DTT 8, R2 14, tree and lookup rule 13. Under arterial priority fixed DTT is best in only 1 of 8. All 144 runs completed without collision or teleport; D014 was replayed exactly before the campaign.
SOURCE: §5.3, §6.8, Table 7.

<!-- Slide number: 22 -->
Protocol 3 · frozen, 144 new runs
03 · CONTEXTS NEVER SEEN
New levels narrow the switch, with one exception
Arterial priority: interval where SP − DTT changes sign, after adding 1,080 and 1,320 veh/h
R2 fitted threshold 1,440
Central restriction
DTT is already best at 1,320 veh/h, below the rule's 1,440, so R2 picks SP: regret 0.183.
SP → DTT
no restriction
SP → DTT
upper
SP → DTT
central
SP → DTT
lower
bars: observed intervals (experiment)
1,080
1,320
720
1,200
1,680
dashed line: fitted R2 threshold (a parameter)
demand (veh/h)  ·  bold = new levels
grey: interval from the original grid
A finer grid tests the rule; it does not only refine it.
Balanced plan: margins positive at 1,080 in all four cells, resolved in one, so the interval stays 720–1,200.
Source: manuscript Table 4, §6.3, Table 7. New-seed margins at 1,080 and 1,320 are not paired with the original levels.
21

### Notes:
TIME 0:42  |  ends at 13:05  |  clicks: 2  |  pauses: 0
The new levels also narrow the switch. Grey bars are the original intervals; the dashed line is the fitted R-two threshold, a parameter, not an observation.
[CLICK] Under arterial priority, three of four settings now switch between thirteen-twenty and sixteen-eighty.
[CLICK] The central restriction switches earlier, between ten-eighty and thirteen-twenty. D-T-T is already best at thirteen-twenty, below the fitted fourteen-forty, so R-two picks S-P, with a regret of zero point one eight.
[IF ASKED] Arterial central: margin −0.0845 ± 0.0078 at 1,080 and +0.1828 ± 0.0551 at 1,320 veh/h; R2 regret 0.18277. Access to TECO10 changes eight arterial decisions but outcomes in only two; mean regret 0.01298 → 0.00995. Balanced: margins positive at 1,080 in all four cells, resolved in one, so the interval stays 720–1,200.
SOURCE: Table 4, §6.3, Table 7.

<!-- Slide number: 23 -->
TAKEAWAYS
What this benchmark justifies
1
Commit to the right fixed policy first
 
DTT here. The wrong fixed choice costs nearly ten times the headroom adaptation competes for.
2
Add one demand threshold per signal plan
 
960 veh/h (balanced) and 1,440 veh/h (arterial priority) here, refitted on each network: four fifths of the headroom inside the tested grid.
3
Declare the tested demand range
 
Outside it, falling back to a fixed policy is a strategy still to test: beyond the fitted range the tree trailed hindsight DTT.
Scope: one synthetic 3 × 4 mesh  ·  one primary O–D flow  ·  specified capacities  ·  3 paired seeds. Intervals, not thresholds; no city-wide claim.
22

### Notes:
TIME 0:48  |  ends at 13:53  |  clicks: 2  |  pauses: 0  (builds by itself)
So what does this benchmark justify? One: commit first to the right fixed policy. Here that is D-T-T; the wrong fixed choice costs nearly ten times what adaptation can win.
[CLICK] Two: add one demand threshold per signal plan, refitted on each network.
[CLICK] Three: declare the demand range you tested. Falling back to the fixed policy outside it is a strategy we still have to test. All of this is one synthetic network, one origin–destination flow and three seeds.
[IF ASKED] The fallback is the paper's practical recommendation; it was not itself simulated. Scope: backup A5.
SOURCE: §6.11, §7.

<!-- Slide number: 24 -->
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\imgs\img_closing.jpg](closeimg)
![C:\Users\LENOVO\AppData\Local\Temp\claude\s\689284272868\scratchpad\build\ov_right.png](overlay)
Thank you
Questions welcome
Mohamed Yessine Naifar  ·  Ahmed Frikha  ·  Nadir Farhi
University of Sfax  ·  Université Gustave Eiffel
IC TORS'26
Backup for questions
A1
cost
A2
intervals
A3
leakage
A4
rules
A5
scope
A6
eco-routing

### Notes:
TIME 0:07  |  ends at 14:00  |  clicks: 0  |  pauses: 0  (builds by itself)
Thank you. I am happy to take questions.
[IF ASKED] Backups A1–A6: use the buttons at the bottom right (cost, intervals, leakage, rules, scope, eco-routing). Each backup has a '↩ Thank you' button that returns here. Custom show 'Backup A1–A6' runs them in order.

<!-- Slide number: 25 -->
↩ Thank you
BACKUP A1
Why this cost, and do the weights matter?
“Is the result an artefact of the cost definition?”
Fixed references
Time and CO₂ are divided by their benchmark means, 542.844 s and 1,263.515 g, the same for every context, so a context where every policy is slow is not rescaled into apparent equality.
Weights barely matter
Time weight swept from 0 to 1: 78.1–81.7 % of the headroom captured, no selector decision changes; the hindsight winner changes in 1 context.
Time and CO₂ nearly collinear
Within a context, time and CO₂ correlate at 0.96 across the three policies, so the preference model does little work here.
Congestion as a third criterion
Adding network stopped vehicle-time changes the preferred policy in 2 of 24 contexts; the chosen policy stays non-dominated in all 24. In-network time instead of journey time: 80.1 %, no decision changes.
Source: manuscript §4.3, §6.9, §6.10, Table 8.
24

### Notes:
BACKUP A1 | show only if asked | from the Thank-you slide (A buttons); ‘↩ Thank you’ returns
ANSWER (25 s): The references are fixed benchmark means, so costs compare across contexts. Moving the time weight from zero to one keeps 78 to 82 percent of the headroom and changes no selector decision, because within a context time and CO2 rank the policies almost identically, correlation 0.96. Adding stopped vehicle-time changes the preferred policy in two contexts, and the chosen policy is never Pareto-dominated.

<!-- Slide number: 26 -->
↩ Thank you
BACKUP A2
How sure are the switch intervals?
Switching margin SP − DTT (cost units). Negative favours SP.  † = |margin| ≤ 2 SE over 3 paired seeds

| Plan | Restriction | 720 | 1,080 * | 1,200 | 1,320 * | 1,680 |
| --- | --- | --- | --- | --- | --- | --- |
| Balanced | none | −0.0551 | +0.1345† | +0.4204 | +0.6397 | +1.0139 |
| Balanced | upper | −0.0515 | +0.1506† | +0.4382 | +0.6890 | +0.9418 |
| Balanced | central | −0.0195† | +0.5915 | +0.8056 | +0.9574 | +1.1137 |
| Balanced | lower | −0.0562 | +0.1335† | +0.4196 | +0.6254 | +1.0134 |
| Arterial | none | −0.0184 | −0.1180 | −0.1269 | −0.1281 | +0.3249 |
| Arterial | upper | −0.0198 | −0.1345 | −0.1318 | −0.1453 | +0.3165 |
| Arterial | central | −0.0423 | −0.0845 | +0.0488† | +0.1828 | +0.3893 |
| Arterial | lower | −0.0110 | −0.0842 | −0.0954 | −0.0766 | +0.2952 |

* new campaign, new seeds 8201–8203: not paired with the original levels.   22 of the 24 original margins are resolved; the 2 × SE rule is descriptive, not a significance test.
Source: manuscript Table 3, Table 4, §5.5, §6.3.
25

### Notes:
BACKUP A2 | show only if asked | from the Thank-you slide (A buttons); ‘↩ Thank you’ returns
ANSWER (25 s): We call a margin resolved when it exceeds two standard errors over the three paired seeds; that is descriptive, with two degrees of freedom, not a significance test. 22 of 24 original margins pass; the two that do not are both in the central restriction. The new levels resolve the arterial cells: 1,320–1,680 for three of them, 1,080–1,320 for the central one. We observe intervals, never a threshold.

<!-- Slide number: 27 -->
↩ Thank you
BACKUP A3
Could test information leak into fitting?
What is held out, what is refitted, and what each protocol shows

| Protocol | Held out | Refitted per fold | Result |
| --- | --- | --- | --- |
| Leave one context out | 1 context, its 3 seeds together (24 folds) | tree, internal scales, thresholds, best fixed policy | 79.9 % of headroom captured |
| Training-only scoring scales | as above | also the scoring references | 79.8 % |
| Seed blocks | 1 seed (fit on the other 2) | whole analysis per block | 60.8 / 67.7 / 90.2 % |
| Leave one demand level out | 8 contexts of one level (3 folds) | tree, scales, thresholds | pooled 0.07649 vs fixed DTT 0.03018 |
| New campaign (E5) | 16 new contexts, new seeds | nothing: 5 selectors frozen beforehand | 0.00995–0.01298 vs fixed DTT 0.04977 |

Leave-one-context-out folds share most of their training contexts: it measures interpolation. The last two rows test the regime boundary and fresh runs.
Source: manuscript §4.4, §4.6, §5.3, Table 7, Table 8.
26

### Notes:
BACKUP A3 | show only if asked | from the Thank-you slide (A buttons); ‘↩ Thank you’ returns
ANSWER (25 s): In each fold everything the selector uses is refitted on training contexts, and the three seeds of a context always move together. Only the scoring references came from the full benchmark; recomputing them from training data gives 79.8 percent. The intermediate-demand selectors were frozen before any new run was simulated. The weak point is that leave-one-context-out folds overlap heavily, which is why the paper adds the demand-level test and the new campaign.

<!-- Slide number: 28 -->
↩ Thank you
BACKUP A4
The rule ladder and what the tree adds
Leave-one-context-out, everything refitted inside each fold; regret in cost units

| Rule | Mean regret | Max regret | Lowest cost | Captured |
| --- | --- | --- | --- | --- |
| R0 single best fixed policy | 0.03018 | 0.13176 | 10 / 24 | — |
| R1 one demand threshold | 0.01878 | 0.13176 | 18 / 24 | 37.8 % |
| R3 regression tree, depth 1 | 0.01417 | 0.10079 | 17 / 24 | 53.1 % |
| R2 one threshold per signal plan | 0.00606 | 0.11545 | 21 / 24 | 79.9 % |
| R4 regression tree, depth 3 | 0.00606 | 0.11545 | 21 / 24 | 79.9 % |
| R5 hindsight (not deployable) | 0 | 0 | 24 / 24 | 100 % |

What the tree adds: nothing on the 24 contexts. Prediction error is large (44.6 s, 82.4 g) yet 21 of 24 decisions are right. On the new runs, access to TECO10 changes 8 decisions and 2 outcomes; mean regret 0.01298 → 0.00995, matched by a six-cell lookup rule.
Source: manuscript Table 6, §6.7, §6.8, Table 7. Ablation: without the restriction feature 79.9 %, without the signal plan 72.9 %.
27

### Notes:
BACKUP A4 | show only if asked | from the Thank-you slide (A buttons); ‘↩ Thank you’ returns
ANSWER (25 s): The tree is the check, not the proposal. The ladder shows that one demand threshold captures 38 percent, a depth-one tree 53, and one threshold per signal plan 80, exactly like the depth-three tree. Prediction error is large, yet the ranking is right in 21 contexts: the predict-then-optimise point. On the new runs the full tree picks TECO10 where R2 picks SP, so they share decision quality, not every decision.

<!-- Slide number: 29 -->
↩ Thank you
BACKUP A5
What do these results cover?
“Would these results hold on a real network?”
This benchmark
One synthetic 3 × 4 signalised mesh, one primary O–D flow. Lane counts specified, not calibrated. One vehicle type (HBEFA3 petrol Euro 4 car). Routes assigned at departure, full compliance, restrictions announced.
What is benchmark-specific
The switch intervals, the thresholds 960 and 1,440 veh/h, the headroom 0.030 and the 79.9 % are properties of this network and grid.
What transfers
The procedure: define pre-trip contexts, score each policy, measure regret against the best fixed policy, test held-out contexts and held-out regimes, declare the operating range.
Not covered
Partial compliance, en-route rerouting, feedback when many vehicles follow the same guidance, and causal attribution to particular signal phases.
Source: manuscript §4.1, Table 1, §6.11.
28

### Notes:
BACKUP A5 | show only if asked | from the Thank-you slide (A buttons); ‘↩ Thank you’ returns
ANSWER (25 s): The numbers would not transfer as such; the procedure would. This is one synthetic mesh with specified capacities, one vehicle type, routing at departure and full compliance. To use it elsewhere, run the same steps on a calibrated network, refit the thresholds, and keep a declared operating range with a fixed-policy fallback. We make no claim about a city-wide or real-world improvement.

<!-- Slide number: 30 -->
↩ Thank you
BACKUP A6
Why is pure eco-routing outside the portfolio?
A route-ordering check applied before any decision analysis (232 probe runs over all 29 paths)
Accurate on average
Selected-path emission forecast: WAPE 14.71 % (criterion 25 %), signed bias −0.32 % (criterion 10 %).
Poor at ranking routes
The lowest-estimated route was the best observed in only 3 of 8 panels; mean selection loss 21.62 %, worst 78.16 %.
Little to add here
ECO is outcome-identical to SP in 21 of 24 contexts. Kept as an audited negative control, not a decision policy.
Scope of this finding
A statement about this estimator in this environment, not evidence that eco-routing is ineffective in general.
Source: manuscript §4.2, §5.2, §6.10.
29

### Notes:
BACKUP A6 | show only if asked | from the Thank-you slide (A buttons); ‘↩ Thank you’ returns
ANSWER (20 s): Its emission forecast is accurate on average but orders routes badly: it found the best route in three of eight probe panels. So it was removed before any decision analysis and kept as a negative control. It also matches S-P in 21 of 24 contexts. That says something about this estimator here, not about eco-routing in general.
