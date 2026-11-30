"""Quality of the contrasts at the defaults and along each parameter, next to the refinements (user, 2026-11-30).

Reads the rescored runs of a results directory (RESCORE_BASE of scripts/rescore_bruteforce.py) and prints,
per dataset and over all pairs (means over the runs of a pair, then over the pairs):
* the main table at eps = 1: ApproxRatio against NonPrivOpt of PEEQ, NonPrivPEEQ, SingleStage and Random,
  the cost of privacy (PEEQ / NonPrivPEEQ, mean of per-pair ratios), attribute@k of PEEQ and its chance level,
  and, where review_numbers.csv exists, the coverage of PEEQ and of NonPrivOpt;
* the ApproxRatio of PEEQ along eps (E2), gamma (E6), tau (E8), lambda (E8, with distinct attributes) and the
  budget split (E3).

Usage: python scripts/contrast_quality_summary.py [results_dir ...]   (default: results_contrast results)
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ORDER = ["adult", "acsincome", "tax", "compas", "law", "meps"]
ROOT = Path(__file__).resolve().parents[1]


def load(base: str, name: str) -> pd.DataFrame:
    p = ROOT / base / "rescored" / f"{name}.csv"
    return pd.read_csv(p) if p.exists() else pd.DataFrame()


def by_ds(s: pd.Series, ds: pd.Series) -> pd.Series:
    t = s.groupby(ds.reindex(s.index)).mean().reindex(ORDER)
    t["all"] = s.mean()
    return t


def summary(base: str, pairs: list[str] | None = None) -> None:
    bf = load(base, "bf")
    if pairs:
        bf = bf[bf.pair.isin(pairs)]
    ds = bf.set_index("pair").dataset
    keep = lambda df: df[df.pair.isin(ds.index)]
    pp = lambda df, col: keep(df).groupby("pair")[col].mean()
    e2 = load(base, "e2"); e2_1 = e2[np.isclose(e2.epsilon, 1)]
    b1 = load(base, "e2_b1"); b1_1 = b1[np.isclose(b1.value, 1.0)]
    comp = load(base, "e8_competitors"); comp_1 = comp[np.isclose(comp.epsilon, 1)]
    ch = keep(load(base, "chance")).set_index("pair").chance_attr_at_k
    peeq, nonpriv = pp(e2_1, "ratio_BF"), pp(b1_1, "ratio_BF")
    T = pd.DataFrame({
        "NonPrivPEEQ": by_ds(nonpriv, ds), "PEEQ": by_ds(peeq, ds),
        "SingleStage": by_ds(pp(comp_1[comp_1.method == "SingleStage"], "ratio_BF"), ds),
        "Random": by_ds(pp(comp_1[comp_1.method == "Random"], "ratio_BF"), ds),
        "PEEQ/NonPriv": by_ds((peeq / nonpriv).dropna(), ds),
        "attr@k": by_ds(pp(e2_1, "attr_at_k_BF"), ds), "chance": by_ds(ch, ds),
        "pairs": ds.value_counts().reindex(ORDER + ["all"]).fillna(len(ds)),
    })
    rn = load(base, "review_numbers")
    if len(rn):
        rn = keep(rn).set_index("pair")
        T["cov PEEQ"], T["cov NonPrivOpt"] = by_ds(rn.cov_PrivExpl, ds), by_ds(rn.cov_BF, ds)
    print(f"\n=== {base}: {len(ds)} pairs, quality at the defaults (eps = 1)")
    print(T.round(2).to_string())

    def sweep(df: pd.DataFrame, key: str, col: str = "ratio_BF", name: str = "") -> None:
        if not len(df):
            return
        df = keep(df)
        per = df.groupby(["pair", key])[col].mean().reset_index()
        per["dataset"] = per.pair.map(ds)
        t = per.groupby([key, "dataset"])[col].mean().unstack().reindex(columns=ORDER)
        t["all"] = per.groupby(key)[col].mean()
        print(f"\n--- {name or key}: {col} of PEEQ (mean over pairs)")
        print(t.round(2).to_string())

    sweep(e2[e2.sweep == "epsilon"], "epsilon", name="epsilon (E2)")
    e6 = load(base, "e6")
    if len(e6):
        sweep(e6[np.isclose(e6.epsilon, 1)], "value", name="gamma multiple (E6, eps = 1)")
    sweep(load(base, "e8_tau"), "tau", name="tau (E8)")
    lam = load(base, "e8_lambda")
    sweep(lam, "lam", name="lambda (E8)")
    e3 = load(base, "e3")
    if len(e3):
        sweep(e3, "split", name="budget split (E3)")


if __name__ == "__main__":
    import yaml
    refinements = [p for p in yaml.safe_load(open(ROOT / "configs" / "experiments.yaml"))["pairs"] if p not in ("C4", "R6")]
    for base in (sys.argv[1:] or ["results_contrast", "results"]):
        summary(base, refinements if base == "results" else None)  # results/: the 36 refinements of the paper
