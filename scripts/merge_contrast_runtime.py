"""Assemble the running-time results of the contrasts (user, 2026-11-30) from the shard branches.

The jobs ran one per point (scripts/plan_contrast_shards.py) on the cloud shards ct-1..22 (contrasts and DPXPlain's
I1-I17 on IPUMS-CPS) and cst-1..14 (XS6-XS15; cst-9..14 took over the unfinished jobs of cst-3 and cst-4).  Each
shard pushed results_shards/<shard>/ to claude/git-repo-experiments-f0705v-<shard>.  This script reads the raw CSVs
straight from those branches (no checkout), keeps only job directories that have a done marker (a shard can hold
partial outputs of a job that the rebalance moved elsewhere), leaves out IPUMS-CPS (I1-I17; user, 2026-11-30), and
concatenates the raw files into <out>/e4/raw/, <out>/e5/raw/ and <out>/e7/raw/.  It checks that every job of the
.jobs files (without the I pairs) was found exactly once.

Usage: git fetch origin; python scripts/merge_contrast_runtime.py [--out results_contrast_runtime]
"""
from __future__ import annotations

import io
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
args = sys.argv[1:]
OUT = ROOT / (args[args.index("--out") + 1] if "--out" in args else "results_contrast_runtime")
SHARDS = [f"ct-{i}" for i in range(1, 23)] + [f"cst-{i}" for i in range(1, 15)]
SUB = {"e4": "e4", "e5": "e5", "e7t": "e7", "e7t7": "e7"}  # job prefix -> experiment directory


def git(*a: str) -> str:
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def tag_of(line: str) -> str:
    p = line.split()
    t = f"{p[0]}-{p[1].replace(',', '_')}"
    if len(p) > 2 and p[2] != "-":
        t += f"-{p[2]}"
    if len(p) > 3:
        t += f"-v{p[3].replace(',', '_')}"
    return t


def pair_of(tag: str) -> str:
    return tag.split("-")[1]


expected = set()
for s in SHARDS:
    for line in (ROOT / "scripts" / "shards" / f"{s}.jobs").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            t = tag_of(line)
            if not pair_of(t).startswith("I"):
                expected.add(t)

found: dict[str, str] = {}
dups = []
parts: dict[tuple[str, str], list[pd.DataFrame]] = defaultdict(list)
for s in SHARDS:
    ref = f"origin/claude/git-repo-experiments-f0705v-{s}"
    files = git("ls-tree", "-r", "--name-only", ref, f"results_shards/{s}/").split()
    done = {f.rsplit("/", 1)[-1] for f in files if f.startswith(f"results_shards/{s}/done/")}
    for f in files:
        rel = f[len(f"results_shards/{s}/"):].split("/")
        if len(rel) != 4 or rel[2] != "raw" or not rel[3].endswith(".csv"):
            continue
        tag, sub, _, name = rel
        prefix = tag.split("-")[0]
        if prefix not in SUB or tag not in done or pair_of(tag).startswith("I"):
            continue
        if tag in found and found[tag] != s:
            dups.append((tag, found[tag], s))
            continue
        found[tag] = s
        parts[(SUB[prefix], name)].append(pd.read_csv(io.StringIO(git("show", f"{ref}:{f}"))))

missing = sorted(expected - set(found))
extra = sorted(set(found) - expected)
print(f"jobs: {len(expected)} expected, {len(found)} found; missing {len(missing)}; not planned {len(extra)};"
      f" duplicates skipped {len(dups)}")
for t in missing[:20]:
    print("  missing:", t)
for d in dups[:20]:
    print("  duplicate (kept the first):", d)
for (sub, name), dfs in sorted(parts.items()):
    (OUT / sub / "raw").mkdir(parents=True, exist_ok=True)
    df = pd.concat(dfs, ignore_index=True)
    df.to_csv(OUT / sub / "raw" / name, index=False)
    print(f"{sub}/raw/{name}: {len(dfs)} jobs, {len(df)} rows, {df.pair.nunique() if 'pair' in df else '?'} pairs")
