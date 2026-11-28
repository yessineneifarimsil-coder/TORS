"""Compare the D014 replay (seed 8101) with the historical summaries and development_runs.csv. Writes
results/replay_D014_comparison.json and .md."""
import csv, glob, gzip, json, math, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(os.path.dirname(H), "routing_corrections")
batch = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob(os.path.join(P, "results", "extension_replay_D014_*")))[-1]
canon = {(r["context"], r["setting"], r["seed"]): r for r in csv.DictReader(open(os.path.join(P, "analysis", "development_runs.csv")))}
SET = {"D014__s8101__SP": "SP", "D014__s8101__DTT": "DTT", "D014_a10__s8101__TECO": "TECO10"}
keys = ["n", "time_s", "co2_g", "p95_s", "insertion_mean_s", "insertion_max_s", "co2_total_g", "journey_total_s", "waiting_mean_s"]
out, worst = {}, 0.0
for rid, setting in SET.items():
    new = json.load(open(os.path.join(batch, rid, "summary.json")))
    old = json.load(open(os.path.join(P, "results", "development", rid, "summary.json")))
    c = canon[("D014", setting, "8101")]
    d = {}
    for blk in ("primary", "background", "network_cohort", "all_vehicles"):
        for k in keys:
            a, b = new[blk][k], old[blk][k]
            d[f"{blk}.{k}"] = dict(replay=a, historical=b, abs_diff=abs(a - b))
            worst = max(worst, abs(a - b))
    for k in ("valid", "teleports", "collisions", "all_requests", "all_completed", "demand_sha256", "route_counts"):
        d[k] = dict(replay=new[k], historical=old[k], equal=new[k] == old[k])
    d["missing"] = dict(replay=len(new["missing"]), historical=len(old["missing"]))
    for k in ("mass_relative_error", "max_formula_relative_error"):
        d[f"observer.{k}"] = dict(replay=new["observer"][k], historical=old["observer"][k])
    d["canonical_csv"] = {k: dict(replay=new["primary"][m], csv=float(c[k]), abs_diff=abs(new["primary"][m] - float(c[k])))
                          for k, m in (("n", "n"), ("time_s", "time_s"), ("co2_g", "co2_g"), ("p95_s", "p95_s"),
                                       ("insertion_s", "insertion_mean_s"))}
    worst = max(worst, max(v["abs_diff"] for v in d["canonical_csv"].values()))
    # trip-level comparison
    tr = lambda base: {x["id"]: x for x in csv.DictReader(gzip.open(os.path.join(base, rid, "trips.csv.gz"), "rt"))}
    tn, to = tr(batch), tr(os.path.join(P, "results", "development"))
    tdiff = max((abs(float(tn[i][k]) - float(to[i][k])) for i in to for k in ("journey_s", "co2_g", "insertion_s")), default=0)
    d["trips"] = dict(same_ids=set(tn) == set(to), same_routes=all(tn[i]["route"] == to[i]["route"] for i in to),
                      max_abs_diff_journey_co2_insertion=tdiff)
    out[rid] = d
ok = all(out[r][k]["equal"] for r in out for k in ("valid", "teleports", "collisions", "all_completed", "demand_sha256", "route_counts")) \
    and all(out[r]["trips"]["same_ids"] and out[r]["trips"]["same_routes"] for r in out) and worst < 1e-6
res = dict(batch=os.path.basename(batch), reproduced=ok, worst_abs_diff_summary_and_csv=worst, runs=out)
os.makedirs(os.path.join(H, "results"), exist_ok=True)
json.dump(res, open(os.path.join(H, "results", "replay_D014_comparison.json"), "w"), indent=1)
L = [f"# D014 replay (seed 8101), batch `{res['batch']}`", "", f"Reproduced: **{ok}**; largest absolute difference "
     f"against historical summaries and development_runs.csv: {worst:.3g}.", "",
     "| Run | n | time (s/veh) | CO2 (g/veh) | P95 (s) | mean insertion (s) | completed / requests | teleports | collisions | same routes per trip |",
     "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
for rid, d in out.items():
    g = lambda k: d[f"primary.{k}"]["replay"]
    L.append(f"| {rid} | {g('n'):.0f} | {g('time_s'):.6f} | {g('co2_g'):.6f} | {g('p95_s'):.1f} | {g('insertion_mean_s'):.4f} | "
             f"{d['all_completed']['replay']} / {d['all_requests']['replay']} | {d['teleports']['replay']} | {d['collisions']['replay']} | {d['trips']['same_routes']} |")
open(os.path.join(H, "results", "replay_D014_comparison.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
