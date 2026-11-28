"""Section 6 analysis. Input: results/runs_144.csv (one validated row per run: run_id, base_context, demand, restr,
signal, policy, seed, n_primary, time, co2, p95, ins, status). Uses the frozen predictions and references only.
Writes results/context_table.csv, results/paired_sp_teco10.csv, results/summary.json, figures/fig_sp_teco10_gap.(pdf|png).
Usage: python scripts/analyse.py [results_dir]"""
import csv, json, os, statistics as st, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, "results")
FZ = json.load(open(os.path.join(H, "frozen", "predictions.json")))
Tref, Eref = FZ["references"]["Tref"], FZ["references"]["CO2ref"]
POL = ["SP", "DTT", "TECO10"]
SEL = ["fixed", "R2", "R4_SP_DTT", "R4_full", "simple_rule3"]
runs = [r for r in csv.DictReader(open(os.path.join(RD, "runs_144.csv"))) if r["status"] == "validated"]
by = {}
for r in runs:
    by.setdefault(r["base_context"], {}).setdefault(r["policy"], {})[r["seed"]] = r
pred = {e["context"]: e for e in FZ["predictions"]}
complete = [c for c in sorted(pred) if c in by and all(len(by[c].get(p, {})) == 3 for p in POL)
            and len({tuple(sorted(by[c][p])) for p in POL}) == 1]
J = lambda t, e: 0.5 * t / Tref + 0.5 * e / Eref
ctab, paired = [], []
for c in complete:
    m = {p: (st.mean(float(x["time"]) for x in by[c][p].values()), st.mean(float(x["co2"]) for x in by[c][p].values()))
         for p in POL}
    Jc = {p: J(*m[p]) for p in POL}
    best = min(Jc.values())
    row = dict(context=c, demand=pred[c]["demand"], restr=pred[c]["restr"], signal=pred[c]["signal"],
               **{f"J_{p}": round(Jc[p], 6) for p in POL}, **{f"T_{p}": round(m[p][0], 3) for p in POL},
               **{f"CO2_{p}": round(m[p][1], 3) for p in POL},
               best=",".join(p for p in POL if abs(Jc[p] - best) < 1e-12))
    for s in SEL:
        row[f"choice_{s}"] = pred[c][s]; row[f"regret_{s}"] = round(Jc[pred[c][s]] - best, 6)
    ctab.append(row)
    if pred[c]["signal"] == "Arterial":
        for seed in sorted(by[c]["SP"]):
            a, b = by[c]["SP"][seed], by[c]["TECO10"][seed]
            paired.append(dict(context=c, demand=pred[c]["demand"], restr=pred[c]["restr"], seed=seed,
                               dJ_SP_minus_TECO10=J(float(a["time"]), float(a["co2"])) - J(float(b["time"]), float(b["co2"])),
                               dT_s=float(a["time"]) - float(b["time"]), dCO2_g=float(a["co2"]) - float(b["co2"])))
os.makedirs(RD, exist_ok=True)
for name, rows in (("context_table.csv", ctab), ("paired_sp_teco10.csv", paired)):
    if rows:
        with open(os.path.join(RD, name), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def summ(rows):
    if not rows:
        return None
    o = {}
    for s in SEL:
        reg = [r[f"regret_{s}"] for r in rows]
        o[s] = dict(mean_regret=round(st.mean(reg), 6), max_regret=round(max(reg), 6),
                    lowest_cost=sum(1 for r in rows if r[f"choice_{s}"] in r["best"].split(",")), n=len(rows))
    o["agreement_simple_vs_R4_full"] = sum(1 for r in rows if r["choice_simple_rule3"] == r["choice_R4_full"])
    return o
art = [r for r in ctab if r["signal"] == "Arterial"]
gap = {}
for r in paired:
    gap.setdefault(r["context"], []).append(r)
summary = dict(complete_paired_blocks=len(complete), expected_blocks=16, partial=len(complete) < 16,
               all_16=summ(ctab), arterial_8=summ(art), balanced_8=summ([r for r in ctab if r["signal"] == "Balanced"]),
               sp_minus_teco10_by_context={c: dict(demand=v[0]["demand"], restr=v[0]["restr"],
                   mean_dJ=round(st.mean(x["dJ_SP_minus_TECO10"] for x in v), 6),
                   sd_dJ_across_seeds=round(st.stdev(x["dJ_SP_minus_TECO10"] for x in v), 6) if len(v) > 1 else None,
                   mean_dT_s=round(st.mean(x["dT_s"] for x in v), 2), mean_dCO2_g=round(st.mean(x["dCO2_g"] for x in v), 2),
                   seeds_favouring_TECO10=sum(1 for x in v if x["dJ_SP_minus_TECO10"] > 0)) for c, v in gap.items()})
json.dump(summary, open(os.path.join(RD, "summary.json"), "w"), indent=1)
if paired:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    os.makedirs(os.path.join(H, "figures"), exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=True)
    for ax, q in zip(axes, (1080, 1320)):
        for i, r in enumerate(("None", "U", "C", "L")):
            v = [x["dJ_SP_minus_TECO10"] for x in paired if x["demand"] == q and x["restr"] == r]
            ax.scatter([i] * len(v), v, s=18, color="#4F8A2B", zorder=3, label="paired seed" if i == 0 else None)
            if v:
                ax.hlines(st.mean(v), i - 0.25, i + 0.25, color="#12283A", lw=2, label="context mean" if i == 0 else None)
        ax.axhline(0, color="#8A99A3", lw=1, ls="--")
        ax.set_xticks(range(4), ["none", "upper", "central", "lower"]); ax.set_title(f"{q:,} veh/h, arterial priority", fontsize=9)
    axes[0].set_ylabel("J(SP) − J(TECO10)\n(> 0 favours TECO10)"); axes[0].legend(fontsize=7, frameon=False)
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(H, "figures", f"fig_sp_teco10_gap.{ext}"), dpi=300)
print(json.dumps({k: summary[k] for k in ("complete_paired_blocks", "partial")}))
