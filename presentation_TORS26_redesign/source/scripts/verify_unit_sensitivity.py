"""A4 sensitivity: demand-level transfer (leave-one-demand-level-out) of the depth-3 tree with the demand
feature in thousands of veh/h (archived analysis), veh/s, and raw veh/h. Same procedure as the archived
routing_regime_study/analysis/results.py (extrapolation block); reads data/runs.csv; writes data/unit_sensitivity.json."""
import csv, json, os, statistics as st
from collections import defaultdict
import numpy as np
from sklearn.tree import DecisionTreeRegressor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = [dict(r, time=float(r["time"]), co2=float(r["co2"]), demand=int(r["demand"]))
     for r in csv.DictReader(open(os.path.join(ROOT, "data", "runs.csv")))]
POL, RES = ["SP", "DTT", "TECO10"], ["None", "U", "C", "L"]
meta = {x["ctx"]: (x["demand"], x["restr"], x["signal"]) for x in R}
T, C = defaultdict(dict), defaultdict(dict)
for p in POL:
    g = defaultdict(list)
    for x in R:
        if x["policy"] == p:
            g[x["ctx"]].append(x)
    for c in g:
        T[c][p] = st.mean(y["time"] for y in g[c]); C[c][p] = st.mean(y["co2"] for y in g[c])
ctxs = sorted(T)
aT = st.mean(T[c][p] for c in ctxs for p in POL); aC = st.mean(C[c][p] for c in ctxs for p in POL)
COST = {c: {p: 0.5 * T[c][p] / aT + 0.5 * C[c][p] / aC for p in POL} for c in ctxs}
HB = {c: min(COST[c].values()) for c in ctxs}
out = {}
for unit, div in (("thousand veh/h (archived)", 1000.0), ("veh/s", 3600.0), ("raw veh/h", 1.0)):
    def feats(c):
        d, r, s = meta[c]
        return [d / div] + [1.0 if r == k else 0.0 for k in RES] + [1.0 if s == "Balanced" else 0.0]
    folds, allr = {}, []
    for d in (720, 1200, 1680):
        tr = [c for c in ctxs if meta[c][0] != d]; te = [c for c in ctxs if meta[c][0] == d]
        a1 = st.mean(T[c][p] for c in tr for p in POL); a2 = st.mean(C[c][p] for c in tr for p in POL)
        m = DecisionTreeRegressor(max_depth=3, min_samples_leaf=2, random_state=0).fit(
            np.array([feats(c) for c in tr]),
            np.array([[T[c][p] / a1 for p in POL] + [C[c][p] / a2 for p in POL] for c in tr]))
        ch = {}
        for c in te:
            v = m.predict(np.array([feats(c)]))[0]
            ch[c] = POL[int(np.argmin([0.5 * v[i] + 0.5 * v[i + 3] for i in range(3)]))]
        r = [COST[c][ch[c]] - HB[c] for c in te]
        folds[str(d)] = dict(tree=round(st.mean(r), 5), choices=ch); allr += r
    out[unit] = dict(folds=folds, pooled=round(st.mean(allr), 5))
json.dump(out, open(os.path.join(ROOT, "data", "unit_sensitivity.json"), "w"), indent=1)
for k, v in out.items():
    print(f"{k:28s} 720 {v['folds']['720']['tree']:.5f}  1200 {v['folds']['1200']['tree']:.5f}  "
          f"1680 {v['folds']['1680']['tree']:.5f}  pooled {v['pooled']:.5f}")
