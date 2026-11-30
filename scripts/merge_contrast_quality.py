"""Assemble the quality results of the contrasts (user, 2026-11-30) into one results directory.

The contrast quality runs are one job per experiment and pair (scripts/plan_contrast_shards.py), in the
shards cq-1..5 (cloud: XA, XS1-XS5, XT, XC, XL, XM and DPXPlain's I1-I17 on IPUMS-CPS) and csq-1 (local:
XS6-XS15).  IPUMS-CPS is out of the paper (user, 2026-11-30), so the I pairs are left out.

* E2, E3, E6, E7 (accuracy) and E8: the raw CSVs of all jobs are concatenated into <out>/<exp>/raw/.
* E1: each pair's report directory is copied to <out>/e1/<pair>/, and the summaries are concatenated.

A pair run in more than one of the shards is taken from the LAST shard that has it (--shards order), so a rerun
overrides: cpx-1 reruns the contrasts whose grouping attribute has declared proxies (user, 2026-11-30).

Usage: python scripts/merge_contrast_quality.py [--out results_contrast] [--shards cq-1 ... csq-1 cpx-1]
                                                 [--exps e2 e3 e6 e7a e8 e1]
       python scripts/merge_contrast_quality.py --out results_alpha --shards alpha-1 apx-1 --exps e8
       then RESCORE_BASE=<out> python scripts/rescore_bruteforce.py <pairs>
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SHARDS = ROOT / "results_shards"
args = sys.argv[1:]
OUT = ROOT / (args[args.index("--out") + 1] if "--out" in args else "results_contrast")
def opt_list(flag: str, default: list[str]) -> list[str]:
    if flag not in args:
        return default
    i = args.index(flag) + 1
    out = []
    while i < len(args) and not args[i].startswith("--"):
        out.append(args[i]); i += 1
    return out


NAMES = opt_list("--shards", ["cq-1", "cq-2", "cq-3", "cq-4", "cq-5", "csq-1", "cpx-1"])
SUB = {"e2": "e2", "e3": "e3", "e6": "e6", "e7a": "e7", "e8": "e8", "e1": "e1"}  # job prefix -> output subdirectory
WANT = opt_list("--exps", list(SUB))
EXPS = {k: v for k, v in SUB.items() if k in WANT and k != "e1"}


def keep(pair: str) -> bool:
    return not (pair.startswith("I") or pair.startswith("IR"))


def jobs(prefix: str) -> list[tuple[str, Path]]:
    out: dict[str, Path] = {}
    for name in NAMES:  # a later shard overrides an earlier one for the same pair
        for d in sorted((SHARDS / name).glob(f"{prefix}-*")):
            pair = d.name[len(prefix) + 1:]
            if d.is_dir() and keep(pair) and (SHARDS / name / "done" / d.name).exists():
                out[pair] = d
    return sorted(out.items())


if OUT.exists():
    shutil.rmtree(OUT)
for prefix, sub in EXPS.items():
    js = [(p, d / sub / "raw") for p, d in jobs(prefix) if (d / sub / "raw").is_dir()]
    names = sorted({f.name for _, r in js for f in r.glob("*.csv")})
    (OUT / sub / "raw").mkdir(parents=True, exist_ok=True)
    for n in names:
        parts = [pd.read_csv(r / n) for _, r in js if (r / n).exists()]
        df = pd.concat(parts, ignore_index=True)
        df.to_csv(OUT / sub / "raw" / n, index=False)
        print(f"{prefix}: {n}: {len(parts)} pairs, {len(df)} rows")
summ = []
for pair, d in (jobs("e1") if "e1" in WANT else []):
    src = d / "e1" / pair
    if src.is_dir():
        shutil.copytree(src, OUT / "e1" / pair)
    if (d / "e1" / "summary.csv").exists():
        summ.append(pd.read_csv(d / "e1" / "summary.csv"))
if summ:
    pd.concat(summ, ignore_index=True).to_csv(OUT / "e1" / "summary.csv", index=False)
    print(f"e1: {len(summ)} pairs")
