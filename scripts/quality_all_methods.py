"""Table 2 with every method: ApproxRatio, attribute@k and coverage against OPT at the defaults.

PEEQ, SingleStage and Random come from the stored runs (results/rescored, results/e8/view_profile.csv,
the same numbers as Table 2); OptPEEQ releases what PEEQ releases (identity check), so it repeats PEEQ.
The deterministic methods are recomputed per pair on the statistics cache, with HD at the pair's default
gamma: NonPrivate (b1), TopTauExhaustive (the optimum over the retained views; the pruned search returns
the same optimum, tie-breaking aside), TopK/FullExhaustive (the optimum over all views) and OPT.  Random's
coverage is its expectation: the mean Cov over all candidates.  Writes results/rescored/quality_all.csv
and paper/sections/quality_all_table.tex (appendix; copy in docs/table2_all_methods.tex).

Usage: python scripts/quality_all_methods.py
       QA_BASE=results_all python scripts/quality_all_methods.py   (every pair of results_all/rescored/bf.csv, the 36
       refinements and the 34 contrasts; view profiles from QA_VIEW_PROFILES, comma-separated, default
       results/e8/view_profile.csv,results_contrast/e8/view_profile.csv; writes results_all/rescored/quality_all.csv
       and the appendix table to QA_TABLE_OUT, default paper/sections/quality_all_table.tex)
"""
import os
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

sys.path.insert(0, "src")
from pqde.baselines import b1, b2, objective, opt_all  # noqa: E402
from pqde.experiments.common import make_params  # noqa: E402
from pqde.pairs import resolve_pair  # noqa: E402
from pqde.runner import ORIGINAL_ROUTE  # noqa: E402
from pqde.stats import build_cache  # noqa: E402
from pqde.views import enumerate_views  # noqa: E402

cfg = yaml.safe_load(open("configs/experiments.yaml"))
BASE = os.environ.get("QA_BASE", "results")
d, PAIRS = cfg["defaults"], list(cfg["pairs"])
if BASE != "results":  # all pairs of that results directory (user, 2026-11-30: refinements and contrasts)
    PAIRS = [p for p in pd.read_csv(Path(BASE) / "rescored" / "bf.csv").pair if p not in ("C4", "R6")]
if os.environ.get("QA_PAIRS"):  # a subset, for a quick check (write it elsewhere with QA_OUT)
    PAIRS = os.environ["QA_PAIRS"].split(",")
ORDER = ["adult", "acsincome", "tax", "compas", "law", "meps"]
TITLE = {"adult": "Adult", "acsincome": "ACSIncome", "tax": "Tax", "compas": "COMPAS", "law": "Law Students", "meps": "MEPS"}
R = Path(BASE) / "rescored"


def attr_at_k(sel, ref, k):
    a, b = Counter(x for _, x in sel), Counter(x for _, x in ref)
    return sum((a & b).values()) / k


import json  # noqa: E402
_tr = pd.read_csv(Path(BASE) / "e2" / "raw" / "trials.csv", usecols=["pair", "epsilon", "selections"], low_memory=False)
E2_SEL = _tr[np.isclose(_tr.epsilon, 1)]
_cp = pd.read_csv(Path(BASE) / "e8" / "raw" / "competitors.csv", usecols=["pair", "method", "epsilon", "selections"],
                  low_memory=False)
SS_SEL = _cp[(_cp.method == "SingleStage") & np.isclose(_cp.epsilon, 1)]
rows = []
for pid in PAIRS:
    p = resolve_pair(pid)
    nv = len(enumerate_views(p.dataset))
    prm = make_params(d, nv, len(p.dataset.explain_attrs))
    g, k, lam = prm.gamma, prm.k, prm.lam
    c = build_cache(p.dataset, p.q1, p.q2, **ORIGINAL_ROUTE)
    cov = c.cov
    rep = c.rep  # Rep_{gamma_R} with the default gamma_R = N/100 (user, 2026-11-30: representativeness in Table 7)
    opt = opt_all(c, prm, g)
    f_opt = objective(c, opt, lam, g)
    sets = {"NonPrivate": b1(c, prm).selections, "TopTauExhaustive": b2(c, prm, g),
            "ExhaustiveAll": b2(c, prm, g, pool="all"), "OPT": opt}
    row = {"pair": pid, "dataset": p.dataset.name, "kind": p.kind if hasattr(p, "kind") else None}
    for m, sel in sets.items():
        row[f"ratio_{m}"] = objective(c, sel, lam, g) / f_opt
        row[f"attr_{m}"] = attr_at_k(sel, opt, k)
        row[f"cov_{m}"] = float(np.mean([cov[v] for v, _ in sel]))
        row[f"rep_{m}"] = float(np.mean([rep[v] for v, _ in sel]))
        row[f"same_as_OPT_{m}"] = sorted(sel) == sorted(opt)
    valid = np.stack([c.valid[a] for a in c.explain_attrs], axis=1)   # views x attrs candidates
    row["cov_Random"] = float((cov[:, None] * valid).sum() / valid.sum())
    row["rep_Random"] = float((rep[:, None] * valid).sum() / valid.sum())
    # the stored runs at eps = 1: Rep of the views that PEEQ (E2) and SingleStage (E8) explained, mean over runs
    lab = {c.view_label(v): v for v in range(c.n_views)}
    for m, df in (("PEEQ", E2_SEL), ("SingleStage", SS_SEL)):
        sels = df[df.pair == pid].selections
        vals = [np.mean([rep[lab[v]] for v, _ in json.loads(x)]) for x in sels]
        row[f"rep_{m}"] = float(np.mean(vals)) if vals else float("nan")
        row[f"n_runs_rep_{m}"] = len(vals)
    rows.append(row)
    print(pid, {kk: round(v, 3) for kk, v in row.items() if kk.startswith("ratio")}, flush=True)
Q = pd.DataFrame(rows)

# stored runs: PEEQ, SingleStage, Random (as chapter_numbers.py)
e2 = pd.read_csv(R / "e2.csv"); e2 = e2[e2.pair.isin(PAIRS) & np.isclose(e2.epsilon, 1)]
comp = pd.read_csv(R / "e8_competitors.csv"); comp = comp[comp.pair.isin(PAIRS) & np.isclose(comp.epsilon, 1)]
rn = pd.read_csv(R / "review_numbers.csv").set_index("pair")
VP = os.environ.get("QA_VIEW_PROFILES", "results/e8/view_profile.csv" if BASE == "results"
                    else "results/e8/view_profile.csv,results_contrast/e8/view_profile.csv")
vp = pd.concat([pd.read_csv(f) for f in VP.split(",")], ignore_index=True)
ch = pd.read_csv(R / "chance.csv").set_index("pair").chance_attr_at_k
Q = Q.set_index("pair")
Q["ratio_PEEQ"] = e2.groupby("pair").ratio_BF.mean()
Q["attr_PEEQ"] = e2.groupby("pair").attr_at_k_BF.mean()
Q["cov_PEEQ"] = rn.cov_PrivExpl
for m in ("SingleStage", "Random"):
    x = comp[comp.method == m]
    Q[f"ratio_{m}"] = x.groupby("pair").ratio_BF.mean()
    Q[f"attr_{m}"] = x.groupby("pair").attr_at_k_BF.mean()
Q["cov_SingleStage"] = vp[vp.set == "SingleStage"].set_index("pair").coverage
Q["chance"] = ch
if "kind" in rn:  # results_all: the kind of each pair from review_numbers.csv
    Q["kind"] = rn.kind.reindex(Q.index)
OUT_CSV = Path(os.environ.get("QA_OUT", R / "quality_all.csv"))
Q.to_csv(OUT_CSV)
M = ["PEEQ", "OptPEEQ", "NonPrivate", "TopTauExhaustive", "SingleStage", "Random", "OPT", "TopKExhaustive", "FullExhaustive"]
SRC = {"OptPEEQ": "PEEQ", "TopKExhaustive": "ExhaustiveAll", "FullExhaustive": "ExhaustiveAll"}
by = Q.groupby("dataset").mean(numeric_only=True).reindex(ORDER)
by.loc["all"] = Q.mean(numeric_only=True)
print("\nsame set as OPT (pairs):", {m: int(Q[f"same_as_OPT_{m}"].sum()) for m in ("NonPrivate", "TopTauExhaustive", "ExhaustiveAll")})
print("TopTauExhaustive vs NonPrivate, max |ratio diff|:", float((Q.ratio_TopTauExhaustive - Q.ratio_NonPrivate).abs().max()),
      " attr diff:", float((Q.attr_TopTauExhaustive - Q.attr_NonPrivate).abs().max()))

# the appendix table (every metric, coloured by value as the paper, private methods first) is written by
# scripts/quality_all_table.py from results/rescored/quality_all.csv (user, 2026-11-29)
import subprocess  # noqa: E402
subprocess.run([sys.executable, "scripts/quality_all_table.py", "value",  # the paper's colouring (by value, 0-1)
                os.environ.get("QA_TABLE_OUT", "paper/sections/quality_all_table.tex"), "group"],
               check=True, env={**os.environ, "QA_CSV": str(OUT_CSV)})
