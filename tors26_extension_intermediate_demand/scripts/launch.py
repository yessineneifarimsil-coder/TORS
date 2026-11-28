"""Extension launcher, to be run from the extension folder with the ORIGINAL project available:
    python scripts/launch.py --project /path/to/routing_corrections --stage replay   # D014 control first
    python scripts/launch.py --project /path/to/routing_corrections --stage campaign --jobs 4
Each run executes in a fresh process (as in development.py), writes into runs/<run_id>/ (a new directory, so
safe_execute never reads an old summary.json), and logs every attempt to logs/attempts.jsonl.
The mapping from a matrix row to the arguments of src.simulation.safe_execute must mirror development.py; it is
left as an explicit adapter (build_call) because development.py was not available when this script was written."""
import argparse, hashlib, importlib, inspect, json, os, platform, subprocess, sys, time
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED_RUNS_SHA = "352047846021381db597e6e74dbe30201cfbfe50c6b4920f14c6016963e6c215"
PINNED = {"python": "3.12.14", "sumo": "1.25.0", "numpy": "2.3.5", "pandas": "2.2.3", "sklearn": "1.8.0"}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def preflight(project):
    rep = {"python_path": sys.executable, "python": platform.python_version(), "platform": platform.platform()}
    runs = os.path.join(project, "analysis", "development_runs.csv")
    rep["development_runs_sha256"] = sha(runs)
    if rep["development_runs_sha256"] != EXPECTED_RUNS_SHA:
        sys.exit(f"STOP: development_runs.csv SHA mismatch {rep['development_runs_sha256']}")
    reg = json.load(open(os.path.join(project, "config", "development_registration.json")))
    rep["registration_keys"] = sorted(reg)[:50]
    for mod, key in (("numpy", "numpy"), ("pandas", "pandas"), ("sklearn", "sklearn"), ("libsumo", "sumo")):
        try:
            m = importlib.import_module(mod)
            rep[key] = getattr(m, "__version__", None) or (m.getVersion()[1] if hasattr(m, "getVersion") else "?")
        except Exception as e:  # noqa
            rep[key] = f"MISSING ({e})"
    rep["pinned"] = PINNED
    rep["version_mismatches"] = {k: rep.get(k) for k, v in PINNED.items() if not str(rep.get(k, "")).startswith(v)}
    json.dump(rep, open(os.path.join(H, "logs", "preflight.json"), "w"), indent=1)
    return rep


def build_call(row, project):
    """Return (args, kwargs) for src.simulation.safe_execute, mirroring development.py exactly. FILL IN by reading
    development.py: network files, signal plan, restriction (600-1200 s, speed ratio), 60-s observation window,
    measured cohort 600-2400 s, background profile, demand manifest, policy/allowance, output directory."""
    raise NotImplementedError("map matrix rows to safe_execute exactly as development.py does, then remove this line")


def one(row_json, project):
    row = json.loads(row_json)
    sys.path.insert(0, project)
    sim = importlib.import_module("src.simulation")
    args, kw = build_call(row, project)
    return sim.safe_execute(*args, **kw)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True); ap.add_argument("--stage", choices=["replay", "campaign"], required=True)
    ap.add_argument("--jobs", type=int, default=1); ap.add_argument("--child", default=None)
    a = ap.parse_args()
    os.makedirs(os.path.join(H, "logs"), exist_ok=True)
    if a.child:
        print(json.dumps(one(a.child, a.project), default=str)); return
    preflight(a.project)
    sys.path.insert(0, a.project)
    print("safe_execute signature:", inspect.signature(importlib.import_module("src.simulation").safe_execute))
    if a.stage == "replay":
        rows = json.load(open(os.path.join(H, "matrix", "replay_D014.json")))
    else:
        import csv
        rows = list(csv.DictReader(open(os.path.join(H, "matrix", "matrix_144.csv"))))
    done = set()
    logp = os.path.join(H, "logs", "attempts.jsonl")
    if os.path.exists(logp):
        done = {json.loads(l)["run_id"] for l in open(logp) if json.loads(l).get("status") == "validated"}
    pending = [r for r in rows if r["run_id"] not in done]
    procs = []
    while pending or procs:
        while pending and len(procs) < a.jobs:
            r = pending.pop(0)
            p = subprocess.Popen([sys.executable, __file__, "--project", a.project, "--stage", a.stage, "--child",
                                  json.dumps(r)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            procs.append((r, p, time.time()))
        for r, p, t0 in list(procs):
            if p.poll() is not None:
                out, err = p.communicate()
                rec = dict(run_id=r["run_id"], returncode=p.returncode, seconds=round(time.time() - t0, 1),
                           status=("ran" if p.returncode == 0 else "failed"), stdout=out[-4000:], stderr=err[-4000:])
                open(logp, "a").write(json.dumps(rec) + "\n")
                procs.remove((r, p, t0))
        time.sleep(1)
    print("finished; validate with scripts/validate_runs.py before analysis")


if __name__ == "__main__":
    main()
