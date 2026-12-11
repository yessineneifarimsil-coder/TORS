"""Check every number the Final Stage deck shows against the submitted manuscript (routing_regime_study/final),
the extended version (final_v2_intermediate_demand) and the archived result tables. Read-only."""
import csv, json, re
T = "/home/user/TORS"


def tex(d):
    s = open(f"{d}/main.tex").read()
    def ex(t):
        return re.sub(r"\\input\{([^}]+)\}", lambda m: ex(open(f"{d}/{m.group(1)}" + ("" if m.group(1).endswith(".tex")
                                                                                  else ".tex")).read()), t)
    return ex(s)


SUB = tex(f"{T}/routing_regime_study/final")
EXT = tex(f"{T}/routing_regime_study/final_v2_intermediate_demand")
bad = 0


def has(src, name, *vals):
    global bad
    for v in vals:
        ok = v in src
        bad += not ok
        print(f"  {'ok ' if ok else 'MISSING'} {name}: {v}")


print("submitted manuscript")
has(SUB, "references", "542.844", "1263.515")
has(SUB, "per vehicle", "425.17", "412.17", "1145.36", "1114.64", "409.25", "1106.12")
has(SUB, "regret", "0.31825", "0.20757", "0.03018", "0.00606", "0.11545")
has(SUB, "thresholds", "960", "1440")
has(SUB, "held-out level", "0.02456", "0.05633", "0.14856", "0.07649")
has(SUB, "mechanism", "554.9", "441.2", "102.8", "17.9", "447.5")
has(SUB, "margins", "0.4196", "0.0954", "0.5209", "0.0763")
has(SUB, "79.9", "79.9")
has(SUB, "runs", "432")
print("extended version (E5)")
has(EXT, "E5", "0.04977", "0.01298", "0.00995", "0.183")
S = json.load(open(f"{T}/tors26_extension_intermediate_demand/results/summary.json"))["all_16"]
for k, m, w in (("fixed", 0.049767, 8), ("R2", 0.012983, 14), ("R4_full", 0.009951, 13)):
    ok = abs(S[k]["mean_regret"] - m) < 1e-6 and S[k]["lowest_cost"] == w
    bad += not ok
    print(f"  {'ok ' if ok else 'MISMATCH'} summary {k}: {S[k]['mean_regret']} {S[k]['lowest_cost']}/16")
J = {}
for r in csv.DictReader(open(f"{T}/routing_corrections/analysis/development_runs.csv")):
    J.setdefault((r["context"], r["setting"]), []).append(0.5 * float(r["time_s"]) / 542.8443345247481
                                                           + 0.5 * float(r["co2_g"]) / 1263.5148273965992)
m = {k: sum(v) / len(v) for k, v in J.items()}
for c, exp in (("D015", {"SP": 1.3152, "TECO10": 0.9911, "DTT": 0.8957}),
               ("D016", {"SP": 0.5999, "TECO10": 0.5999, "DTT": 0.6954})):
    for p, v in exp.items():
        ok = abs(m[(c, p)] - v) < 6e-5
        bad += not ok
        print(f"  {'ok ' if ok else 'MISMATCH'} flip {c} {p}: {m[(c, p)]:.4f}")
print("problems", bad)
