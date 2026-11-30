"""Figures for the experiments section of the paper, redrawn from the raw CSVs.

Sized for the ACM two-column format (column 3.33 in, text width 7.0 in) and
written as PDF into ``paper/figures/exp/``.  Every number in a figure comes from
``results/<exp>/raw/*.csv`` (or the summaries the experiment wrote next to them),
so ``python -m pqde.paper_figures`` can be re-run whenever the results change.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import matplotlib.lines

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter  # noqa: E402

from . import plotting as P  # noqa: E402  (palette and base style)
from .experiments import e4_scalability  # noqa: E402

import os  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / os.environ.get("PQDE_RESULTS", "results")  # e.g. results_preview (provisional runs)


def _method_names() -> dict[str, str]:
    """Display names of the methods, read from paper/macros.tex (\\PrivExpl, \\Bone, ...), so that a
    rename there reaches the legends once the figures are redrawn."""
    import re

    tex = (ROOT / "paper" / "macros.tex").read_text()
    pat = r"\\newcommand\{\\(\w+)\}\{\\(?:textsf|ensuremath)\{(?:\\mathsf\{)?([^{}]+)\}"
    names = {m.group(1): m.group(2) for m in re.finditer(pat, tex)}
    # aliases such as \newcommand{\BF}{\NonPrivOpt} (the advisors' renaming keeps the old macros)
    alias = {m.group(1): m.group(2) for m in re.finditer(r"\\newcommand\{\\(\w+)\}\{\\(\w+)\}", tex)}
    for a in list(alias):
        t, seen = alias[a], set()
        while t in alias and t not in seen:
            seen.add(t)
            t = alias[t]
        if t in names:
            names[a] = names[t]
    return names


NAME = _method_names()
OUT = ROOT / os.environ.get("PQDE_FIG_OUT", "paper/figures/exp")

DS_ORDER = ["adult", "acsincome", "tax", "compas", "law", "meps"]  # refinement pairs only (2026-11-27)
# CQA and contrast datasets, out of the experiments for now: "tax_dirty", "hospital", "ipums"
DS_TITLE = {"adult": "Adult", "acsincome": "ACSIncome", "tax": "Tax", "compas": "COMPAS", "law": "Law Students",
            "meps": "MEPS", "tax_dirty": "Tax-dirty (CQA)",
            "hospital": "Hospital (CQA)", "ipums": "IPUMS-CPS (contrast)",
            "adult_erica": r"Adult$^\dagger$", "compas_erica": r"COMPAS$^\dagger$",
            "healthcare_erica": "Healthcare"}
# PQDE_RT_EXTRA: datasets drawn in the running-time figures besides DS_ORDER (e.g. healthcare_erica)
RT_EXTRA = [d for d in os.environ.get("PQDE_RT_EXTRA", "").split(",") if d]
TIMEOUT_LABEL = "stopped at 30 min"
SURF = "#ffffff"
# C4 is a copy of H1 and R6 a copy of T2 (two searches returned the same pair); each is counted once
EXCLUDE = {"C4", "R6"}

plt.rcParams.update({
    "figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
    "font.size": 7, "axes.titlesize": 7, "axes.labelsize": 6.5, "xtick.labelsize": 6, "ytick.labelsize": 6,
    "legend.fontsize": 6.5, "lines.linewidth": 1.4, "lines.markersize": 3.5, "grid.linewidth": 0.5,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.5,
    "ytick.major.size": 2.5, "pdf.fonttype": 42,
})


def _save(fig, name: str) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / f"{name}.pdf"
    fig.savefig(p, bbox_inches="tight", pad_inches=0.02)
    fig.savefig(p.with_suffix(".png"), dpi=200, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return p


def _save_rows(fig, name: str, rows: list, suffixes: list[str]) -> list[Path]:
    """Also save each row of axes as its own file, ``{name}_{suffix}.pdf``, for subfigures (user, 2026-11-29).

    Every part spans the same horizontal extent as the whole figure, so the parts align when placed at the
    same width; the first part reaches up to the top (the shared legend), the last down to the bottom, and
    the cut between two rows lies halfway between them.  Call before ``_save``, which closes the figure.
    """
    from matplotlib.transforms import Bbox
    OUT.mkdir(parents=True, exist_ok=True)
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    full = fig.get_tightbbox(r)  # inches
    ext = []
    for axs in rows:
        bbs = [ax.get_tightbbox(r) for ax in axs if ax.get_visible() and ax.axison]
        ext.append((min(b.y0 for b in bbs) / fig.dpi, max(b.y1 for b in bbs) / fig.dpi))
    cuts = [full.y1 + 0.02] + [(ext[i][0] + ext[i + 1][1]) / 2 for i in range(len(ext) - 1)] + [full.y0 - 0.02]
    out = []
    for i, suf in enumerate(suffixes):
        bb = Bbox([[full.x0 - 0.02, cuts[i + 1]], [full.x1 + 0.02, cuts[i]]])
        q = OUT / f"{name}_{suf}.pdf"
        fig.savefig(q, bbox_inches=bb)
        fig.savefig(q.with_suffix(".png"), dpi=200, bbox_inches=bb)
        out.append(q)
    return out


def _drop(df: pd.DataFrame) -> pd.DataFrame:
    return df[~df.pair.isin(EXCLUDE)] if "pair" in df else df


def _datasets(df: pd.DataFrame) -> list[str]:
    have = set(df.dataset)
    return [d for d in DS_ORDER if d in have]


def _logx(ax, xs):
    xs = np.asarray(xs, dtype=float)
    if (xs <= 0).any():
        pos = xs[xs > 0]
        ax.set_xscale("symlog", linthresh=float(pos.min()), linscale=0.4)
    else:
        ax.set_xscale("log")


# ----------------------------------------------------------------------------- quality (E2 + E6)

QUALITY_SERIES = [  # (column, label, colour, marker, linestyle)
    ("ratio_B3_mean", "ApproxRatio vs filtered optimum", P.BLUE, "o", "-"),
    ("ratio_B1_mean", "ApproxRatio vs B1", P.BLUE, "o", ":"),
    ("attr_precision_B3_mean", "attribute precision", P.ORANGE, "s", "-"),
    ("precision_at_k_B3_mean", "precision@k", P.AQUA, "^", "-"),
]


def _quality_row(axes, summ: pd.DataFrame, dss: list[str], xlabel: str, logx: bool, first_row: bool,
                 xfmt=None):
    for j, ds in enumerate(dss):
        ax = axes[j]
        sub = summ[summ.dataset == ds].groupby("value", as_index=False).mean(numeric_only=True).sort_values("value")
        for col, lab, c, mk, ls in QUALITY_SERIES:
            ax.plot(sub.value, sub[col], color=c, marker=mk, linestyle=ls, label=lab,
                    markerfacecolor=SURF if ls == ":" else c)
        if logx:
            _logx(ax, sub.value)
        top = float(np.nanmax(sub[[c for c, *_ in QUALITY_SERIES]].to_numpy()))
        ax.set_ylim(0, max(1.1, top + 0.08))  # keep every point (ratios to B1 can exceed 1) inside the frame
        ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.axhline(1.0, color=P.MUTED, linewidth=0.5, zorder=0)
        if j:
            ax.set_yticklabels([])
        if first_row:
            ax.set_title(f"{DS_TITLE[ds]} ({summ[summ.dataset == ds].pair.nunique()})")
        ax.set_xlabel(xlabel)
        if xfmt:
            xfmt(ax, sub.value)


def _rescored(name: str) -> pd.DataFrame:
    """Rows of results/rescored/<name>.csv (scored against the brute force at the default gamma)."""
    acc = ROOT / os.environ.get("PQDE_ACC_RESULTS", "results")  # accuracy: always the main results by default
    df = pd.read_csv(acc / "rescored" / f"{name}.csv")
    if "dataset" not in df or df.dataset.isna().any():  # the B1 rows carry the pair only
        df["dataset"] = df.pair.map(pd.read_csv(acc / "rescored" / "bf.csv").set_index("pair").dataset)
    return _drop(df)


def _curve(df: pd.DataFrame, x: str, col: str) -> pd.DataFrame:
    """Per dataset and x: mean over the pairs of the per-pair mean."""
    pp = df.groupby(["dataset", "pair", x], as_index=False)[col].mean()
    return pp.groupby(["dataset", x], as_index=False)[col].mean()


# (source, x column, value column, label, colour, marker, linestyle)
BF_SERIES_EPS = [("e2", "value", "ratio_BF", NAME["sys"], P.BLUE, "o", "-"),
                 ("e2_b1", "value", "ratio_BF", NAME['Bone'], P.BLUE, "o", ":"),
                 ("fixed", "epsilon", "ratio_BF", NAME["sys"] + r", $\gamma$ fixed", P.MAGENTA, "D", "--"),
                 ("single", "epsilon", "ratio_BF", NAME["SingleStage"], P.AQUA, "^", "--"),
                 ("e2", "value", "attr_at_k_BF", f"attribute@k ({NAME['sys']})", P.ORANGE, "s", "-")]
BF_SERIES_GAMMA = [("e6", "value", "ratio_BF", NAME["sys"], P.BLUE, "o", "-"),
                   ("e6_b1", "value", "ratio_BF", NAME['Bone'], P.BLUE, "o", ":"),
                   ("e6", "value", "attr_at_k_BF", f"attribute@k ({NAME['sys']})", P.ORANGE, "s", "-")]


def fig_quality() -> Path:
    """ApproxRatio against the brute force (default gamma) and attribute@k, against eps and gamma."""
    src = {"e2": _rescored("e2"), "e2_b1": _rescored("e2_b1"), "e6": _rescored("e6"), "e6_b1": _rescored("e6_b1")}
    comp = _rescored("e8_competitors")
    src["single"] = comp[comp.method == "SingleStage"]
    src["fixed"] = _rescored("e8_fixed_gamma")
    dss = _datasets(src["e2"])
    fig, axes = plt.subplots(2, len(dss), figsize=(7.05, 2.3), squeeze=False, sharex="row")
    rows = [(BF_SERIES_EPS, r"privacy budget $\epsilon$", [0.1, 1, 10], ["0.1", "1", "10"]),
            (BF_SERIES_GAMMA, r"$\gamma$ / default $\gamma$", [0, 0.1, 1, 10], ["0", ".1", "1", "10"])]
    for r, (series, xlabel, ticks, ticklabels) in enumerate(rows):
        for j, ds in enumerate(dss):
            ax = axes[r, j]
            for name, x, col, lab, c, mk, ls in series:
                cv = _curve(src[name][src[name].dataset == ds], x, col).sort_values(x)
                ax.plot(cv[x], cv[col], color=c, marker=mk, linestyle=ls, label=lab,
                        markerfacecolor=SURF if ls != "-" else c)
                _logx(ax, cv[x])
            ax.set_xticks(ticks)
            ax.set_xticklabels(ticklabels)
            ax.set_ylim(0, 1.05)
            ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
            ax.axhline(1.0, color=P.MUTED, linewidth=0.5, zorder=0)
            ax.axvspan(0.85, 1.18, color=P.MUTED, alpha=0.18, linewidth=0, zorder=0)
            if j:
                ax.set_yticklabels([])
            if r == 0:
                ax.set_title(f"{DS_TITLE[ds]} ({src['e2'][src['e2'].dataset == ds].pair.nunique()})")
            ax.set_xlabel(xlabel, labelpad=1)
            ax.tick_params(axis="x", pad=1.5)
        axes[r, 0].set_ylabel("score", labelpad=1)
    h, l = axes[0, 0].get_legend_handles_labels()
    fig.tight_layout(h_pad=0.25, w_pad=0.3, rect=(0, 0, 1, 0.93))
    fig.legend(h, l, loc="upper center", ncol=5, bbox_to_anchor=(0.5, 1.0), handlelength=1.8, columnspacing=1.2)
    _save_rows(fig, "quality", [axes[0], axes[1]], ["eps", "gamma"])  # subfigures (a) and (b)
    return _save(fig, "quality")


# ----------------------------------------------------------------------------- view stage (E3)

def fig_view_stage() -> Path:
    vs = _drop(pd.read_csv(RES / "e3" / "view_stage_summary.csv"))
    fig, ax = plt.subplots(figsize=(3.3, 1.38))
    colours = [P.BLUE, P.ORANGE, P.AQUA, P.YELLOW, P.MAGENTA, "#6250d6"]
    markers = ["o", "s", "^", "D", "P", "v"]
    for i, ds in enumerate(_datasets(vs)):
        sub = vs[vs.dataset == ds].groupby("eps_P", as_index=False).overlap.mean()
        ax.plot(sub.eps_P, sub.overlap, color=colours[i], marker=markers[i], label=DS_TITLE[ds].split(" (")[0])
    ax.set_xscale("log")
    ax.axvline(1 / 3, color=P.MUTED, linewidth=0.6, linestyle="--", zorder=0)
    ax.set_xlabel(r"view-stage budget $\epsilon_P$ (default $1/3$)")
    ax.set_ylabel(r"overlap with exact top-$\tau$")
    ax.set_ylim(0, 1.03)
    ax.legend(ncol=2, loc="lower right", fontsize=5.6, handlelength=1.2, columnspacing=0.5, labelspacing=0.2,
              borderaxespad=0.2, markerscale=0.85)
    fig.tight_layout()
    return _save(fig, "view_stage")


# ----------------------------------------------------------------------------- running time (E4)

SWEEPS = [("k", r"$k$", False), ("data_fraction", r"$N$ (fraction)", False), ("epsilon", r"$\epsilon$", True),
          ("view_fraction", r"$|\mathcal{P}|$ (fraction)", False), ("tau", r"$\tau$", True),
          ("gamma_mult", r"$\gamma$ / default $\gamma$", True)]
# B3 is not used in the paper; PQDE_RT_METHODS (comma-separated) overrides the methods drawn
RT_METHODS = tuple(os.environ.get("PQDE_RT_METHODS", "PRIV_EXPL,B1,B2,OPT_PRIV_EXPL").split(","))
RT_LABEL = {"PRIV_EXPL": NAME["sys"], "B1": NAME["Bone"], "B2": NAME["Btwo"], "B3": NAME["Bthree"],
            "OPT_PRIV_EXPL": NAME["sysopt"], "OPT": NAME["BF"], "SINGLE_STAGE": NAME["SingleStage"],
            "EXH_ALL": NAME.get("TopKExh", "TopKExhaustive"), "EXH_NAIVE": NAME.get("FullExh", "FullExhaustive"),
            "EXH_TOPTAU": NAME["Btwo"]}


def _rt_panel(ax, sub: pd.DataFrame, x: str, logx: bool, limit: float, logy: bool = True):
    for m in RT_METHODS:
        d = sub[sub.method == m].sort_values(x)
        if d.empty:
            continue
        to = d.timeout.astype(bool)
        c, mk = P.METHOD_COLORS[m], P.METHOD_MARKERS[m]
        ax.plot(d[x][~to], d.total_s[~to], color=c, marker=mk, label=RT_LABEL[m],
                linewidth=1.8 if m == "PRIV_EXPL" else 1.2, zorder=3 if m == "PRIV_EXPL" else 2,
                linestyle="-")
        if to.any():
            xs = list(d[x][~to].tail(1)) + list(d[x][to])
            ys = list(d.total_s[~to].tail(1)) + [limit] * int(to.sum())
            ax.plot(xs, ys, color=c, linestyle=":", linewidth=1.0)
            ax.plot(d[x][to], [limit] * int(to.sum()), linestyle="none", marker="x", color=c, markersize=4.5,
                    markeredgewidth=1.3, label=TIMEOUT_LABEL)
    if logy:
        ax.set_yscale("log")
    else:
        ax.set_ylim(bottom=0)
    if logx:
        _logx(ax, sub[x])


def fig_runtime_grid(raw_path: Path | None = None, datasets: list[str] | None = None,
                     name: str = "runtime_grid") -> Path:
    """Running time against each parameter, one row per dataset. ``datasets``: only these rows (in DS_ORDER);
    the chapter shows Adult, ACSIncome and COMPAS and the appendix all six (user, 2026-11-29)."""
    raw = pd.read_csv(raw_path or RES / "e4" / "raw" / "runtime.csv")
    raw = _drop(raw).copy()
    # tau = "all" is |P| of each pair, which differs between the pairs of a dataset (contrasts drop
    # the group attribute): put it at one point, the mean |P| of the dataset
    is_all = (raw.sweep == "tau") & (raw.value == raw.groupby("pair").P.transform("max"))
    raw.loc[is_all, "value"] = raw.loc[is_all, "dataset"].map(
        raw[is_all].groupby("dataset").value.mean().round())
    pts = e4_scalability.points(raw)
    limit = float(json.loads((RES / "e4" / "metadata.json").read_text()).get("timeout_s", 60)) \
        if (RES / "e4" / "metadata.json").exists() else 60.0
    dss = _datasets(pts) + [d for d in RT_EXTRA if d in set(pts.dataset)]
    if datasets:
        dss = [d for d in dss if d in datasets]
    keep = os.environ.get("PQDE_RT_SWEEPS")  # e.g. k,data_fraction,view_fraction,tau (eps, gamma: no effect on time)
    sweeps = [s for s in SWEEPS if s[0] in set(pts.sweep) and (not keep or s[0] in keep.split(","))]
    EXH = ["B2", "EXH_ALL", "EXH_NAIVE", "EXH_TOPTAU"]
    # PQDE_RT_SPLIT_K=1: k in two columns, the other methods (linear axis) and the exhaustive searches (log axis)
    split_k = bool(os.environ.get("PQDE_RT_SPLIT_K")) and any(s[0] == "k" for s in sweeps)
    cols = []  # (data sweep, label, log x, methods: "all" / "fast" / "exh")
    for sw, xl, logx in sweeps:
        if sw == "k" and split_k:
            cols += [(sw, xl, logx, "fast"), (sw, xl + ", exhaustive searches", logx, "exh")]
        else:
            cols.append((sw, xl, logx, "all"))
    # PQDE_RT_SCALE=linear: a linear y axis of its own in every panel but k (log: the exhaustive searches),
    # so that the growth of the other methods shows; default: log, one y axis per row
    linear = os.environ.get("PQDE_RT_SCALE", "log") == "linear"
    fig, axes = plt.subplots(len(dss), len(cols), figsize=(7.05, 0.8 * len(dss) + 0.42), squeeze=False,
                             sharey=False if linear else "row", sharex="col")
    plain = FuncFormatter(lambda v, _: f"{v:g}")
    xticks = {"k": [2, 4, 6, 8, 10], "epsilon": [0.1, 1, 10], "tau": [5, 50, 500], "gamma_mult": [0, 0.1, 1, 10]}
    for i, ds in enumerate(dss):
        for j, (sw, xl, logx, which) in enumerate(cols):
            ax = axes[i, j]
            sub = pts[(pts.dataset == ds) & (pts.sweep == sw)].rename(columns={"value": sw})
            if sw == "data_fraction":
                sub = sub[sub[sw] <= 1.0]
            logy = not linear or (sw == "k" and which != "fast")
            if which == "fast" or (os.environ.get("PQDE_RT_EXH_K_ONLY") and sw != "k"):
                sub = sub[~sub.method.isin(EXH)]  # exhaustive searches in their own k column (or the k column only)
            elif which == "exh":
                sub = sub[sub.method.isin(EXH)]
            _rt_panel(ax, sub, sw, logx, limit, logy=logy)
            if logy:
                ax.axhline(limit, color=P.MUTED, linewidth=0.5, linestyle=":", zorder=0)
                ax.yaxis.set_major_formatter(plain)
                ax.yaxis.set_minor_formatter(NullFormatter())
            else:
                ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(nbins=4))
                ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
            if sw in xticks:
                ax.set_xticks(xticks[sw])
                ax.xaxis.set_major_formatter(plain)
                ax.xaxis.set_minor_formatter(NullFormatter())
            if sw == "gamma_mult":
                ax.set_xlim(left=0)
            if i == 0:
                ax.set_title(xl, pad=3)
            ax.tick_params(axis="both", pad=1.5)
            if j == 0:
                ax.set_ylabel(DS_TITLE[ds].split(" (")[0] + " (s)", fontsize=6.5, labelpad=1)
    handles, labels = [], []
    for ax in axes.ravel():
        for h, lab in zip(*ax.get_legend_handles_labels()):
            if lab not in labels:
                handles.append(h)
                labels.append(lab)
    jlog = next((j for j, c in enumerate(cols) if not linear or (c[0] == "k" and c[3] != "fast")), None)
    for i in range(len(dss) if jlog is not None else 0):  # y ticks of the log column: 1-3-10 steps, or decades
        lo, hi = axes[i, jlog].get_ylim()
        subs = (1.0,) if hi / max(lo, 1e-12) > 1e4 else (1.0, 3.0)
        axes[i, jlog].yaxis.set_major_locator(LogLocator(base=10, subs=subs, numticks=12))
        axes[i, jlog].yaxis.set_major_formatter(plain)
    if TIMEOUT_LABEL in labels:  # one grey cross for the runs stopped at the limit, at the end of the legend
        i = labels.index(TIMEOUT_LABEL)
        handles.pop(i), labels.pop(i)
        handles.append(matplotlib.lines.Line2D([], [], linestyle="none", marker="x", color=P.MUTED, markersize=4.5,
                                               markeredgewidth=1.3))
        labels.append(TIMEOUT_LABEL)
    rows = 1 if len(labels) <= 8 else 2
    top = 1 - (0.2 if rows == 1 else 0.34) / fig.get_figheight()
    fig.tight_layout(h_pad=0.15, w_pad=0.3, rect=(0, 0, 1, top))
    fig.align_ylabels(axes[:, 0])  # the dataset labels on one vertical line, whatever the width of the ticks
    fig.legend(handles, labels, loc="upper center", ncol=-(-len(labels) // rows), bbox_to_anchor=(0.5, 1.0),
               handlelength=1.6, columnspacing=1.0)
    return _save(fig, name)


# ----------------------------------------------------------------------------- E5: methods, B2 growth

def fig_runtime_methods() -> Path:
    dp = _drop(pd.read_csv(RES / "e5" / "raw" / "default_point.csv"))
    per_pair = dp.groupby(["dataset", "pair", "method"], as_index=False).agg(total_s=("total_s", "median"),
                                                                             timeout=("timeout", "max"))
    g = per_pair.groupby(["dataset", "method"], as_index=False).agg(total_s=("total_s", "mean"),
                                                                    timeout=("timeout", "mean"))
    dss = _datasets(g)
    methods = ([m for m in RT_METHODS if m in set(g.method)] if "PQDE_RT_METHODS" in os.environ
               else ["PRIV_EXPL", "OPT_PRIV_EXPL", "B1", "B2", "B3"])
    growth = _drop(pd.read_csv(RES / "e5" / "raw" / "b2_growth.csv"))
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.05, 1.75), gridspec_kw={"width_ratios": [1.9, 1]})
    w = 0.8 / len(methods)
    x = np.arange(len(dss))
    for i, m in enumerate(methods):
        vals = [float(g[(g.dataset == d) & (g.method == m)].total_s.mean()) for d in dss]
        tos = [float(g[(g.dataset == d) & (g.method == m)].timeout.mean()) for d in dss]
        bars = a.bar(x + (i - (len(methods) - 1) / 2) * w, vals, w * 0.88, color=P.METHOD_COLORS[m], label=RT_LABEL[m])
        for bx, t in zip(bars, tos):
            if t > 0:
                bx.set_hatch("////")
                bx.set_edgecolor(SURF)
    a.set_yscale("log")
    a.set_xticks(x)
    a.set_xticklabels([DS_TITLE[d].split(" (")[0] for d in dss])
    a.set_ylabel("end-to-end time (s)")
    a.legend(ncol=min(len(methods), 5), loc="upper center", bbox_to_anchor=(0.5, 1.2 if len(methods) <= 5 else 1.45),
             handlelength=1.2, columnspacing=0.9)
    a.grid(axis="x", visible=False)
    colours = [P.BLUE, P.ORANGE, P.AQUA, P.YELLOW, P.MAGENTA, "#6250d6"]
    markers = ["o", "s", "^", "D", "P", "v"]
    for i, ds in enumerate(_datasets(growth)):
        sub = growth[growth.dataset == ds].groupby("pool_size", as_index=False).agg(
            b2=("b2_total_s", "mean"), to=("timeout", "max"))
        ok = ~sub.to.astype(bool)
        b.plot(sub.pool_size[ok], sub.b2[ok], color=colours[i], marker=markers[i],
               label=DS_TITLE[ds].split(" (")[0])
        if (~ok).any():
            b.plot(sub.pool_size[~ok], sub.b2[~ok], linestyle="none", marker="x", color=colours[i], markersize=5)
    b.set_yscale("log")
    b.set_xlabel("B2 candidate pool size")
    b.set_ylabel("B2 time (s)")
    b.legend(ncol=2, fontsize=5.5, loc="lower right", handlelength=1.2, columnspacing=0.6)
    fig.tight_layout(w_pad=1.0)
    return _save(fig, "runtime_methods")


# ----------------------------------------------------------------------------- E7: |Attrs|

def _common_range(df: pd.DataFrame, x: str = "value") -> pd.DataFrame:
    """Keep the values of ``x`` (|Attrs|) that every pair of a dataset reaches.  The contrasts have one or two
    explanation attributes fewer than the refinements of their dataset (the grouping attribute and its proxies are
    excluded), so past their largest |Attrs| a mean over the pairs would average the refinements alone and jump
    (user, 2026-11-30)."""
    top = df.groupby(["dataset", "pair"])[x].max().groupby(level=0).min()
    return df[df[x] <= df.dataset.map(top)]


def fig_attrs() -> Path:
    """Top: end-to-end time against |Attrs| (median of the 10 runs, one per attribute order, mean over
    the runtime pairs). Bottom: accuracy against |Attrs| (40 runs per point, mean over all pairs)."""
    rt = _common_range(_drop(pd.read_csv(RES / "e7" / "raw" / "runtime.csv")))
    acc = _common_range(_rescored("e7"))
    limit = 1800.0
    per = rt.groupby(["dataset", "pair", "value", "method"], as_index=False).agg(
        total_s=("total_s", "median"), timeout=("timeout", "max"))
    pts = per.groupby(["dataset", "value", "method"], as_index=False).agg(total_s=("total_s", "mean"),
                                                                       timeout=("timeout", "max"))
    asum = acc.groupby(["dataset", "pair", "value"], as_index=False)[["ratio_BF", "attr_at_k_BF"]].mean()
    dss = [d for d in DS_ORDER if d in set(pts.dataset) | set(asum.dataset)]
    fig, axes = plt.subplots(2, len(dss), figsize=(7.05, 2.35), squeeze=False)
    plain = FuncFormatter(lambda v, _: f"{v:g}")
    k7_path = RES / "e7" / "raw" / "runtime_k7.csv"
    k7 = None
    if k7_path.exists():  # B2 at k = 7, where its search grows fastest with |Attrs|
        r7 = _common_range(_drop(pd.read_csv(k7_path)))
        k7m = os.environ.get("PQDE_K7_METHOD", "B2")  # the exhaustive search drawn at k = 7
        r7 = r7[r7.method == k7m].groupby(["dataset", "pair", "value"], as_index=False).agg(
            total_s=("total_s", "median"), timeout=("timeout", "max"))
        k7 = r7.groupby(["dataset", "value"], as_index=False).agg(total_s=("total_s", "mean"), timeout=("timeout", "max"))
    for j, ds in enumerate(dss):
        ax = axes[0, j]
        sub = pts[pts.dataset == ds].rename(columns={"value": "n"})
        _rt_panel(ax, sub, "n", False, limit)
        allt = list(sub.total_s)
        if k7 is not None and (k7.dataset == ds).any():
            d7 = k7[k7.dataset == ds].sort_values("value")
            to = d7.timeout.astype(bool)
            k7m = os.environ.get("PQDE_K7_METHOD", "B2")
            c = P.METHOD_COLORS[k7m]
            ax.plot(d7.value[~to], d7.total_s[~to], color=c, linestyle="--", marker="^", markerfacecolor=SURF,
                    linewidth=1.0, label=RT_LABEL[k7m] + ", $k=7$")
            if to.any():
                ax.plot(list(d7.value[~to].tail(1)) + list(d7.value[to]), list(d7.total_s[~to].tail(1)) + [limit] * int(to.sum()),
                        color=c, linestyle=":", linewidth=1.0)
                ax.plot(d7.value[to], [limit] * int(to.sum()), linestyle="none", marker="x", color=c, markersize=4.5,
                        markeredgewidth=1.3, label=TIMEOUT_LABEL)
            allt += list(d7.total_s)
        lo, hi = float(min(allt)) / 1.5, float(max(allt)) * 1.5
        if hi / lo < 10:  # at least one decade, so that run-to-run noise does not read as a trend
            mid = (lo * hi) ** 0.5
            lo, hi = mid / 10 ** 0.5, mid * 10 ** 0.5
        ax.set_ylim(lo, hi)
        wide = np.log10(hi / lo) > 2.5  # over several decades, label the decades only
        ax.yaxis.set_major_locator(LogLocator(base=10, subs=(1.0,) if wide else (1.0, 2.0, 5.0), numticks=10))
        ax.yaxis.set_major_formatter(plain)
        ax.yaxis.set_minor_formatter(NullFormatter())
        ax.set_title(f"{DS_TITLE[ds]}", pad=3)
        ax.tick_params(axis="both", pad=1.5)
        if j == 0:
            ax.set_ylabel("time (s)", labelpad=1)
        ax = axes[1, j]
        sub = asum[asum.dataset == ds].groupby("value", as_index=False).mean(numeric_only=True).sort_values("value")
        for col, lab, c, mk in (("ratio_BF", "ApproxRatio", P.BLUE, "o"),
                                ("attr_at_k_BF", "attribute@k", P.ORANGE, "s")):
            ax.plot(sub.value, sub[col], color=c, marker=mk, label=lab)
        ax.set_ylim(0, 1.1)
        ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.axhline(1.0, color=P.MUTED, linewidth=0.5, zorder=0)
        if j:
            ax.set_yticklabels([])
        ax.set_xlabel(r"$|\mathit{Attrs}|$", labelpad=1)
        ax.tick_params(axis="both", pad=1.5)
        if j == 0:
            ax.set_ylabel("score", labelpad=1)
        for a in axes[:, j]:
            a.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True, nbins=5))
    def legend_of(axs):
        hs, ls = [], []
        for ax in axs:
            for h, lab in zip(*ax.get_legend_handles_labels()):
                if lab not in ls:
                    hs.append(h)
                    ls.append(lab)
        return hs, ls

    hs, ls = legend_of(axes[0])
    if TIMEOUT_LABEL in ls:  # one grey cross, at the end of the legend
        i = ls.index(TIMEOUT_LABEL)
        hs.pop(i), ls.pop(i)
        hs.append(matplotlib.lines.Line2D([], [], linestyle="none", marker="x", color=P.MUTED, markersize=4.5,
                                          markeredgewidth=1.3))
        ls.append(TIMEOUT_LABEL)
    fig.tight_layout(h_pad=0.3, w_pad=0.3, rect=(0, 0, 1, 1 - 0.36 / fig.get_figheight()))
    fig.legend(hs, ls, loc="upper center", ncol=-(-len(ls) // 2), bbox_to_anchor=(0.5, 1.0), fontsize=6,
               handlelength=1.6, columnspacing=1.0)
    axes[1, 0].legend(*legend_of(axes[1]), loc="lower right", fontsize=5.5, handlelength=1.4, borderaxespad=0.3,
                      labelspacing=0.25)  # the scores: inside the first panel, where it is empty
    _save_rows(fig, "attrs", [axes[0], axes[1]], ["time", "quality"])  # subfigures (a) and (b)
    return _save(fig, "attrs")


# ----------------------------------------------------------------------------- case studies

# long category names of the case-study panels, shortened so that every tick label is distinct
LABEL_ABBREV = {
    "Associate's degree, academic program": "Assoc. (academic)",
    "Associate's degree, occupational/vocational program": "Assoc. (vocational)",
    "High school diploma or equivalent": "High school",
    "Some college but no degree": "Some college",
    "Wage/salary, private": "Private wage/salary",
    "Self-employed, not incorporated": "Self-empl. (not inc.)",
    "Self-employed, incorporated": "Self-empl. (inc.)",
    "Local government employee": "Local government",
    "State government employee": "State government",
    "Federal government employee": "Federal government",
}


def _bin_label(b: str, n: int = 20) -> str:
    """Interval bins with large endpoints in k-notation, e.g. (66685, 199999] -> (66.7k, 200k]."""
    import re

    if str(b) in LABEL_ABBREV:
        return LABEL_ABBREV[str(b)]

    m = re.fullmatch(r"([\[(])\s*([-\d.]+),\s*([-\d.]+)([\])])", str(b))
    if m:
        def k(x: str) -> str:
            v = float(x)
            if abs(v) >= 1000:
                v = round(v / 1000, 1)
                return (f"{v:g}" if v < 100 else f"{round(v):d}") + "k"
            return f"{v:g}"
        return f"{m.group(1)}{k(m.group(2))}, {k(m.group(3))}{m.group(4)}"
    return P._short(str(b), n)


# legends of the released histograms (user, 2026-11-29): "Noisy Q1", "Noisy Q2", "real values"
def fig_case(pid: str, rounds: list[int] | None, name: str, q_names=("Q", "Q'"), subdir: str = "e1",
             width: float = 7.05, max_bins: int = 6) -> Path:
    """Released (noisy) histograms of the explanations of release 1 (all k unless ``rounds``), exact
    counts as ticks; each panel title says in how many of the releases the explanation appears."""
    rep = json.loads((RES / subdir / pid / "report.json").read_text())
    expl = [e for e in rep["explanations"] if rounds is None or e["round"] in rounds]
    n_rel = rep.get("releases", {}).get("n", 1)
    fig, axes = plt.subplots(1, len(expl), figsize=(width, 1.75), squeeze=False)
    axes[0, 0].set_ylabel("count", fontsize=6)
    for ax, e in zip(axes[0], expl):
        bins = e["bins"]
        h1, h2 = np.asarray(e["noisy_h1"]), np.asarray(e["noisy_h2"])
        x1, x2 = np.asarray(e["exact_h1"]), np.asarray(e["exact_h2"])
        nz = np.flatnonzero((x1 + x2) > 0)
        order = np.sort(nz[np.argsort(-np.abs(x1 - x2)[nz], kind="stable")[:max_bins]])
        xs = np.arange(len(order))
        ax.bar(xs - 0.2, h1[order], 0.38, color=P.BLUE, label=f"Noisy {q_names[0]}")
        ax.bar(xs + 0.2, h2[order], 0.38, color=P.ORANGE, label=f"Noisy {q_names[1]}")
        ax.plot(xs - 0.2, x1[order], linestyle="none", marker="_", color=P.INK, markersize=6, markeredgewidth=1.0)
        ax.plot(xs + 0.2, x2[order], linestyle="none", marker="_", color=P.INK, markersize=6, markeredgewidth=1.0,
                label="real values")
        ax.set_xticks(xs)
        ax.set_xticklabels([_bin_label(bins[i]) for i in order], rotation=40, ha="right", fontsize=5.2)
        parts = [P._short(x, 24) for x in str(e["view"]).split(" AND ")]
        title = ("\n".join(parts[:-1] + [parts[-1] + f" by {e['attr']}"]) if len(parts) > 1
                 else f"{parts[0]}\nby {e['attr']}")
        if n_rel > 1 and "share_of_releases_with_this_explanation" in e:
            title = f"({e['round']}) " + title + f"\nin {round(e['share_of_releases_with_this_explanation'] * n_rel)}/{n_rel} releases"
        ax.set_title(title, fontsize=5.6)
        ax.grid(axis="x", visible=False)
        ax.axhline(0, color=P.MUTED, linewidth=0.5)
    h, lab = axes[0, 0].get_legend_handles_labels()
    fig.legend(h, lab, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.12), handlelength=1.2)
    fig.tight_layout(w_pad=0.4)
    return _save(fig, name)


CASES = [("A2", "case_a2", ("$Q_1$", "$Q_2$")), ("ACS_Q1C1", "case_acs", ("$Q_1$", "$Q_2$")),
         ("CO1", "case_co1", ("$Q_1$", "$Q_2$")), ("XS1", "case_sx1", ("$Q_1$", "$Q_2$"))]
# CQA and contrast case studies, out of the chapter for now:
# CASES = [("A2", "case_a2", ("$Q_1$", "$Q_2$")), ("ACS_Q1C1", "case_acs", ("$Q_1$", "$Q_2$")),
#          ("C1", "case_c1", ("$Q_1$", r"$Q_2=Q_\Sigma$")), ("I1", "case_i1", ("$Q_1$ (men)", "$Q_2$ (women)"))]


def fig_cases() -> list[Path]:
    """The case-study figure: all explanations of the first of the ten releases, one row per pair
    (user, 2026-11-28: one compact figure instead of one per pair; fig_case draws the old ones).  Each row is
    also its own file, cases_{a1,s1,co1,sx1}.pdf, for subfigures in the appendix (user, 2026-11-30)."""
    return [fig_cases_compact("pair", None, 7.05, "cases", cases=tuple(pid for pid, _, _ in CASES), row_parts=True)]


def main() -> None:
    for fn in (fig_quality, fig_view_stage, fig_runtime_methods, fig_runtime_grid, fig_cases):
        try:
            print(fn())
        except FileNotFoundError as e:
            print(f"skip {fn.__name__}: {e}")


if __name__ == "__main__":
    main()


# ----------------------------------------------------------------------------- compact case studies (one figure)

ATTR_SHORT = {"OCCP_bucket": "occupation", "RAC1P": "race", "RELP": "relationship", "SCHL": "education",
              "WKHP": "hours", "COW": "worker class", "decile_score": "risk score", "priors_count": "priors",
              "maritalStatus": "marital status", "is_recid": "reoffended", "hoursPerWeek": "hours"}
CASE_TITLE = {"A2": "A1 (Adult)", "ACS_Q1C1": "S1 (ACSIncome)", "CO1": "C1 (COMPAS)",
              "XS1": "SX1 (ACSIncome)"}  # paper IDs (internal A2 = A1; contrasts XS1 = SX1)
CASE_FILE = {"A2": "a1", "ACS_Q1C1": "s1", "CO1": "co1", "XS1": "sx1"}
# Figure 4: two of the five explanations of release 1 of each case study (rounds of the release). A2 and C1: the
# two in the most releases; S1: occupation and education, since relationship, in all ten releases, says little
# about the refinement (user, 2026-11-29)
# SX1, the contrast (men against women, DPXPlain's default question on ACSIncome; user, 2026-11-30): occupation and
# hours, the two attributes on which the populations differ most (explanations 2, 3 repeat occupation)
CASES_TOP2 = {"A2": [1, 4], "ACS_Q1C1": [1, 4], "CO1": [1, 2], "XS1": [1, 4]}


def fig_cases_top2() -> Path:
    """Figure 4: one subfigure per case study (cases_top2_{a2,s1,co1}.pdf) and the whole (cases_top2.pdf)."""
    return fig_cases_compact("pair", 2, 3.33, "cases_top2", cases=tuple(CASES_TOP2), row_parts=True,
                             rounds=CASES_TOP2)
BIN_SHORT = {"Prof-specialty": "Prof-spec.", "Exec-managerial": "Exec-man.", "Adm-clerical": "Adm-cler.",
             "Tech-support": "Tech-supp.", "Married-civ-spouse": "Married", "Married-spouse-absent": "Married-abs.", "Never-married": "Never-marr.",
             "Not-in-family": "Not-in-fam.", "Other-relative": "Other-rel.", "Self-emp-not-inc": "Self-emp.",
             "Self-emp-inc": "Self-emp-inc", "reference-person": "householder", "biological-child": "child",
             "unmarried-partner": "partner", "housemate-roommate": "roommate", "some college": "some coll.",
             "African-American": "Afr.-Amer.", "other-race": "other", "two-or-more": "two+",
             # ACS occupation groups (Erica's buckets, pqde.data.sources._OCC_RANGES) by name instead of their codes,
             # so that the captions need no list of codes (user, 2026-11-30)
             "MBSA": "Management", "BOS": "Business", "FS": "Finance", "CMO": "Computing", "AEO": "Engineering",
             "LPSSO": "Science", "CSSO": "Social serv.", "LO": "Legal", "ETLO": "Education", "ASESMO": "Arts, media",
             "HPTO": "Healthcare", "HSO": "Health supp.", "PSO": "Protective", "FPASO": "Food", "BGCMO": "Cleaning",
             "PCSO": "Personal care", "SRO": "Sales", "OASO": "Office", "FFFO": "Farming", "CEO": "Construction",
             "EW": "Extraction", "IMRW": "Repair", "PO": "Production", "TMMO": "Transport", "MSO": "Military"}


def _short_view(view: str) -> str:
    import re
    parts = []
    for cond in str(view).split(" AND "):
        m = re.match(r"\s*(\w+)\s*=\s*'?([^']*)'?\s*$", cond)
        parts.append(f"{ATTR_SHORT.get(m.group(1), m.group(1))}={m.group(2)}" if m else cond)
    return ", ".join(parts)


def _kfmt(v, _):
    v = float(v)
    if abs(v) >= 1e6:
        return f"{v / 1e6:g}M"
    if abs(v) >= 1e3:
        return f"{v / 1e3:g}k"
    return f"{v:g}"


def fig_cases_compact(mode: str = "pair", top: int | None = None, width: float = 7.05, name: str = "cases",
                      cases=("A2", "ACS_Q1C1", "CO1", "XS1"), max_bins: int = 6, subdir: str = "e1",
                      rank: str = "releases", row_parts: bool = False, rounds: dict | None = None,
                      badges: bool = False) -> Path:
    """All case studies in one figure, one row per pair and one small panel per explanation of release 1.

    mode="pair": the released histograms of Q1 and Q2 side by side, exact counts as ticks.
    mode="change": one bar per bin, the released change Q2 - Q1 (orange: more in Q2, blue: more in Q1),
    the exact change as a tick.  ``top``: only the ``top`` explanations of release 1 (in release order), ranked
    by ``rank``: "score" = their utility (HD_gamma times the diversity discount; user, 2026-11-29: the most
    insightful), "releases" = the share of releases that contain them.
    ``badges``: the number of releases with the same explanation in the corner of each panel (off since the user's
    2026-11-30 comment: the text states it where it matters).
    """
    reps = {pid: json.loads((RES / subdir / pid / "report.json").read_text()) for pid in cases}
    sel = {}
    for pid, rep in reps.items():
        ex = rep["explanations"]
        if rounds and pid in rounds:  # an explicit choice, by the round of the release (user, 2026-11-29)
            ex = [e for e in ex if e["round"] in rounds[pid]]
        elif top:
            key = ((lambda e: -e["utility"]) if rank == "score"
                   else (lambda e: -e.get("share_of_releases_with_this_explanation", 0)))
            keep = sorted(ex, key=key)[:top]
            ex = [e for e in ex if e in keep]
        sel[pid] = ex
    ncol = max(len(v) for v in sel.values())
    panel_h = 1.05 if mode == "pair" else 0.95
    fig, axes = plt.subplots(len(cases), ncol, figsize=(width, panel_h * len(cases) + 0.35), squeeze=False)
    for i, pid in enumerate(cases):
        n_rel = reps[pid].get("releases", {}).get("n", 1)
        for j in range(ncol):
            ax = axes[i, j]
            if j >= len(sel[pid]):
                ax.axis("off")
                continue
            e = sel[pid][j]
            bins = e["bins"]
            h1, h2 = np.asarray(e["noisy_h1"]), np.asarray(e["noisy_h2"])
            x1, x2 = np.asarray(e["exact_h1"]), np.asarray(e["exact_h2"])
            nz = np.flatnonzero((x1 + x2) > 0)
            order = np.sort(nz[np.argsort(-np.abs(x1 - x2)[nz], kind="stable")[:max_bins]])
            xs = np.arange(len(order))
            if mode == "pair":
                ax.bar(xs - 0.2, h1[order], 0.38, color=P.BLUE, label="Noisy $Q_1$")
                ax.bar(xs + 0.2, h2[order], 0.38, color=P.ORANGE, label="Noisy $Q_2$")
                ax.plot(xs - 0.2, x1[order], ls="none", marker="_", color=P.INK, ms=4.5, mew=0.9)
                ax.plot(xs + 0.2, x2[order], ls="none", marker="_", color=P.INK, ms=4.5, mew=0.9,
                        label="real values")
            else:
                d = (h2 - h1)[order]
                ax.bar(xs, d, 0.62, color=[P.ORANGE if v >= 0 else P.BLUE for v in d])
                ax.plot(xs, (x2 - x1)[order], ls="none", marker="_", color=P.INK, ms=6, mew=0.9)
                ax.axhline(0, color=P.INK, lw=0.5)
            ax.set_xticks(xs)
            ax.set_xticklabels([BIN_SHORT.get(str(bins[i_]), _bin_label(bins[i_], 12)) for i_ in order], rotation=35,
                               ha="right", rotation_mode="anchor", fontsize=4.8)
            ax.tick_params(axis="x", length=0, pad=1)
            ax.tick_params(axis="y", labelsize=4.8, length=1.5, pad=1)
            ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(nbins=3))
            ax.yaxis.set_major_formatter(FuncFormatter(_kfmt))
            ax.grid(axis="x", visible=False)
            view = _short_view(e["view"])
            if len(view) > 25 * (width - 0.4) / ncol:  # narrow panels: one condition per line
                view = view.replace(", ", ",\n")
            ax.set_title(f"{view}\nby {ATTR_SHORT.get(e['attr'], e['attr'])}",
                         fontsize=5.0, pad=1.5, loc="left", linespacing=1.05)
            if badges and n_rel > 1 and "share_of_releases_with_this_explanation" in e:
                ax.set_title(f"{round(e['share_of_releases_with_this_explanation'] * n_rel)}/{n_rel}",
                             fontsize=4.8, pad=1.5, loc="right", color=P.MUTED)
            if j == 0:
                ax.set_ylabel(CASE_TITLE.get(pid, pid) + ("\ncount" if mode == "pair" else "\nchange"),
                              fontsize=5.6)
    if mode == "pair":
        h, lab = axes[0, 0].get_legend_handles_labels()
        order = [lab.index(x) for x in ("Noisy $Q_1$", "Noisy $Q_2$", "real values") if x in lab]
        h, lab = [h[i] for i in order], [lab[i] for i in order]
    else:
        from matplotlib.patches import Patch
        h = [Patch(color=P.ORANGE), Patch(color=P.BLUE),
             matplotlib.lines.Line2D([], [], ls="none", marker="_", color=P.INK, ms=6, mew=0.9)]
        lab = ["more in $Q_2$ (released)", "more in $Q_1$ (released)", "exact change (not released)"]
    fig.tight_layout(h_pad=0.35, w_pad=0.25, rect=(0, 0, 1, 1 - 0.22 / fig.get_figheight()))
    fig.legend(h, lab, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), fontsize=5.6, handlelength=1.2,
               frameon=False)
    if row_parts:  # one file per case study, for subfigures
        _save_rows(fig, name, [axes[i] for i in range(len(cases))], [CASE_FILE.get(c, c.lower()) for c in cases])
    return _save(fig, name)


# ----------------------------------------------------------------------------- Figure 2 (introduction)

FRAMEWORK_BLUE, FRAMEWORK_ORANGE = "#2D5F96", "#C45820"  # peeqblue / peeqorange of figures/framework_tikz.tex


def fig_candidates(seed: int = 0, max_bins: int = 6) -> Path:
    """The two candidates of Example 1.1 (A2, by occupation): (a) education = Masters, (b) education = Bachelors.

    Bars: the two histograms as PEEQ releases them at the default setting (Laplace noise of scale 2k/eps_H = 30
    per bar, one draw with a fixed seed); ticks: the exact counts (not released).  The bins of each panel are the
    ``max_bins`` with the largest exact difference, in domain order.  Single column, vector PDF.
    """
    from .algorithm import Params  # noqa: F401  (defaults below follow configs/experiments.yaml)
    from .mechanisms import laplace_mechanism
    from .pairs import resolve_pair
    from .stats import build_cache

    k, eps, share_h = 5, 1.0, 1 / 3
    eps_rel = eps * share_h / k
    pair = resolve_pair("A2")
    ds = pair.dataset
    cache = build_cache(ds, pair.q1, pair.q2, None, mode="direct", rep="none", hist="lazy")
    lab = {cache.view_label(i): i for i in range(cache.n_views)}
    dom = list(ds.domains["occupation"])
    rng = np.random.default_rng(seed)
    with plt.rc_context({"font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 6.3, "ytick.labelsize": 6.3,
                         "legend.fontsize": 6.5, "axes.titlesize": 7}):
        fig, axes = plt.subplots(1, 2, figsize=(3.33, 1.55), sharey=True)
        for ax, view, tag in zip(axes, ["education='Masters'", "education='Bachelors'"], ["(a)", "(b)"]):
            _, x1, x2 = cache.histograms(lab[view], "occupation")
            n1 = laplace_mechanism(x1, 2.0, eps_rel, rng)
            n2 = laplace_mechanism(x2, 2.0, eps_rel, rng)
            nz = np.flatnonzero((x1 + x2) > 0)
            order = np.sort(nz[np.argsort(-np.abs(x1 - x2)[nz], kind="stable")[:max_bins]])
            xs = np.arange(len(order))
            ax.bar(xs - 0.2, n1[order], 0.38, color=FRAMEWORK_BLUE, label="Noisy $Q_1$")
            ax.bar(xs + 0.2, n2[order], 0.38, color=FRAMEWORK_ORANGE, label="Noisy $Q_2$")
            ax.plot(xs - 0.2, x1[order], ls="none", marker="_", color=P.INK, ms=5, mew=0.9)
            ax.plot(xs + 0.2, x2[order], ls="none", marker="_", color=P.INK, ms=5, mew=0.9, label="real values")
            ax.axhline(0, color=P.INK, lw=0.5)
            ax.set_xticks(xs)
            ax.set_xticklabels([BIN_SHORT.get(dom[i], dom[i]) for i in order], rotation=40, ha="right",
                               rotation_mode="anchor")
            ax.tick_params(axis="x", length=0, pad=1)
            ax.tick_params(axis="y", length=2, pad=1)
            ax.grid(axis="x", visible=False)
            ax.grid(axis="y", linewidth=0.3, alpha=0.6)
            ax.set_title(tag, pad=2)
        axes[0].set_ylabel("tuples", labelpad=1)
        axes[0].yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(nbins=4))
        h, lab_ = axes[0].get_legend_handles_labels()
        want = ["Noisy $Q_1$", "Noisy $Q_2$", "real values"]
        h, lab_ = [h[lab_.index(w)] for w in want], want
        fig.tight_layout(w_pad=0.4, rect=(0, 0, 1, 1 - 0.17 / fig.get_figheight()))
        fig.legend(h, lab_, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), handlelength=1.2,
                   columnspacing=0.8, frameon=False)
    out = ROOT / "paper" / "figures" / "candidates.pdf"
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    return out


# ----------------------------------------------------------------------------- parameters (replaces Table tab:params)

def _acc_root() -> Path:
    """The results directory of the accuracy runs (PQDE_ACC_RESULTS, default results)."""
    return ROOT / os.environ.get("PQDE_ACC_RESULTS", "results")


def _acc_pairs() -> list[str]:
    """The pairs of the accuracy figures: those of configs/experiments.yaml for results/, every pair of the
    directory otherwise (results_all: the 36 refinements and the 34 contrasts; user, 2026-11-30)."""
    import yaml
    if os.environ.get("PQDE_ACC_RESULTS", "results") == "results":
        return list(yaml.safe_load((ROOT / "configs" / "experiments.yaml").read_text())["pairs"])
    return [p for p in pd.read_csv(_acc_root() / "rescored" / "bf.csv").pair if p not in EXCLUDE]


def _pair_means(df: pd.DataFrame, key: str, col: str, pairs: list[str]) -> pd.Series:
    """Mean over the pairs of the per-pair mean of ``col`` at each value of ``key``."""
    d = df[df.pair.isin(pairs)]
    return d.groupby([key, "pair"])[col].mean().groupby(level=0).mean()


def fig_params() -> list[Path]:
    """The two parameters that Figure 5 does not cover (user, 2026-11-29: instead of the parameter table), mean over
    the pairs of _acc_pairs() (the 36 refinements, or all 70 pairs with PQDE_ACC_RESULTS=results_all): (a) tau, ApproxRatio (left axis) and coverage (right axis), with tau = all at the right end;
    (b) lambda, the number of distinct explanation attributes per release (at most k = 5)."""
    pairs = _acc_pairs()
    R = _acc_root() / "rescored"
    cols = [5, 10, 15, 30, 60, 120, 250, 500, 1000]
    x_all = 2000  # where tau = all is drawn

    def by_tau(df, col):
        d = df[df.pair.isin(pairs)].copy()
        d["t"] = np.where(d.tau_is_all.astype(str) == "True", "all", d.tau.astype(int).astype(str))
        per = d.groupby(["pair", "t"])[col].mean().unstack()
        for c in map(str, cols):  # a tau larger than |P| retains every view
            per[c] = per[c].fillna(per["all"]) if c in per else per["all"]
        return [per[str(c)].mean() for c in cols] + [per["all"].mean()]

    ar = by_tau(pd.read_csv(R / "e8_tau.csv"), "ratio_BF")
    cov = by_tau(pd.read_csv(R / "coverage_tau.csv"), "coverage")
    xs = cols + [x_all]
    out = []
    # (a) tau: two y axes
    fig, ax = plt.subplots(figsize=(1.68, 1.32))
    ax2 = ax.twinx()
    ax.plot(xs, ar, color=P.BLUE, marker="o", label="ApproxRatio")
    ax2.plot(xs, cov, color=P.ORANGE, marker="s", linestyle="--", label="coverage")
    ax.set_xscale("log")
    ax.set_xticks([5, 15, 50, 500, x_all])
    ax.set_xticklabels(["5", "15", "50", "500", "all"])
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.axvspan(15 / 1.18, 15 * 1.18, color=P.MUTED, alpha=0.18, linewidth=0, zorder=0)
    ax.set_xlabel(r"views retained $\tau$", labelpad=1)
    ax.set_ylabel("ApproxRatio", color=P.BLUE, labelpad=1)
    ax2.set_ylabel("coverage", color=P.ORANGE, labelpad=2)
    ax.set_ylim(0.4, 0.95)
    ax2.set_ylim(0.08, max(0.26, round(max(cov) + 0.025, 2)))  # 0.35 on all 70 pairs (coverage 0.33 at tau = 5)
    ax.tick_params(axis="y", colors=P.BLUE, pad=1)
    ax2.tick_params(axis="y", colors=P.ORANGE, pad=1)
    ax.tick_params(axis="x", pad=1.5)
    ax2.grid(False)
    for a in (ax, ax2):
        a.spines["right"].set_visible(True)
    # no legend: the colour of each y axis names its curve
    fig.tight_layout(pad=0.2)
    out.append(_save(fig, "params_tau"))
    # (b) lambda: ApproxRatio (left, as in (a)) and distinct attributes (right); same left scale as (a)
    raw = pd.read_csv(_acc_root() / "e8" / "raw" / "lambda.csv")
    da = _pair_means(raw, "lam", "distinct_attrs", pairs)
    lam = pd.read_csv(R / "e8_lambda.csv")
    arl = _pair_means(lam, "lam", "ratio_BF", pairs)
    fig, ax = plt.subplots(figsize=(1.62, 1.32))
    ax2 = ax.twinx()
    ax.plot(arl.index, arl.values, color=P.BLUE, marker="o")
    ax2.plot(da.index, da.values, color=P.ORANGE, marker="s", linestyle="--")
    ax2.axhline(5, color=P.MUTED, linewidth=0.6, linestyle=":", zorder=0)
    ax2.text(0.97, 5 - 0.1, "$k=5$", ha="right", va="top", fontsize=5.6, color=P.MUTED,
             transform=ax2.get_yaxis_transform())
    ax.axvspan(0.5 - 0.04, 0.5 + 0.04, color=P.MUTED, alpha=0.18, linewidth=0, zorder=0)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
    ax.set_xticklabels(["0", ".25", ".5", ".75", "1"])
    ax.set_ylim(0.4, 0.95)
    ax2.set_ylim(0, 5.3)
    ax.set_xlabel(r"diversity weight $\lambda$", labelpad=1)
    ax.set_ylabel("ApproxRatio", color=P.BLUE, labelpad=1)
    ax2.set_ylabel("distinct attributes", color=P.ORANGE, labelpad=2)
    ax.tick_params(axis="y", colors=P.BLUE, pad=1)
    ax2.tick_params(axis="y", colors=P.ORANGE, pad=1)
    ax.tick_params(axis="x", pad=1.5)
    ax2.grid(False)
    for a_ in (ax, ax2):
        a_.spines["right"].set_visible(True)
    fig.tight_layout(pad=0.2)
    out.append(_save(fig, "params_lambda"))
    return out


def fig_split() -> Path:
    """Appendix: ApproxRatio against the share of the budget that goes to the view stage (eps_P / eps, the splits
    of Experiment E3), mean over the pairs of _acc_pairs(); the default (1/3) shaded (user, 2026-11-29: the split in the appendix)."""
    pairs = _acc_pairs()
    e3 = pd.read_csv(_acc_root() / "rescored" / "e3.csv")
    m = _pair_means(e3, "split", "ratio_BF", pairs)
    xs = [float(k.split("/")[0]) for k in m.index]
    order = np.argsort(xs)
    xs, ys = np.asarray(xs)[order], m.values[order]
    fig, ax = plt.subplots(figsize=(2.3, 1.25))
    ax.plot(xs, ys, color=P.BLUE, marker="o")
    ax.set_xscale("log")
    ax.set_xticks([0.05, 0.1, 0.2, 1 / 3, 0.5])
    ax.set_xticklabels(["0.05", "0.1", "0.2", "1/3", "0.5"])
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.axvspan(1 / 3 / 1.08, 1 / 3 * 1.08, color=P.MUTED, alpha=0.18, linewidth=0, zorder=0)
    ax.set_ylim(0.4, 0.7)
    ax.set_xlabel(r"view-stage share of the budget $\epsilon_P/\epsilon$", labelpad=1)
    ax.set_ylabel("ApproxRatio", labelpad=1)
    ax.tick_params(axis="both", pad=1.5)
    fig.tight_layout(pad=0.2)
    return _save(fig, "split")


# ----------------------------------------------------------------------------- appendix: the alpha sweep

DS_COLORS = {"adult": P.BLUE, "acsincome": P.ORANGE, "tax": P.AQUA, "compas": "#eda100", "law": "#e87ba4",
             "meps": "#008300"}
DS_MARKERS = {"adult": "o", "acsincome": "s", "tax": "^", "compas": "D", "law": "v", "meps": "P"}


def fig_alpha() -> list[Path]:
    """Appendix: the smoothing of representativeness, gamma_R = alpha * N, for alpha in {0.001, ..., 1} (user,
    2026-11-30), PEEQ at the defaults, 40 runs per pair and alpha, refinements and contrasts together; means over the
    runs of a pair, then over the pairs of a dataset.  Three subfigures: (a) ApproxRatio against NonPrivOpt by
    dataset, (b) the coverage of the explained views by dataset, (c) their Rep with the run's gamma_R = alpha N and
    with the default gamma_R = N/100.  From results_alpha/rescored/e8_alpha.csv (scripts/rescore_bruteforce.py)."""
    a = pd.read_csv(ROOT / "results_alpha" / "rescored" / "e8_alpha.csv")
    per = a.groupby(["dataset", "pair", "alpha"])[["ratio_BF", "rep_alpha", "rep_default", "cov"]].mean().reset_index()
    xs = [0.001, 0.003, 0.01, 0.03, 0.1, 1]

    def frame(ax, ylabel, ylim):
        ax.set_xscale("log")
        ax.set_xticks(xs)
        ax.set_xticklabels(["0.001", "0.003", "0.01", "0.03", "0.1", "1"], rotation=30, ha="right",
                           rotation_mode="anchor")
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
        ax.axvspan(0.01 / 1.25, 0.01 * 1.25, color=P.MUTED, alpha=0.18, linewidth=0, zorder=0)
        ax.set_ylim(*ylim)
        ax.set_xlabel(r"$\alpha$ ($\gamma_R=\alpha N$)", labelpad=1)
        ax.set_ylabel(ylabel, labelpad=1)
        ax.tick_params(axis="both", pad=1.5)

    def by_dataset(ax, col):
        for ds in DS_ORDER:
            s = per[per.dataset == ds].groupby("alpha")[col].mean()
            ax.plot(s.index, s.values, color=DS_COLORS[ds], marker=DS_MARKERS[ds], markersize=3.2, linewidth=1.1,
                    label=DS_TITLE[ds])

    out = []
    fig, ax = plt.subplots(figsize=(2.25, 1.6))
    frame(ax, "ApproxRatio", (0, 1))
    by_dataset(ax, "ratio_BF")
    ax.legend(loc="lower center", ncol=2, fontsize=5.4, handlelength=1.6, columnspacing=0.8, borderaxespad=0.2)
    fig.tight_layout(pad=0.2)
    out.append(_save(fig, "alpha_ratio"))

    fig, ax = plt.subplots(figsize=(2.25, 1.6))
    frame(ax, "representativeness", (0, 1))
    for col, color, mk, lab in (("rep_default", P.AQUA, "o", r"$\mathit{Rep}_{\gamma_R}$ with $\gamma_R=N/100$ (default)"),
                                ("rep_alpha", P.BLUE, "D", r"$\mathit{Rep}_{\gamma_R}$ with $\gamma_R=\alpha N$")):
        s = per.groupby("alpha")[col].mean()
        ax.plot(s.index, s.values, color=color, marker=mk, markersize=3.2, linewidth=1.1, label=lab)
    ax.legend(loc="lower left", fontsize=5.6, handlelength=1.6, borderaxespad=0.2)
    fig.tight_layout(pad=0.2)
    out.append(_save(fig, "alpha_rep"))

    fig, ax = plt.subplots(figsize=(2.25, 1.6))
    frame(ax, "coverage", (0, 0.5))
    by_dataset(ax, "cov")
    fig.tight_layout(pad=0.2)
    out.append(_save(fig, "alpha_cov"))
    return out
