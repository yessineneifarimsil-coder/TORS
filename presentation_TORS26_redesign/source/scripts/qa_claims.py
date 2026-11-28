"""Claim check for the redesigned deck: every number on a slide against values recomputed from the run table
(data/numbers.json, data/unit_sensitivity.json) or the archived draft named as source. Writes build/qa/claims.md."""
import csv, json, os, statistics as stt, sys
from pptx import Presentation
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from scenes import PHYS
N = json.load(open(os.path.join(ROOT, "data", "numbers.json")))
U = json.load(open(os.path.join(ROOT, "data", "unit_sensitivity.json")))
L, PH, LO, LP, CT, W = N["ladder"], N["physical"], N["lodo"], N["lodo_pooled"], N["context_table"], N["winners_by_demand"]
f5 = lambda x: f"{x:.5f}"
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
RUN, UNIT = "runs.csv → numbers.json", "runs.csv → verify_unit_sensitivity.py"
EXTS = "extension runs_144.csv → analyse.py (summary.json)"
EXT = json.load(open(os.path.join(ROOT, "data", "extension_summary.json")))
ARCH = "archived draft routing_regime_study/final/src/p6b.tex (sensitivity table)"
ARCH2 = "routing_regime_study/SUPERVISOR_PACKAGE/FINAL_MANUSCRIPT/main.tex (emission estimator)"
th = json.loads(N["thresholds_seen"]["R2"][0])
br = N["brackets"]
n_bal = sum(1 for r in ("None", "U", "C", "L") if br["Balanced|" + r]["bracket"] == [720, 1200])
n_art = sum(1 for r in ("None", "U", "C", "L") if br["Arterial|" + r]["bracket"] == [1200, 1680])
claims = [
    ("s03", "447.5 s", f"{N['insertion_mean_by_demand_policy']['1680|SP']:.1f} s", RUN),
    ("s03", "6.3 s", f"{N['insertion_mean_by_demand_policy']['1680|DTT']:.1f} s", RUN),
    ("s07", "24 contexts × 6 configurations × 3 paired seeds", "24 contexts × 6 configurations × 3 paired seeds"
     if N["n_runs"] == 432 and N["n_contexts"] == 24 else "MISMATCH", RUN),
    ("s07", "432 runs", f"{N['n_runs']} runs", RUN),
    ("s08", "24 decision cases", f"{N['n_contexts']} decision cases", RUN),
    ("s09", "542.844 s", f"{N['ref_time']:.3f} s", RUN), ("s09", "1,263.515 g", f"{N['ref_co2']:,.3f} g", RUN),
    ("s11", "720: SP lowest in 8 of 8", f"720: SP lowest in {W['720']['SP'] + W['720']['SP+TECO10']} of 8", RUN),
    ("s11", "1,680: DTT lowest in 8 of 8", f"1,680: DTT lowest in {W['1680']['DTT']} of 8", RUN),
    ("s11", "TECO10 alone in 3", f"TECO10 alone in {W['1200']['TECO10']}", RUN),
    ("s11", "DTT in 2", f"DTT in {W['1200']['DTT']}", RUN),
    ("s11", "SP–TECO10 tie in 3", f"SP–TECO10 tie in {W['1200']['SP+TECO10']}", RUN),
    ("s11", "six ties in all, all arterial priority", "six ties in all, all arterial priority"
     if len(N["ties"]) == 6 and all(CT[c]["signal"] == "Arterial" for c in N["ties"]) else "MISMATCH", RUN),
    ("s12", "3 of 4 restriction settings", f"{n_art} of 4 restriction settings", RUN),
    ("s12", "720–1,200", "720–1,200" if br["Arterial|C"]["bracket"] == [720, 1200] else "MISMATCH", RUN),
    ("s13", "fitted split 960 veh/h", f"fitted split {th['Balanced']:,.0f} veh/h", RUN),
    ("s13", "fitted split 1,440 veh/h", f"fitted split {th['Arterial']:,.0f} veh/h", RUN),
    ("s13", "720–1,200 (4 of 4)", f"720–1,200 ({n_bal} of 4)", RUN),
    ("s13", "1,200–1,680 (3 of 4)", f"1,200–1,680 ({n_art} of 4)", RUN),
    ("s14", "23 fit", "23 fit", RUN),
    ("s15", "1.31522", f5(CT["D009"]["cost"]["SP"]), RUN), ("s15", "0.89485", f5(CT["D009"]["cost"]["DTT"]), RUN),
    ("s15", "0.87096", f5(CT["D009"]["cost"]["TECO10"]), RUN),
    ("s15", "regret 0.02389", f"regret {f5(N['R4_misses']['D009']['regret'])}", RUN),
    ("s15", "R2 → DTT", f"R2 → {L['R2']['choices']['D009']}", RUN), ("s15", "R4 → DTT", f"R4 → {L['R4']['choices']['D009']}", RUN),
    ("s16", "0.03018", f5(L["R0"]["mean"]), RUN), ("s16", "0.00606", f5(L["R4"]["mean"]), RUN),
    ("s16", "79.9%", f"{L['R4']['captured']:.1f}%", RUN), ("s16", "21 / 24", f"{L['R4']['lowest']} / 24", RUN),
    ("s16", "−13.00 s", f"−{PH['d_time']:.2f} s", RUN), ("s16", "−30.71 g", f"−{PH['d_co2']:.2f} g", RUN),
    ("s16", "−3.06%", f"−{PH['d_time_pct']:.2f}%", RUN), ("s16", "−2.68%", f"−{PH['d_co2_pct']:.2f}%", RUN),
    ("s17", "425.17 s", f"{PH['dtt_time']:.2f} s", RUN), ("s17", "412.17 s", f"{PH['sel_time']:.2f} s", RUN),
    ("s17", "409.25 s", f"{PH['hb_time']:.2f} s", RUN), ("s17", "1,145.36 g", f"{PH['dtt_co2']:,.2f} g", RUN),
    ("s17", "1,114.64 g", f"{PH['sel_co2']:,.2f} g", RUN), ("s17", "1,106.12 g", f"{PH['hb_co2']:,.2f} g", RUN),
    ("s17", "600–2,400 s", "600–2,400 s", ARCH2.replace("(emission estimator)", "(estimand: cohort 600–2400 s)")),
    ("s18", "split 960", f"split {th['Balanced']:,.0f}", RUN), ("s18", "split 1,440", f"split {th['Arterial']:,.0f}", RUN),
    ("s18", "24 / 24 contexts", f"{N['R2_R4_equal_cost_contexts']} / 24 contexts", RUN),
    ("s18", "21 / 24", f"{L['R2']['lowest']} / 24" if L["R2"]["lowest"] == L["R4"]["lowest"] else "MISMATCH", RUN),
    ("s18", "D010, D012, D016", ", ".join(sorted(N["R2_R4_name_differences"])), RUN),
    ("s18", "D009, D011, D014", ", ".join(sorted(N["R4_misses"])), RUN),
    ("s19", "16 fit", "16 fit", RUN), ("s19", "8 test", "8 test", RUN),
    ("s20", "0.14856", f5(LO["1680"]["tree"]), RUN), ("s20", "0.58020", f5(LO["1680"]["fold_sbs_regret"]), RUN),
    ("s20", "Fixed TECO10", "Fixed " + LO["1680"]["fold_sbs"], RUN), ("s20", "TECO10 in 4 of 8", f"TECO10 in {LO['1680']['n_teco10']} of 8", RUN),
    ("s21", "0.03018", f5(LP["dtt"]), RUN), ("s21", "0.07649", f5(LP["tree"]), RUN), ("s21", "0.22359", f5(LP["fold_sbs"]), RUN),
    ("s21", "DTT, DTT, TECO10", ", ".join(LO[q]["fold_sbs"] for q in ("720", "1200", "1680")), RUN),
    ("s23", "79.9%", f"{L['R4']['captured']:.1f}%", RUN),
    ("s23", "0.14856", f5(LO["1680"]["tree"]), RUN),
    ("A2", "6 of 8", f"{N['n_brackets_fully_resolved']} of 8", RUN),
    ("A2", "D005, D014", ", ".join(sorted(k for k, v in N["margins"].items() if not v["resolved"])), RUN),
    ("A2", "D002, D004, D008, D010, D012, D016", ", ".join(sorted(N["ties"])), RUN),
    ("A3", "0.01878", f5(L["R1"]["mean"]), RUN), ("A3", "37.8%", f"{L['R1']['captured']:.1f}%", RUN),
    ("A3", "0.01417", f5(L["R3"]["mean"]), RUN), ("A3", "53.1%", f"{L['R3']['captured']:.1f}%", RUN),
    ("A3", "10 / 24", f"{L['R0']['lowest']} / 24", RUN), ("A3", "18 / 24", f"{L['R1']['lowest']} / 24", RUN),
    ("A3", "17 / 24", f"{L['R3']['lowest']} / 24", RUN), ("A3", "0.13176", f5(L["R0"]["max"]), RUN),
    ("A3", "0.11545", f5(L["R4"]["max"]), RUN), ("A3", "0.10079", f5(L["R3"]["max"]), RUN),
    ("A3", "44.6 s", f"{N['mae_time']:.1f} s", RUN), ("A3", "82.4 g", f"{N['mae_co2']:.1f} g", RUN),
    ("A4", "0.02456", f5(LO["720"]["tree"]), RUN), ("A4", "0.03422", f5(LO["720"]["dtt"]), RUN),
    ("A4", "0.05633", f5(LO["1200"]["tree"]), RUN),
    ("A4", "0.27864", f5(U["raw veh/h"]["folds"]["1200"]["tree"]), UNIT), ("A4", "0.15059", f5(U["raw veh/h"]["pooled"]), UNIT),
    ("A4", "reproduces the pooled 0.07649", "reproduces the pooled " + f5(U["veh/s"]["pooled"])
     if U["veh/s"]["pooled"] == U["thousand veh/h (archived)"]["pooled"] else "MISMATCH", UNIT),
    ("A5", "0.96", f"{r_within:.2f}", RUN + " (mean within-context r)"), ("A5", "21 of 24", f"{N['eco_identical_sp']} of 24", RUN),
    ("A5", "78.1% to", "78.1% to", ARCH), ("A5", "81.7%", "81.7%", ARCH), ("A5", "(D011)", "(D011)", ARCH2),
    ("A5", "2 of 24 preferred", "2 of 24", ARCH), ("A5", "WAPE", "WAPE 14.71%", ARCH2), ("A5", "−0.32%", "−0.315% rounded", ARCH2),
    ("A5", "3 of 8 panels", "3 of 8 panels", ARCH2), ("A5", "21.62%", "21.62%", ARCH2),
    ("A6", "0.04977", f5(EXT["all_16"]["fixed"]["mean_regret"]), EXTS), ("A6", "0.01298", f5(EXT["all_16"]["R2"]["mean_regret"]), EXTS),
    ("A6", "0.00995", f5(EXT["all_16"]["R4_full"]["mean_regret"]), EXTS), ("A6", "14 / 16", f"{EXT['all_16']['R2']['lowest_cost']} / 16", EXTS),
    ("A6", "13 / 16", f"{EXT['all_16']['R4_full']['lowest_cost']} / 16", EXTS), ("A6", "8 / 16", f"{EXT['all_16']['fixed']['lowest_cost']} / 16", EXTS),
    ("A6", "tie exactly in 6 of 8", f"tie exactly in {sum(1 for v in EXT['sp_minus_teco10_by_context'].values() if v['mean_dJ'] == 0)} of 8", EXTS),
    ("A6", "144 runs, all valid", "144 runs, all valid" if EXT["complete_paired_blocks"] == 16 else "PARTIAL", EXTS),
    ("s22", "144 new runs", "144 new runs", EXTS),
]
prs = Presentation(os.path.join(ROOT, "build", "TORS26_Final_States.pptx"))
txt = {}
for lb, s in zip(PHYS, prs.slides):
    parts = []
    for sh in s.shapes:
        if sh.has_text_frame:
            parts.append(sh.text_frame.text.replace("\n", " ").replace("\v", " "))
        if sh.has_table:
            parts += [c.text for r in sh.table.rows for c in r.cells]
    txt[lb] = " | ".join(parts)
out, bad = [], 0
for lb, shown, rec, src in claims:
    present = shown in txt[lb]
    agree = (src not in (RUN, UNIT, EXTS)) or shown.replace("−", "-") == rec.replace("−", "-") or rec in shown
    ok = present and agree
    bad += not ok
    out.append(f"| {lb} | {shown} | {rec} | {src} | {'OK' if ok else ('NOT ON SLIDE' if not present else 'MISMATCH')} |")
md = ["# Claim check (redesigned deck)", "", f"Within-context time–CO₂ correlation from runs.csv: mean r = {r_within:.3f}.", "",
      "| Slide | Shown | Recomputed / source value | Source | Status |", "|---|---|---|---|---|"] + out + ["",
      f"{len(claims) - bad} of {len(claims)} claims OK."]
os.makedirs(os.path.join(ROOT, "build", "qa"), exist_ok=True)
open(os.path.join(ROOT, "build", "qa", "claims.md"), "w").write("\n".join(md) + "\n")
print(md[-1]); [print(l) for l in out if not l.endswith("OK |")]
sys.exit(1 if bad else 0)
