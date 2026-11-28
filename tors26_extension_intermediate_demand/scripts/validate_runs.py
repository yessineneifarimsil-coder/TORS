"""Collect the 144 campaign summaries into results/runs_144.csv with execution status and validity checks."""
import csv, json, os, math, collections
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(os.path.dirname(H), "routing_corrections")
B = os.path.join(P, "results", "extension_intermediate_demand")
ctl = json.load(open(os.path.join(H, "inputs_package", "verification", "controle_avant_simulation.json")))["new_generated_demand_sha256"]
matrix = list(csv.DictReader(open(os.path.join(H, "matrix", "matrix_144.csv"))))
eng = {"SP": "SP", "DTT": "DTT", "TECO10": "TECO"}
rows, problems = [], []
for m in matrix:
    rid = f"{m['base_context']}{'_a10' if m['policy'] == 'TECO10' else ''}__s{m['seed']}__{eng[m['policy']]}"
    s = json.load(open(os.path.join(B, rid, "summary.json")))
    c = s["context"]
    chk = dict(context_ok=(c["base_context"], c["q"], c["location"], c["signal"], c["ratio"], c["bg"]) ==
               (m["base_context"], int(m["demand"]), m["restr"], m["signal"], float(m["speed_ratio"]), 200),
               demand_sha_ok=s["demand_sha256"] == ctl[os.path.basename(m["demand_manifest"])],
               complete=(not s["missing"]) and s["all_completed"] == s["all_requests"],
               no_teleport_collision=s["teleports"] == 0 and s["collisions"] == 0,
               mass_ok=s["observer"]["mass_relative_error"] < 0.01, formula_ok=s["observer"]["max_formula_relative_error"] < 1e-4,
               finite=all(math.isfinite(s["primary"][k]) for k in ("time_s", "co2_g", "p95_s", "insertion_mean_s")))
    status = "validated" if s["valid"] and all(chk.values()) else "invalid"
    if status != "validated":
        problems.append((rid, chk))
    pr = s["primary"]
    rows.append(dict(run_id=rid, matrix_run_id=m["run_id"], base_context=m["base_context"], demand=m["demand"], restr=m["restr"],
                     signal=m["signal"], policy=m["policy"], seed=m["seed"], n_primary=pr["n"], time=pr["time_s"], co2=pr["co2_g"],
                     p95=pr["p95_s"], ins=pr["insertion_mean_s"], ins_max=pr["insertion_max_s"], requests=s["all_requests"],
                     completed=s["all_completed"], teleports=s["teleports"], collisions=s["collisions"],
                     mass_rel_err=s["observer"]["mass_relative_error"], formula_rel_err=s["observer"]["max_formula_relative_error"],
                     demand_sha256=s["demand_sha256"], elapsed_s=round(s["elapsed_s"], 2), status=status))
blk = collections.defaultdict(set)
for r in rows:
    blk[(r["base_context"], r["seed"])].add(r["n_primary"])
inconsistent = [k for k, v in blk.items() if len(v) != 1]
assert len({r["run_id"] for r in rows}) == 144
with open(os.path.join(H, "results", "runs_144.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
rep = dict(runs=len(rows), validated=sum(r["status"] == "validated" for r in rows), contexts=len({r["base_context"] for r in rows}),
           seeds=sorted({r["seed"] for r in rows}), policies=sorted({r["policy"] for r in rows}),
           paired_blocks=len(blk), blocks_with_unequal_cohort=inconsistent, problems=problems)
json.dump(rep, open(os.path.join(H, "results", "validation_144.json"), "w"), indent=1)
print(json.dumps(rep))
