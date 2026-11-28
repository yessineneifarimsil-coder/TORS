"""Build the 144-run matrix (16 contexts x 3 policies x 3 seeds) and the 3-run D014 replay list."""
import csv, json, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENG = {"SP": ("SP", None), "DTT": ("DTT", None), "TECO10": ("TECO", 0.10)}
rows, n = [], 0
for q in (1080, 1320):
    for r in ("None", "U", "C", "L"):
        for s in ("Balanced", "Arterial"):
            n += 1
            ctx = f"E{n:03d}"
            for seed in (8201, 8202, 8203):
                for p in ("SP", "DTT", "TECO10"):
                    ep, al = ENG[p]
                    rows.append(dict(run_id=f"{ctx}{'_a10' if p == 'TECO10' else ''}__s{seed}__{ep}", base_context=ctx,
                                     demand=q, restr=r, speed_ratio=(1.0 if r == "None" else 0.35), signal=s,
                                     background_veh_h_per_stream=200, policy=p, engine_policy=ep, allowance=al,
                                     seed=seed, demand_manifest=f"demand/q{q}_b200_s{seed}.json"))
assert len(rows) == 144 and len({r["run_id"] for r in rows}) == 144
assert len({r["base_context"] for r in rows}) == 16 and len({r["demand_manifest"] for r in rows}) == 6
with open(os.path.join(H, "matrix", "matrix_144.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
replay = [dict(run_id=i, base_context="D014", demand=1200, restr="C", speed_ratio=0.35, signal="Arterial",
               background_veh_h_per_stream=200, policy=p, engine_policy=ENG[p][0], allowance=ENG[p][1], seed=8101,
               demand_manifest="demand/q1200_b200_s8101.json", hist_n=611, hist_time=t, hist_co2=e, hist_p95=p95)
          for i, p, t, e, p95 in (("D014__s8101__SP", "SP", 423.294599, 1193.598741, 487.0),
                                  ("D014__s8101__DTT", "DTT", 426.186579, 1122.701438, 822.0),
                                  ("D014_a10__s8101__TECO", "TECO10", 363.512275, 970.938314, 657.5))]
json.dump(replay, open(os.path.join(H, "matrix", "replay_D014.json"), "w"), indent=1)
print("144 runs, 16 contexts, 6 demand manifests; D014 replay: 3 runs")
