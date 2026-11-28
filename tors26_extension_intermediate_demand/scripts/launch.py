"""Extension launcher (pinned environment: Python 3.12.14, SUMO/libsumo 1.25.0, NumPy 2.3.5).
    python scripts/launch.py --stage replay   [--batch NAME]          # D014, seed 8101, SP/DTT/TECO10
    python scripts/launch.py --stage campaign [--batch NAME] --workers 4
Calls routing_corrections' src.simulation.safe_execute((context, seed, policy, batch, "libsumo")) exactly as
development.py does: ProcessPoolExecutor with a spawn context and max_tasks_per_child=1 (one fresh process per run).
safe_execute returns an existing summary.json of the same batch, so every first run uses a new batch name; a rerun
with the same batch reuses only summaries whose inputs (context, seed, policy, demand SHA, network SHA) match.
Every attempt is appended to logs/attempts_<stage>.jsonl."""
import argparse, concurrent.futures, csv, datetime, hashlib, json, multiprocessing, os, platform, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT = os.path.join(os.path.dirname(H), "routing_corrections")
EXPECTED_RUNS_SHA = "352047846021381db597e6e74dbe30201cfbfe50c6b4920f14c6016963e6c215"
PINNED = {"python": "3.12.14", "sumo": "SUMO 1.25.0", "numpy": "2.3.5", "pandas": "2.2.3", "sklearn": "1.8.0"}
SPLIT = "extension_intermediate_demand"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def preflight():
    import numpy, pandas, sklearn, libsumo
    reg = json.load(open(os.path.join(PROJECT, "config", "development_registration.json")))
    rep = dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), python_path=sys.executable,
               python=platform.python_version(), platform=platform.platform(), numpy=numpy.__version__,
               pandas=pandas.__version__, sklearn=sklearn.__version__, sumo=libsumo.getVersion()[1],
               development_runs_sha256=sha(os.path.join(PROJECT, "analysis", "development_runs.csv")),
               network_matches_registration=reg["network_sha256"] == sha(os.path.join(PROJECT, "network", "network.net.xml")),
               code_matches_registration={f: h == sha(os.path.join(PROJECT, f)) for f, h in reg["code_hashes"].items()})
    rep["version_mismatches"] = {k: rep[k] for k, v in PINNED.items() if rep[k] != v}
    ok = (rep["development_runs_sha256"] == EXPECTED_RUNS_SHA and rep["network_matches_registration"]
          and all(rep["code_matches_registration"].values()) and not rep["version_mismatches"])
    rep["ok"] = ok
    return rep


def build_call(row, batch):
    """Matrix/replay row -> the task tuple development.py passes to safe_execute."""
    p = row["policy"]
    engine = {"SP": "SP", "DTT": "DTT", "TECO10": "TECO"}[p]
    if row.get("replay_context"):                      # D014: the historical summary's context, unchanged
        ctx = dict(row["replay_context"])
    else:
        r = row["restr"]
        ctx = {"id": row["base_context"] + ("_a10" if p == "TECO10" else ""), "base_context": row["base_context"],
               "q": int(row["demand"]), "bg": int(row["background_veh_h_per_stream"]), "location": r,
               "ratio": 1.0 if r == "None" else 0.35, "signal": row["signal"], "allowance": 0.10, "split": SPLIT}
    return (ctx, int(row["seed"]), engine, batch, "libsumo")


def _run(task):
    sys.path.insert(0, PROJECT)
    os.chdir(PROJECT)
    from src.simulation import safe_execute
    return safe_execute(task)


def rows_for(stage):
    if stage == "replay":
        rows = json.load(open(os.path.join(H, "matrix", "replay_D014.json")))
        for r in rows:
            hist = json.load(open(os.path.join(PROJECT, "results", "development", r["run_id"], "summary.json")))
            r["replay_context"] = hist["context"]
        return rows
    return list(csv.DictReader(open(os.path.join(H, "matrix", "matrix_144.csv"))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["replay", "campaign"], required=True)
    ap.add_argument("--batch", default=None)
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    os.makedirs(os.path.join(H, "logs"), exist_ok=True)
    pf = preflight()
    json.dump(pf, open(os.path.join(H, "logs", f"preflight_{a.stage}.json"), "w"), indent=1)
    if not pf["ok"]:
        sys.exit(f"STOP: preflight failed {json.dumps(pf, indent=1)}")
    batch = a.batch or (f"extension_replay_D014_{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%SZ}"
                        if a.stage == "replay" else SPLIT)
    rows = rows_for(a.stage)
    tasks = [build_call(r, batch) for r in rows]
    ids = [f"{t[0]['id']}__s{t[1]}__{t[2]}" for t in tasks]
    assert len(set(ids)) == len(ids)
    log = os.path.join(H, "logs", f"attempts_{a.stage}.jsonl")
    with concurrent.futures.ProcessPoolExecutor(max_workers=a.workers, mp_context=multiprocessing.get_context("spawn"),
                                                max_tasks_per_child=1) as pool:
        for rid, task, res in zip(ids, tasks, pool.map(_run, tasks)):
            rec = dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), run_id=rid,
                       batch=batch, valid=bool(res.get("valid")), error=(res.get("error") or "")[-2000:],
                       demand_sha256=res.get("demand_sha256"), elapsed_s=res.get("elapsed_s"))
            open(log, "a").write(json.dumps(rec) + "\n")
    print(f"batch {batch}: {len(tasks)} runs submitted; see {log}")


if __name__ == "__main__":
    main()
