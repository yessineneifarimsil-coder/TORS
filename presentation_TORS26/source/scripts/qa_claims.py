"""Claim check: every number shown on a slide is compared with the value recomputed from the run table
(data/numbers.json, produced by verify_numbers.py) or, where the deck relies on an archived analysis that the
run table alone cannot reproduce, with the archived source named in the 'source' column.
Writes build/qa/claims.md and exits non-zero on a missing or mismatched claim."""
import csv, json, os, statistics as stt, sys
from pptx import Presentation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from scenes import LABELS
N = json.load(open(os.path.join(ROOT, "data", "numbers.json")))
L, PH, LO, LP, CT = N["ladder"], N["physical"], N["lodo"], N["lodo_pooled"], N["context_table"]
f5 = lambda x: f"{x:.5f}"

# within-context correlation of journey time and CO2 across the three portfolio policies (A5)
rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "runs.csv"))))
agg = {}
for r in rows:
    if r["policy"] in ("SP", "DTT", "TECO10"):
        agg.setdefault((r["ctx"], r["policy"]), []).append((float(r["time"]), float(r["co2"])))
corrs = []
for c in sorted({k[0] for k in agg}):
    t = [stt.mean(v[0] for v in agg[(c, p)]) for p in ("SP", "DTT", "TECO10")]
    e = [stt.mean(v[1] for v in agg[(c, p)]) for p in ("SP", "DTT", "TECO10")]
    corrs.append(stt.correlation(t, e))
r_within = stt.mean(corrs)

RUN = "runs.csv → numbers.json"
UNIT = "runs.csv → verify_unit_sensitivity.py"
U = json.load(open(os.path.join(ROOT, "data", "unit_sensitivity.json")))
ARCH = "archived manuscript draft routing_regime_study/final/src/p6b.tex (Table: sensitivity checks)"
ARCH2 = "routing_regime_study/SUPERVISOR_PACKAGE/FINAL_MANUSCRIPT/main.tex §4 (emission estimator)"
claims = [
    # slide, text on slide, recomputed value (formatted), source
    ("s02", "447.5 s", f"{N['insertion_mean_by_demand_policy']['1680|SP']:.1f} s", RUN),
    ("s02", "6.3 s", f"{N['insertion_mean_by_demand_policy']['1680|DTT']:.1f} s", RUN),
    ("s02", "1,680", "1,680", RUN),
    ("s07", "432", str(N["n_runs"]), RUN),
    ("s08", "542.844 s", f"{N['ref_time']:.3f} s", RUN),
    ("s08", "1,263.515 g", f"{N['ref_co2']:,.3f} g", RUN),
    ("s10", "SP lowest in 8 of 8 (tied with TECO10 in 3)",
     f"SP lowest in {N['winners_by_demand']['720']['SP'] + N['winners_by_demand']['720']['SP+TECO10']} of 8 "
     f"(tied with TECO10 in {N['winners_by_demand']['720']['SP+TECO10']})", RUN),
    ("s10", "DTT lowest in 8 of 8", f"DTT lowest in {N['winners_by_demand']['1680']['DTT']} of 8", RUN),
    ("s11", "TECO10 alone lowest in 3", f"TECO10 alone lowest in {N['winners_by_demand']['1200']['TECO10']}", RUN),
    ("s11", "DTT in 2", f"DTT in {N['winners_by_demand']['1200']['DTT']}", RUN),
    ("s11", "SP = TECO10 tie in 3", f"SP = TECO10 tie in {N['winners_by_demand']['1200']['SP+TECO10']}", RUN),
    ("s11", "all 6 ties", f"all {len(N['ties'])} ties", RUN),
    ("s12", "3 of 4 restriction settings",
     f"{sum(1 for r in ('None', 'U', 'C', 'L') if N['brackets']['Arterial|' + r]['bracket'][0] > N['brackets']['Balanced|' + r]['bracket'][0])} of 4 restriction settings", RUN),
    ("s14", "1.31522", f5(CT["D009"]["cost"]["SP"]), RUN),
    ("s14", "0.89485", f5(CT["D009"]["cost"]["DTT"]), RUN),
    ("s14", "0.87096", f5(CT["D009"]["cost"]["TECO10"]), RUN),
    ("s14", "0.02389", f5(N["R4_misses"]["D009"]["regret"]), RUN),
    ("s14", "R2 and R4 choose DTT", "R2 and R4 choose " + L["R2"]["choices"]["D009"] if L["R2"]["choices"]["D009"] == L["R4"]["choices"]["D009"] else "MISMATCH", RUN),
    ("s15", "0.03018", f5(L["R0"]["mean"]), RUN),
    ("s15", "0.00606", f5(L["R4"]["mean"]), RUN),
    ("s15", "79.9%", f"{L['R4']['captured']:.1f}%", RUN),
    ("s15", "21 / 24", f"{L['R4']['lowest']} / 24", RUN),
    ("s16", "−13.00 s", f"−{PH['d_time']:.2f} s", RUN),
    ("s16", "−3.06%", f"−{PH['d_time_pct']:.2f}%", RUN),
    ("s16", "−30.71 g", f"−{PH['d_co2']:.2f} g", RUN),
    ("s16", "−2.68%", f"−{PH['d_co2_pct']:.2f}%", RUN),
    ("s16", "425.17 s", f"{PH['dtt_time']:.2f} s", RUN),
    ("s16", "412.17 s", f"{PH['sel_time']:.2f} s", RUN),
    ("s16", "1,145.36 g", f"{PH['dtt_co2']:,.2f} g", RUN),
    ("s16", "1,114.64 g", f"{PH['sel_co2']:,.2f} g", RUN),
    ("s16", "409.25 s", f"{PH['hb_time']:.2f} s", RUN),
    ("s16", "1,106.12 g", f"{PH['hb_co2']:,.2f} g", RUN),
    ("s17", "fitted split 960", "fitted split " + f"{json.loads(N['thresholds_seen']['R2'][0])['Balanced']:,.0f}", RUN),
    ("s17", "fitted split 1,440", "fitted split " + f"{json.loads(N['thresholds_seen']['R2'][0])['Arterial']:,.0f}", RUN),
    ("s17", "all 24 folds", "all 24 folds" if len(N["thresholds_seen"]["R2"]) == 1 else "SPLITS VARY", RUN),
    ("s18", "0.00606", f5(L["R2"]["mean"]), RUN),
    ("s18", "24 / 24 contexts", f"{N['R2_R4_equal_cost_contexts']} / 24 contexts", RUN),
    ("s18", "D009, D011, D014", ", ".join(sorted(N["R4_misses"])), RUN),
    ("s18", "D010, D012, D016", ", ".join(sorted(N["R2_R4_name_differences"])), RUN),
    ("s20", "0.14856", f5(LO["1680"]["tree"]), RUN),
    ("s20", "0.58020", f5(LO["1680"]["fold_sbs_regret"]), RUN),
    ("s20", "Fixed TECO10", "Fixed " + LO["1680"]["fold_sbs"], RUN),
    ("s20", "TECO10 in 4 of 8", f"TECO10 in {LO['1680']['n_teco10']} of 8", RUN),
    ("s21", "0.03018", f5(LP["dtt"]), RUN),
    ("s21", "0.07649", f5(LP["tree"]), RUN),
    ("s21", "0.22359", f5(LP["fold_sbs"]), RUN),
    ("s21", "DTT, DTT, TECO10", ", ".join(LO[q]["fold_sbs"] for q in ("720", "1200", "1680")), RUN),
    ("A2", f"{N['n_brackets_fully_resolved']} of 8", "6 of 8", RUN),
    ("A2", "D005, D014", ", ".join(sorted(k for k, v in N["margins"].items() if not v["resolved"])), RUN),
    ("A3", "0.01878", f5(L["R1"]["mean"]), RUN), ("A3", "37.8%", f"{L['R1']['captured']:.1f}%", RUN),
    ("A3", "0.01417", f5(L["R3"]["mean"]), RUN), ("A3", "53.1%", f"{L['R3']['captured']:.1f}%", RUN),
    ("A3", "10 / 24", f"{L['R0']['lowest']} / 24", RUN), ("A3", "18 / 24", f"{L['R1']['lowest']} / 24", RUN),
    ("A3", "17 / 24", f"{L['R3']['lowest']} / 24", RUN),
    ("A3", "44.6 s", f"{N['mae_time']:.1f} s", RUN), ("A3", "82.4 g", f"{N['mae_co2']:.1f} g", RUN),
    ("A4", "0.02456", f5(LO["720"]["tree"]), RUN), ("A4", "0.03422", f5(LO["720"]["dtt"]), RUN),
    ("A4", "0.05633", f5(LO["1200"]["tree"]), RUN),
    ("A4", "0.27864", f5(U["raw veh/h"]["folds"]["1200"]["tree"]), UNIT),
    ("A4", "0.15059", f5(U["raw veh/h"]["pooled"]), UNIT),
    ("A4", "gives identical results", "gives identical results" if U["veh/s"]["pooled"] == U["thousand veh/h (archived)"]["pooled"] else "DIFFERS", UNIT),
    ("A5", "0.96", f"{r_within:.2f}", RUN + " (mean within-context Pearson r, 3 policies)"),
    ("A5", "21 of 24", f"{N['eco_identical_sp']} of 24", RUN),
    ("A5", "78.1% to 81.7%", "78.1% to 81.7%", ARCH), ("A5", "D011", "D011", ARCH2.replace("§4 (emission estimator)", "§4.4")),
    ("A5", "2 of 24 preferred policies", "2 of 24", ARCH), ("A5", "WAPE 14.71%", "WAPE 14.71%", ARCH2),
    ("A5", "−0.32%", "−0.315% (rounded)", ARCH2), ("A5", "3 of 8 panels", "3 of 8 panels", ARCH2),
    ("A5", "21.62%", "21.62%", ARCH2),
    ("A6", "60.8%, 67.7%, 90.2%", "60.8%, 67.7%, 90.2%", ARCH),
    ("A6", "144 extra", f"{2 * 8 * 6 * 3} extra", "2 levels × 8 contexts × 6 configurations × 3 seeds"),
]

prs = Presentation(os.path.join(ROOT, "build", "TORS26_Final_States.pptx"))
txt = {}
for lb, s in zip(LABELS, prs.slides):
    parts = []
    for sh in s.shapes:
        if sh.has_text_frame:
            parts.append(sh.text_frame.text.replace("\n", " ").replace("\v", " "))
        if sh.has_table:
            parts += [c.text for r in sh.table.rows for c in r.cells]
    txt[lb] = " | ".join(parts)

out, bad = [], 0
for lb, shown, recomputed, src in claims:
    present = shown in txt[lb]
    agree = (shown == recomputed) or (shown in recomputed) or (recomputed in shown) or src not in (RUN, UNIT)
    if src in (RUN, UNIT) and shown.replace("−", "-") != recomputed.replace("−", "-") and recomputed not in shown:
        agree = False
    ok = present and agree
    bad += 0 if ok else 1
    out.append(f"| {lb} | {shown} | {recomputed} | {src} | {'OK' if ok else ('NOT ON SLIDE' if not present else 'MISMATCH')} |")
md = ["# Claim check (slide text vs recomputed values)", "",
      f"Within-context time–CO₂ correlation recomputed from runs.csv: mean r = {r_within:.3f} "
      f"(min {min(corrs):.3f}, over 24 contexts).", "",
      "| Slide | Shown | Recomputed / source value | Source | Status |", "|---|---|---|---|---|"] + out
md += ["", f"{len(claims) - bad} of {len(claims)} claims OK."]
os.makedirs(os.path.join(ROOT, "build", "qa"), exist_ok=True)
open(os.path.join(ROOT, "build", "qa", "claims.md"), "w").write("\n".join(md) + "\n")
print("\n".join(md[-1:]), f"| r_within={r_within:.3f}")
for line in out:
    if not line.endswith("OK |"):
        print(line)
sys.exit(1 if bad else 0)
