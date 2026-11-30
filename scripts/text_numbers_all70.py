"""Numbers of the experiments text that scripts/chapter_numbers.py and scripts/runtime_numbers.py do not print, on all
70 pairs of results_all (user, 2026-11-30): the time gap between PEEQ and NonPrivPEEQ per pair, the first k at which
the exhaustive searches stop, the gamma range, the share of explanations on the place of birth and the state on
ACSIncome, and the ApproxRatio against |Attrs| over the range that every pair of a dataset reaches.

Usage: python scripts/text_numbers_all70.py
"""
import json

import numpy as np
import pandas as pd

B = "results_all"
ORDER = ["adult", "acsincome", "tax", "compas", "law", "meps"]
dp = pd.read_csv(f"{B}/e5/raw/default_point.csv", low_memory=False)
m = dp.groupby(["pair", "method"]).total_s.median().unstack()
gap = (m.PRIV_EXPL / m.B1 - 1).abs()
print("PEEQ vs NonPrivPEEQ at the defaults, |ratio - 1| per pair: max %.3f, median %.3f" % (gap.max(), gap.median()))
print("  pairs above 2%:", gap[gap > 0.02].round(3).to_dict())
rt = pd.read_csv(f"{B}/e4/raw/runtime.csv", low_memory=False)
k = rt[rt.sweep == "k"]
for meth in ("EXH_ALL", "EXH_TOPTAU", "EXH_NAIVE"):
    d = k[k.method == meth].groupby(["dataset", "pair", "value"]).timeout.max().reset_index()
    first_any = d[d.timeout.astype(bool)].groupby("dataset").value.min().reindex(ORDER)
    allto = d.groupby(["dataset", "value"]).timeout.mean().reset_index()
    first_all = allto[allto.timeout >= 1].groupby("dataset").value.min().reindex(ORDER)
    print(f"{meth}: first k with a timeout on some pair {first_any.to_dict()}; on every pair {first_all.to_dict()}")
bf = pd.read_csv(f"{B}/rescored/bf.csv")
print("default gamma over the pairs: %.1f-%.1f" % (bf.gamma_eval.min(), bf.gamma_eval.max()),
      bf.groupby("kind").gamma_eval.agg(["min", "max"]).round(1).to_dict())
tr = pd.read_csv(f"{B}/e2/raw/trials.csv", low_memory=False)
tr = tr[np.isclose(tr.epsilon, 1) & (tr.dataset == "acsincome")]
for kind, g in [("refinements", tr[tr.kind == "refinement"]), ("contrasts", tr[tr.kind == "contrast"]), ("all", tr)]:
    attrs = [a for s in g.selections for _, a in json.loads(s)]
    print(f"ACSIncome {kind}: share of explanations on POBP or ST {np.mean([a in ('POBP', 'ST') for a in attrs]):.2f}"
          f" ({len(attrs)} explanations)")
e7 = pd.read_csv(f"{B}/rescored/e7.csv")
top = e7.groupby(["dataset", "pair"]).value.max().groupby(level=0).min()
e7 = e7[e7.value <= e7.dataset.map(top)]
a7 = e7.groupby(["dataset", "pair", "value"]).ratio_BF.mean().groupby(["dataset", "value"]).mean().unstack()
print("E7 ApproxRatio over the common range, first -> last:",
      {d: (round(a7.loc[d].dropna().iloc[0], 2), round(a7.loc[d].dropna().iloc[-1], 2), int(top[d])) for d in ORDER})
print("E7 lowest point below the first (largest drop along the curve):",
      {d: round((a7.loc[d].dropna().cummax() - a7.loc[d].dropna()).max(), 3) for d in ORDER})
