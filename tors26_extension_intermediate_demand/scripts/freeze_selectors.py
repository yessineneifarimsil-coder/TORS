"""Section 4: freeze the selectors on the 24 historical contexts BEFORE any new simulation is observed.
Input: canonical ../routing_corrections/analysis/development_runs.csv (SHA-256 352047...c215). Run in the pinned
environment (Python 3.12.14, NumPy 2.3.5, scikit-learn 1.8.0). Output: frozen/predictions.json, compared with
inputs_package/verification/predictions_archive.csv."""
import csv, datetime, hashlib, json, os, statistics as st, sys
import numpy as np, sklearn
from sklearn.tree import DecisionTreeRegressor
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(os.path.dirname(H), "routing_corrections", "analysis", "development_runs.csv")
EXPECTED = "352047846021381db597e6e74dbe30201cfbfe50c6b4920f14c6016963e6c215"
assert hashlib.sha256(open(src, "rb").read()).hexdigest() == EXPECTED, "canonical table hash mismatch"
POL, RES = ["SP", "DTT", "TECO10"], ["None", "U", "C", "L"]
rows = []
for r in csv.DictReader(open(src)):
    if r["setting"] in POL:
        rows.append(dict(ctx=r["context"], policy=r["setting"], seed=r["seed"], demand=r["q"], restr=r["location"],
                         signal=r["signal"], time=r["time_s"], co2=r["co2_g"]))
assert len(rows) == 216, len(rows)
g = {}
for r in rows:
    g.setdefault((r["ctx"], r["policy"]), []).append(r)
assert len(g) == 72 and all(len(v) == 3 for v in g.values())
meta = {r["ctx"]: (int(r["demand"]), r["restr"], r["signal"]) for r in rows}
ctxs = sorted(meta)
T = {k: st.mean(float(x["time"]) for x in v) for k, v in g.items()}
E = {k: st.mean(float(x["co2"]) for x in v) for k, v in g.items()}
Tref = st.mean(T.values()); Eref = st.mean(E.values())
assert abs(Tref - 542.8443345247481) < 1e-9 and abs(Eref - 1263.5148273965992) < 1e-9
J = lambda c, p: 0.5 * T[(c, p)] / Tref + 0.5 * E[(c, p)] / Eref
argmin = lambda d: min(POL, key=lambda p: (d[p], POL.index(p)) if p in d else (9e9, 9))
# fixed policy
fixed = min(POL, key=lambda p: (st.mean(J(c, p) - min(J(c, q) for q in POL) for c in ctxs), POL.index(p)))
feats = lambda d, r, s: [d / 1000.0] + [1.0 if r == k else 0.0 for k in RES] + [1.0 if s == "Balanced" else 0.0]
X = np.array([feats(*meta[c]) for c in ctxs])
Y = np.array([[T[(c, p)] / Tref for p in POL] + [E[(c, p)] / Eref for p in POL] for c in ctxs])
tree = DecisionTreeRegressor(max_depth=3, min_samples_leaf=2, random_state=0).fit(X, Y)
iv = lambda d: 0 if d <= 960 else (1 if d <= 1440 else 2)
cell = {}
for s in ("Balanced", "Arterial"):
    for k in range(3):
        cs = [c for c in ctxs if meta[c][2] == s and iv(meta[c][0]) == k]
        cell[(s, k)] = argmin({p: st.mean(J(c, p) for c in cs) for p in POL})
new, n = [], 0
for q in (1080, 1320):
    for r in RES:
        for s in ("Balanced", "Arterial"):
            n += 1
            v = tree.predict(np.array([feats(q, r, s)]))[0]
            pc = {p: 0.5 * v[i] + 0.5 * v[i + 3] for i, p in enumerate(POL)}
            new.append(dict(context=f"E{n:03d}", demand=q, restr=r, signal=s, fixed=fixed,
                            R2=("SP" if q <= (960 if s == "Balanced" else 1440) else "DTT"),
                            R4_full=argmin(pc), R4_SP_DTT=argmin({p: pc[p] for p in ("SP", "DTT")}),
                            simple_rule3=cell[(s, iv(q))], R4_predicted_cost={p: round(x, 6) for p, x in pc.items()}))
out = dict(created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           note="Frozen before any extension simulation was run; none has been run.",
           input=dict(file=os.path.relpath(src, H), sha256=hashlib.sha256(open(src, "rb").read()).hexdigest(),
                      archived_development_runs_sha256_expected="352047846021381db597e6e74dbe30201cfbfe50c6b4920f14c6016963e6c215",
                      reduced_table_sha256_1b51699f_matches_canonical="yes, 432/432 (inputs_package/verification)"),
           versions=dict(numpy=np.__version__, sklearn=sklearn.__version__,
                         python=sys.version.split()[0], python_path=sys.executable),
           references=dict(Tref=Tref, CO2ref=Eref), fixed_policy=fixed,
           simple_rule_cells={f"{s}|{['<=960','(960,1440]','>1440'][k]}": p for (s, k), p in cell.items()},
           predictions=new)
json.dump(out, open(os.path.join(H, "frozen", "predictions.json"), "w"), indent=1)
for s in ("Balanced", "Arterial"):
    sel = [e for e in new if e["signal"] == s]
    print(s, {m: sorted({e[m] for e in sel}) for m in ("R2", "R4_SP_DTT", "R4_full", "simple_rule3")})
print("fixed:", fixed, "| cells:", out["simple_rule_cells"])

arch = list(csv.DictReader(open(os.path.join(H, "inputs_package", "verification", "predictions_archive.csv"))))
mis = []
for a in arch:
    e = [x for x in new if x["demand"] == int(a["demand_veh_h"]) and x["restr"] == a["location"] and x["signal"] == a["signal"]][0]
    for k_new, k_arch in (("fixed", "fixed"), ("R2", "R2"), ("R4_SP_DTT", "R4_SP_DTT"), ("R4_full", "R4_full"), ("simple_rule3", "simple_three")):
        if e[k_new] != a[k_arch]:
            mis.append((e["context"], k_new, e[k_new], a[k_arch]))
out["comparison_with_predictions_archive"] = dict(cases=len(arch), mismatches=mis)
json.dump(out, open(os.path.join(H, "frozen", "predictions.json"), "w"), indent=1)
print("archive comparison:", len(arch), "cases,", len(mis), "mismatches")
