"""Split the contrast and IPUMS-CPS runs (user, 2026-11-30) into cloud shards.

Running time (shards ct-<n>, CONFIG=configs/experiments_contrast.yaml): one job per point -- E4 one (pair, sweep,
value), E7t / E7t7 one (pair, |Attrs|), E5 one pair -- so that no single job dominates the makespan; every method of
a point runs in one process, on one machine.  Job lengths are estimated from the earlier full run (results_full,
results_toptau) per dataset and point, with the methods and sweeps of experiments_contrast.yaml (IPUMS-CPS as
ACSIncome).  Jobs are assigned longest first to the shard whose 4 slots finish earliest.

Quality (shards cq-<n>, same config): one job per experiment and pair (E1, E2, E3, E6, E7a, E8), weighted by the
size of the dataset.

Usage: python scripts/plan_contrast_shards.py <n_timing_shards> <n_quality_shards> <prefix> PAIR ...
       (writes scripts/shards/<prefix>t-<n>.jobs and <prefix>q-<n>.jobs)
"""
import heapq
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pqde.experiments.e7_attributes import attribute_pool, sizes  # noqa: E402
from pqde.pairs import resolve_pair  # noqa: E402
from pqde.views import enumerate_views  # noqa: E402

N_T, N_Q, PREFIX = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
PAIRS = sys.argv[4:]
SLOTS = 4
CFG = yaml.safe_load(open("configs/experiments_contrast.yaml"))
METHODS = CFG["defaults"]["runtime_methods"]
NON_EXH = [m for m in METHODS if not m.startswith("EXH_")]
K7 = CFG["e7"]["k7_methods"]
PROXY = {"ipums": "acsincome"}  # datasets without an earlier full run


def cost(d):
    return np.where(d.get("inferred", False) == True, 60.0, d["total_s"])  # noqa: E712


def table(d, keys):
    d = d.assign(c=cost(d))
    per = d.groupby(["dataset", "pair"] + keys)["c"].sum().reset_index()
    return per.groupby(["dataset"] + keys)["c"].median() / 3600


e4 = pd.read_csv("results_full/e4/raw/runtime.csv", low_memory=False)
tt = pd.read_csv("results_toptau/e4/raw/runtime.csv", low_memory=False)
e4 = pd.concat([e4[(e4.sweep == "k") & e4.method.isin(METHODS)],
                e4[(e4.sweep != "k") & e4.method.isin(NON_EXH)],
                tt[(tt.sweep == "k") & (tt.method == "EXH_TOPTAU")]])
e4["value"] = e4["value"].map(lambda v: str(int(float(v))) if float(v).is_integer() else str(float(v)))
E4 = table(e4, ["sweep", "value"])
e7 = pd.read_csv("results_full/e7/raw/runtime.csv")
E7 = table(e7[e7.method.isin(METHODS)], ["value"])
e77 = pd.read_csv("results_full/e7/raw/runtime_k7.csv")
E77 = table(e77[e77.method.isin(K7)], ["value"])
e5 = pd.read_csv("results_full/e5/raw/default_point.csv")
E5 = table(e5[e5.method.isin(METHODS)], [])


def est(tab, ds, *key):
    ds = PROXY.get(ds, ds)
    try:
        return float(tab.loc[(ds,) + key])
    except KeyError:
        sub = tab.loc[ds] if ds in tab.index.get_level_values(0) else tab
        return float(sub.median()) if len(sub) else 0.1


def num(v) -> str:
    try:
        f = float(v)
        return str(int(f)) if f.is_integer() else str(f)
    except (TypeError, ValueError):
        return str(v)


timing, quality = [], []
QW = {"adult": 1.0, "acsincome": 8.0, "tax": 2.0, "compas": 0.5, "law": 0.5, "meps": 0.7, "ipums": 6.0}
EW = {"e1": 0.3, "e2": 1.0, "e3": 0.6, "e6": 1.0, "e7a": 1.5, "e8": 1.5}
for pid in PAIRS:
    pair = resolve_pair(pid)
    ds = pair.dataset.name
    n_full = len(enumerate_views(pair.dataset))
    for sweep, values in CFG["e4"]["sweeps"].items():
        values = list(values) + (CFG["e4"].get("extra_data_fraction", {}).get(ds, []) if sweep == "data_fraction" else [])
        seen = set()
        for v in values:
            if sweep == "tau":  # capped at |P|: one job per distinct capped value
                capped = n_full if str(v) == "all" else min(int(v), n_full)
                if capped in seen:
                    continue
                seen.add(capped)
            timing.append((est(E4, ds, sweep, num(v)), f"e4 {pid} {sweep} {num(v)}"))
    timing.append((est(E5, ds), f"e5 {pid}"))
    for m in sizes(attribute_pool(pair), CFG["e7"]):
        timing.append((est(E7, ds, m), f"e7t {pid} - {m}"))
        timing.append((est(E77, ds, m), f"e7t7 {pid} - {m}"))
    for exp, w in EW.items():
        quality.append((QW.get(ds, 1.0) * w, f"{exp} {pid}"))


def assign(jobs, n):
    """Longest first, each job to the shard whose earliest-free slot finishes it first (4 slots, file order)."""
    shards = [{"slots": [0.0] * SLOTS, "jobs": []} for _ in range(n)]
    for h, line in sorted(jobs, key=lambda j: -j[0]):
        s = min(shards, key=lambda x: (x["slots"][0] + h, len(x["jobs"])))
        t = heapq.heappop(s["slots"])
        heapq.heappush(s["slots"], t + h)
        s["jobs"].append((h, line))
    return shards


out = Path("scripts/shards")
for kind, jobs, n in (("t", timing, N_T), ("q", quality, N_Q)):
    if not n:
        continue
    shards = assign(jobs, n)
    for i, s in enumerate(shards, 1):
        with open(out / f"{PREFIX}{kind}-{i}.jobs", "w") as f:
            f.write(f"# Contrast and IPUMS-CPS run (user, 2026-11-30), {'running time' if kind == 't' else 'quality'};"
                    f" CONFIG=configs/experiments_contrast.yaml.\n")
            unit = "h (estimated, 4 jobs at a time)" if kind == "t" else "(relative weight)"
            f.write(f"# Estimated makespan {max(s['slots']):.1f} {unit}; {len(s['jobs'])} jobs, longest first.\n")
            for _, line in s["jobs"]:
                f.write(line + "\n")
    tot = sum(h for h, _ in jobs)
    print(f"{kind}: {len(jobs)} jobs, {tot:.0f} estimated ({"hours" if kind == "t" else "relative weight"}) in all, makespan "
          f"{max(max(s['slots']) for s in shards):.1f} over {n} shards")
