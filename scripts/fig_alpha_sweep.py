"""Explanatory chart of the alpha sweep (user, 2026-11-30): what changes when gamma_R = alpha * N changes.

Three panels against alpha (log scale), each with its own y-axis, the default alpha = 0.01 marked; all 70 pairs
(refinements and contrasts together):
(a) ApproxRatio of PEEQ against NonPrivOpt, one line per dataset;
(b) representativeness of the explained views, scored with the run's own alpha and with the default alpha;
(c) coverage of the explained views, one line per dataset.
Means over the 40 runs of a pair, then over the pairs.  Reads results_alpha/rescored/e8_alpha.csv; writes
docs/reviews/alpha_sweep.png.

Usage: python scripts/fig_alpha_sweep.py
"""
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import matplotlib.ticker
import pandas as pd
import yaml

matplotlib.use("Agg")
ROOT = Path(__file__).resolve().parents[1]
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"   # categorical slots 1-3 (validated)
DS = [("adult", "Adult", "#257de0", "o"), ("acsincome", "ACSIncome", "#f47230", "s"), ("tax", "Tax", "#00b894", "^"),
      ("compas", "COMPAS", "#f2a600", "D"), ("law", "Law Students", "#ee7fac", "v"), ("meps", "MEPS", "#008a17", "P")]
INK, MUTED, GRID = "#1f1f1f", "#6b6b6b", "#e6e6e6"

P = yaml.safe_load(open(ROOT / "configs" / "pairs.yaml"))
a = pd.read_csv(ROOT / "results_alpha" / "rescored" / "e8_alpha.csv")
a["kind"] = a.pair.map(lambda p: P[p].get("kind", "refinement"))
per = a.groupby(["kind", "dataset", "pair", "alpha"])[["ratio_BF", "rep_alpha", "rep_default", "cov"]].mean().reset_index()
ref, con = per[per.kind == "refinement"], per[per.kind == "contrast"]
acs = ref[ref.dataset == "acsincome"]
m = lambda d, c: d.groupby("alpha")[c].mean()

plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "font.family": "DejaVu Sans"})
fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.1))


def line(ax, s, color, label, ls="-", marker="o", dy=0.0):
    ax.plot(s.index, s.values, color=color, lw=2, ls=ls, marker=marker, ms=6, mec="white", mew=1.2, zorder=3)
    ax.annotate(label, (s.index[-1], s.values[-1] + dy), xytext=(8, 0), textcoords="offset points",
                va="center", ha="left", color=INK, fontsize=8.5)


def frame(ax, title, ylabel, ylim):
    ax.set_xscale("log")
    ax.set_xticks([0.001, 0.003, 0.01, 0.03, 0.1, 1])
    ax.set_xticklabels(["0.001", "0.003", "0.01", "0.03", "0.1", "1"], rotation=35, ha="right", rotation_mode="anchor")
    ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xlim(0.0006, 1.6)
    ax.set_ylim(*ylim)
    ax.axvline(0.01, color=MUTED, ls=(0, (3, 3)), lw=1, zorder=1)
    ax.text(0.0105, ylim[1], "default", color=MUTED, fontsize=8, ha="left", va="top")
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(r"$\alpha$, the smoothing of representativeness ($\gamma_R = \alpha N$)")
    ax.set_ylabel(ylabel)
    ax.set_title(title, loc="left", fontsize=10, color=INK)


def by_dataset(ax, col, title, ylabel, ylim, legend=True):
    frame(ax, title, ylabel, ylim)
    for ds, name, color, mk in DS:
        s = m(per[per.dataset == ds], col)
        ax.plot(s.index, s.values, color=color, lw=1.8, marker=mk, ms=6, mec="white", mew=1.0, zorder=3,
                label=f"{name} ({per[per.dataset == ds].pair.nunique()})")
    if legend:
        ax.legend(loc="lower right", ncol=1, fontsize=8, frameon=False, handlelength=2.2)


by_dataset(axes[0], "ratio_BF", "(a) ApproxRatio of PEEQ against NonPrivOpt, by dataset", "ApproxRatio", (0, 1))

ax = axes[1]
frame(ax, "(b) Representativeness of the explained views", "mean Rep", (0, 1))
line(ax, m(per, "rep_default"), AQUA, "scored with the\ndefault " + r"$\alpha$", marker="o", dy=0.03)
line(ax, m(per, "rep_alpha"), BLUE, "scored with the\nrun's own " + r"$\alpha$", marker="D")
ax.set_xlim(0.0006, 6)

by_dataset(axes[2], "cov", "(c) Coverage of the explained views, by dataset", "mean Cov", (0, 0.7), legend=False)
axes[2].legend(*axes[0].get_legend_handles_labels(), loc="upper right", ncol=1, fontsize=8, frameon=False,
               handlelength=2.2)

fig.tight_layout(w_pad=2.0)
out = ROOT / "docs" / "reviews" / "alpha_sweep.png"
fig.savefig(out, dpi=200, bbox_inches="tight")
print(out)
