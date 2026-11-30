"""Preview for the user (2026-11-30): the epsilon row of the quality figure on all 70 pairs, with the ApproxRatio of
PEEQ also drawn separately for the refinements and for the contrasts of each dataset (grey, dashed).

The pooled series are those of pqde.paper_figures.fig_quality (first row), read from results_all/rescored.
Writes docs/reviews/preview_eps_by_kind/quality_eps_by_kind.{pdf,png} (variant A: the kind curves in every dataset
panel) and quality_eps_all_panel.{pdf,png} (variant B: the dataset panels as in the paper, plus a seventh panel with
PEEQ over all pairs and over each kind), quality_eps_by_size.{pdf,png} (variant C: as B, but the seventh panel splits
the pairs by the size of their outputs, |Q1(D)| + |Q2(D)| below or above 30,000 tuples; see
docs/reviews/eps_kind_analysis_2026-11-30.md), and prints the curves of each kind.

Usage: python scripts/preview_eps_by_kind.py
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("PQDE_ACC_RESULTS", "results_all")
os.environ["PQDE_FIG_OUT"] = "docs/reviews/preview_eps_by_kind"
sys.path.insert(0, str(ROOT / "src"))
from pqde import paper_figures as F  # noqa: E402

plt, P, pd = F.plt, F.P, F.pd

src = {"e2": F._rescored("e2"), "e2_b1": F._rescored("e2_b1")}
comp = F._rescored("e8_competitors")
src["single"] = comp[comp.method == "SingleStage"]
src["fixed"] = F._rescored("e8_fixed_gamma")
kind = src["e2"].drop_duplicates("pair").set_index("pair").kind
src["refinement"] = src["e2"][src["e2"].kind == "refinement"]
src["contrast"] = src["e2"][src["e2"].kind == "contrast"]
KIND_SERIES = [("refinement", "value", "ratio_BF", F.NAME["sys"] + ", refinements only", P.INK2, "v", (0, (3, 1.5))),
               ("contrast", "value", "ratio_BF", F.NAME["sys"] + ", contrasts only", P.MUTED, "^", (0, (3, 1.5)))]
series = F.BF_SERIES_EPS[:1] + KIND_SERIES + F.BF_SERIES_EPS[1:]

dss = F._datasets(src["e2"])
fig, axes = plt.subplots(1, len(dss), figsize=(7.05, 1.45), squeeze=False, sharex="row")
for j, ds in enumerate(dss):
    ax = axes[0, j]
    for name, x, col, lab, c, mk, ls in series:
        sub = src[name][src[name].dataset == ds]
        if sub.empty:
            continue
        cv = F._curve(sub, x, col).sort_values(x)
        thin = name in ("refinement", "contrast")
        ax.plot(cv[x], cv[col], color=c, marker=mk, linestyle=ls, label=lab, linewidth=0.9 if thin else None,
                markersize=2.6 if thin else None, markerfacecolor=F.SURF if ls != "-" else c, zorder=2 if thin else 3)
        F._logx(ax, cv[x])
    ax.set_xticks([0.1, 1, 10])
    ax.set_xticklabels(["0.1", "1", "10"])
    ax.set_ylim(0, 1.05)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.axhline(1.0, color=P.MUTED, linewidth=0.5, zorder=0)
    ax.axvspan(0.85, 1.18, color=P.MUTED, alpha=0.18, linewidth=0, zorder=0)
    if j:
        ax.set_yticklabels([])
    e2 = src["e2"][src["e2"].dataset == ds]
    nr, nc = e2[e2.kind == "refinement"].pair.nunique(), e2[e2.kind == "contrast"].pair.nunique()
    ax.set_title(f"{F.DS_TITLE[ds]} ({nr}+{nc})")
    ax.set_xlabel(r"privacy budget $\epsilon$", labelpad=1)
    ax.tick_params(axis="x", pad=1.5)
axes[0, 0].set_ylabel("score", labelpad=1)
h, lab = axes[0, 0].get_legend_handles_labels()
fig.tight_layout(w_pad=0.3, rect=(0, 0, 1, 0.78))
fig.legend(h, lab, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.0), handlelength=2.2, columnspacing=1.2)
print(F._save(fig, "quality_eps_by_kind"))

# variant B: the dataset panels as in the paper and one panel over all pairs, split by kind
fig, axes = plt.subplots(1, len(dss) + 1, figsize=(7.05, 1.45), squeeze=False, sharex="row")
panels = [(ds, F.BF_SERIES_EPS) for ds in dss] + [("all", F.BF_SERIES_EPS[:1] + KIND_SERIES)]
for j, (ds, ser) in enumerate(panels):
    ax = axes[0, j]
    for name, x, col, lab, c, mk, ls in ser:
        sub = src[name] if ds == "all" else src[name][src[name].dataset == ds]
        if ds == "all":
            cv = sub.groupby(["pair", x], as_index=False)[col].mean().groupby(x, as_index=False)[col].mean()
        else:
            cv = F._curve(sub, x, col)
        cv = cv.sort_values(x)
        ax.plot(cv[x], cv[col], color=c, marker=mk, linestyle=ls, label=lab, markerfacecolor=F.SURF if ls != "-" else c)
        F._logx(ax, cv[x])
    ax.set_xticks([0.1, 1, 10])
    ax.set_xticklabels(["0.1", "1", "10"])
    ax.set_ylim(0, 1.05)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.axhline(1.0, color=P.MUTED, linewidth=0.5, zorder=0)
    ax.axvspan(0.85, 1.18, color=P.MUTED, alpha=0.18, linewidth=0, zorder=0)
    if j:
        ax.set_yticklabels([])
    n = src["e2"].pair.nunique() if ds == "all" else src["e2"][src["e2"].dataset == ds].pair.nunique()
    ax.set_title(f"All pairs ({n})" if ds == "all" else f"{F.DS_TITLE[ds]} ({n})")
    ax.set_xlabel(r"privacy budget $\epsilon$", labelpad=1)
    ax.tick_params(axis="x", pad=1.5)
    if ds == "all":
        for sp in ax.spines.values():
            sp.set_linewidth(1.0)
axes[0, 0].set_ylabel("score", labelpad=1)
h, lab = axes[0, 0].get_legend_handles_labels()
hk, lk = axes[0, -1].get_legend_handles_labels()
fig.tight_layout(w_pad=0.3, rect=(0, 0, 1, 0.78))
fig.legend(h + hk[1:], lab + lk[1:], loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.0), handlelength=2.2,
           columnspacing=1.2)
print(F._save(fig, "quality_eps_all_panel"))

# variant C: as B, with the seventh panel split by output size instead of kind
SIZE = 30_000
rn = pd.read_csv(F.ROOT / "results_all" / "rescored" / "review_numbers.csv").set_index("pair")
big = (rn.q1 + rn.q2) >= SIZE
src["small"] = src["e2"][src["e2"].pair.map(~big)]
src["big"] = src["e2"][src["e2"].pair.map(big)]
n_small, n_big = src["small"].pair.nunique(), src["big"].pair.nunique()
SIZE_SERIES = [("small", "value", "ratio_BF", F.NAME["sys"] + f", outputs < 30k tuples ({n_small} pairs)", P.INK2, "v",
                (0, (3, 1.5))),
               ("big", "value", "ratio_BF", F.NAME["sys"] + f", outputs $\\geq$ 30k tuples ({n_big} pairs)", P.MUTED, "^",
                (0, (3, 1.5)))]
fig, axes = plt.subplots(1, len(dss) + 1, figsize=(7.05, 1.45), squeeze=False, sharex="row")
panels = [(ds, F.BF_SERIES_EPS) for ds in dss] + [("all", F.BF_SERIES_EPS[:1] + SIZE_SERIES)]
for j, (ds, ser) in enumerate(panels):
    ax = axes[0, j]
    for name, x, col, lab, c, mk, ls in ser:
        sub = src[name] if ds == "all" else src[name][src[name].dataset == ds]
        if ds == "all":
            cv = sub.groupby(["pair", x], as_index=False)[col].mean().groupby(x, as_index=False)[col].mean()
        else:
            cv = F._curve(sub, x, col)
        cv = cv.sort_values(x)
        ax.plot(cv[x], cv[col], color=c, marker=mk, linestyle=ls, label=lab, markerfacecolor=F.SURF if ls != "-" else c)
        F._logx(ax, cv[x])
    ax.set_xticks([0.1, 1, 10])
    ax.set_xticklabels(["0.1", "1", "10"])
    ax.set_ylim(0, 1.05)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.axhline(1.0, color=P.MUTED, linewidth=0.5, zorder=0)
    ax.axvspan(0.85, 1.18, color=P.MUTED, alpha=0.18, linewidth=0, zorder=0)
    if j:
        ax.set_yticklabels([])
    n = src["e2"].pair.nunique() if ds == "all" else src["e2"][src["e2"].dataset == ds].pair.nunique()
    ax.set_title(f"All pairs ({n})" if ds == "all" else f"{F.DS_TITLE[ds]} ({n})")
    ax.set_xlabel(r"privacy budget $\epsilon$", labelpad=1)
    ax.tick_params(axis="x", pad=1.5)
axes[0, 0].set_ylabel("score", labelpad=1)
h, lab = axes[0, 0].get_legend_handles_labels()
hk, lk = axes[0, -1].get_legend_handles_labels()
fig.tight_layout(w_pad=0.3, rect=(0, 0, 1, 0.78))
fig.legend(h + hk[1:], lab + lk[1:], loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.0), handlelength=2.2,
           columnspacing=1.0)
print(F._save(fig, "quality_eps_by_size"))
sz = src["e2"].assign(big=src["e2"].pair.map(big)).groupby(["big", "pair", "value"]).ratio_BF.mean().reset_index()
print("\nApproxRatio of PEEQ by output size (False: < 30k tuples)")
print(sz.groupby(["value", "big"]).ratio_BF.mean().unstack().round(2).to_string())
kk = src["e2"].drop_duplicates("pair").assign(big=lambda d: d.pair.map(big))
print("\npairs by kind and output size"); print(pd.crosstab(kk.kind, kk.big).to_string())
print("\ndatasets of the small pairs"); print(kk[~kk.big].dataset.value_counts().to_string())

# the numbers behind the kind curves
pp = src["e2"].groupby(["kind", "dataset", "pair", "value"]).ratio_BF.mean().reset_index()
print("\nApproxRatio of PEEQ against NonPrivOpt, mean over the pairs of each kind")
print(pp.groupby(["value", "kind"]).ratio_BF.mean().unstack().round(2).to_string())
for eps in (0.1, 1.0):
    t = pp[pp.value.round(3) == eps].groupby(["dataset", "kind"]).ratio_BF.mean().unstack().reindex(F.DS_ORDER)
    print(f"\neps = {eps}, by dataset")
    print(t.round(2).to_string())
b1 = src["e2_b1"].groupby(["kind", "pair", "value"]).ratio_BF.mean().reset_index()
print("\nNonPrivPEEQ, mean over the pairs of each kind")
print(b1.groupby(["value", "kind"]).ratio_BF.mean().unstack().round(2).to_string())
