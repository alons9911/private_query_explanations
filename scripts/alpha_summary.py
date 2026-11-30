"""The alpha sweep (user, 2026-11-30): gamma_R = alpha * N for alpha in {0.001, 0.003, 0.01, 0.03, 0.1, 1}.

Reads results_alpha/rescored/e8_alpha.csv (scripts/rescore_bruteforce.py with RESCORE_BASE=results_alpha) and
prints, separately for the refinements and the contrasts and per dataset, means over the runs of a pair and then
over the pairs of:
* ratio: the ApproxRatio of PEEQ against NonPrivOpt, scored with HD at the pair's default gamma;
* attr@k: attribute@k of PEEQ against NonPrivOpt;
* rep_default / rep_alpha: the mean representativeness of the explained views, smoothed with the default
  gamma_R = N/100 and with the run's own gamma_R;
* cov: the mean coverage of the explained views;
* the same Rep and Cov for NonPrivPEEQ (B1) at that alpha, without noise.

Usage: python scripts/alpha_summary.py [results_alpha]
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = sys.argv[1] if len(sys.argv) > 1 else "results_alpha"
ORDER = ["adult", "acsincome", "tax", "compas", "law", "meps"]
P = yaml.safe_load(open(ROOT / "configs" / "pairs.yaml"))
a = pd.read_csv(ROOT / BASE / "rescored" / "e8_alpha.csv")
a["kind"] = a.pair.map(lambda p: P[p].get("kind", "refinement"))
COLS = ["ratio_BF", "attr_at_k_BF", "rep_default", "rep_alpha", "cov", "B1_rep_alpha", "B1_cov"]
per = a.groupby(["kind", "dataset", "pair", "alpha"])[COLS].mean().reset_index()
pd.set_option("display.width", 200)
for kind, g in per.groupby("kind"):
    print(f"\n=== {kind}: {g.pair.nunique()} pairs, mean over pairs")
    print(g.groupby("alpha")[COLS].mean().round(3).to_string())
    t = g.groupby(["alpha", "dataset"]).ratio_BF.mean().unstack().reindex(columns=ORDER)
    print(f"\n--- {kind}: ApproxRatio of PEEQ by dataset")
    print(t.round(2).to_string())
    t = g.groupby(["alpha", "dataset"])["cov"].mean().unstack().reindex(columns=ORDER)
    print(f"\n--- {kind}: coverage of the explained views by dataset")
    print(t.round(3).to_string())
