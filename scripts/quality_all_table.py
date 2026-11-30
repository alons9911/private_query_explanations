"""Appendix table of quality at the defaults with every method and every metric of the chapter's quality table:
ApproxRatio against NonPrivOpt, the ratio to NonPrivPEEQ (per pair, as in the chapter), attribute@k (Random's is the chance level)
and coverage. Reads results/rescored/quality_all.csv (scripts/quality_all_methods.py); no new runs.

Usage: python scripts/quality_all_table.py [plain|value|relative] [OUT.tex]
       (default: plain, paper/sections/quality_all_table.tex)
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pqde import table_colors as TC  # noqa: E402

mode = sys.argv[1] if len(sys.argv) > 1 else "plain"
out = Path(sys.argv[2] if len(sys.argv) > 2 else "paper/sections/quality_all_table.tex")
FLAGS = set(sys.argv[3:])  # "group": private methods first, under a header; "private": colour only the private methods
ORDER = ["adult", "acsincome", "tax", "compas", "law", "meps"]
TITLE = {"adult": "Adult", "acsincome": "ACSIncome", "tax": "Tax", "compas": "COMPAS", "law": "Law Students", "meps": "MEPS"}
M = ["PEEQ", "OptPEEQ", "NonPrivate", "TopTauExhaustive", "SingleStage", "Random", "OPT", "TopKExhaustive", "FullExhaustive"]
PRIVATE = ["PEEQ", "OptPEEQ", "SingleStage", "Random"]
if "group" in FLAGS:  # the private methods (the competitors of PEEQ) first, then the noise-free methods
    M = PRIVATE + [m for m in M if m not in PRIVATE]
SRC = {"OptPEEQ": "PEEQ", "TopKExhaustive": "ExhaustiveAll", "FullExhaustive": "ExhaustiveAll"}
MACRO = {"PEEQ": r"\sys{}", "OptPEEQ": r"\BatchPEEQ{}", "NonPrivate": r"\NonPrivPEEQ{}", "TopTauExhaustive": r"\ExhPEEQ{}",
         "SingleStage": r"\SingleStage{}", "Random": r"\RandomExpl{}", "OPT": r"\NonPrivOpt{}", "TopKExhaustive": r"\ExhTopK{}",
         "FullExhaustive": r"\ExhAll{}"}
q = pd.read_csv(__import__("os").environ.get("QA_CSV", "results/rescored/quality_all.csv"))
for m in M:
    s = SRC.get(m, m)
    q[f"vsnpp_{m}"] = q[f"ratio_{s}"] / q.ratio_NonPrivate  # per pair, as the chapter's column
by = q.groupby("dataset").mean(numeric_only=True).reindex(ORDER)
SUMMARY = ["all"]
if "kind" in q and q.kind.nunique() > 1:  # all pairs (user, 2026-11-30): a summary row per kind, as in Table 3
    for kind, label in (("refinement", "refinements"), ("contrast", "contrasts")):
        sub = q[q.kind == kind]
        by.loc[kind] = sub.mean(numeric_only=True)
        TITLE[kind] = f"All ${len(sub)}$ {label}"
    SUMMARY = ["refinement", "contrast", "all"]
by.loc["all"] = q.mean(numeric_only=True)
METRICS = [("ratio", r"ApproxRatio vs.\ \NonPrivOpt{}"), ("vsnpp", r"ApproxRatio vs.\ \NonPrivPEEQ{}"),
           ("attr", "Attribute@k"), ("cov", "Coverage")]


def val(metric, m, ds):
    col = {"vsnpp": f"vsnpp_{m}"}.get(metric, f"{metric}_{SRC.get(m, m)}")
    return float(by.loc[ds, col])


SAME_VIEWS = {"PEEQ", "OptPEEQ", "NonPrivate", "TopTauExhaustive"}  # select from the views the view stage retains


def fmt(metric, m, ds):
    if metric == "vsnpp" and m not in SAME_VIEWS:  # the cost of privacy only for the methods on the same views
        return "--"
    v = val(metric, m, ds)
    s = f"{v:.2f}"
    if mode in ("relative", "value") and m == "PEEQ":  # PEEQ in bold, as in the chapter's table
        s = r"\textbf{" + s + "}"
    if "private" in FLAGS and m not in PRIVATE:  # noise-free methods: not coloured, in grey
        return r"\textcolor{black!55}{" + s + "}"
    if mode == "value":
        return TC.cell(s, TC.value_pos(v))
    if mode == "relative":
        return TC.cell(s, TC.relative_pos(v, val(metric, "PEEQ", ds)))
    return s


def part(metrics, top: bool) -> list[str]:
    """Header and rows of one part; both parts share one tabular, so they have one scale and one set of columns."""
    L = [r"\toprule" if top else r"\addlinespace[8pt]\toprule",
         " & " + " & ".join(r"\multicolumn{9}{c}{" + h + "}" for _, h in metrics) + r" \\",
         "".join(r"\cmidrule(%s){%d-%d}" % ("lr" if i < len(metrics) - 1 else "l", 2 + 9 * i, 10 + 9 * i)
                 for i in range(len(metrics))),
         *([" & " + " & ".join(r"\multicolumn{4}{c}{private} & \multicolumn{5}{c}{non-private}"
                               for _ in metrics) + r" \\",
            "".join(r"\cmidrule(lr){%d-%d}\cmidrule(lr){%d-%d}" % (2 + 9 * i, 5 + 9 * i, 6 + 9 * i, 10 + 9 * i)
                    for i in range(len(metrics)))] if "group" in FLAGS else []),
         "Dataset & " + " & ".join(r"\rotatebox{90}{" + MACRO[m] + "}" for _ in metrics for m in M) + r" \\", r"\midrule"]
    for ds in ORDER + SUMMARY:
        if ds == SUMMARY[0]:
            L.append(r"\midrule")
        L.append(TITLE.get(ds, f"All ${len(q)}$ pairs") + " & " + " & ".join(fmt(met, m, ds) for met, _ in metrics for m in M) + r" \\")
    L += [r"\bottomrule"]
    return L


cap = (r"Quality at the defaults with every method, as the mean over the pairs of each dataset, refinements and contrasts together, and the last three rows weight the pairs of each kind and all pairs equally. "
       r"\BatchPEEQ{} releases what \sys{} releases and \ExhPEEQ{} what \NonPrivPEEQ{} releases, and \ExhTopK{} and "
       r"\ExhAll{} reach the objective of \NonPrivOpt{}. The ApproxRatio against \NonPrivPEEQ{} is computed per pair and "
       r"only for the methods that select from the views that the view stage retains, for which it is the cost of privacy; "
       r"the other methods select from all views, so they have a dash. The attribute@k of \RandomExpl{} is its "
       r"chance level.")
if mode == "value":
    cap += r" Every cell is coloured by its value, from $0$ (red) through $0.5$ (grey) to $1$ (green)."
elif mode == "relative":
    cap += (r" Every cell%s is coloured by its ratio to \sys{} (bold) in the same row and metric: grey where equal, green "
            r"where higher and red where lower, darkest at four times higher or lower." % (
                r" of a private method" if "private" in FLAGS else ""))
if "private" in FLAGS:
    cap += r" The noise-free methods are not coloured."
L = [r"% generated by `python scripts/quality_all_table.py " + mode + "` from results/rescored/quality_all.csv -- do not edit",
     r"\begin{table*}[t]", r"\centering", r"\scriptsize", r"\caption{" + cap + "}", r"\label{tab:quality-all}",
     r"\setlength{\tabcolsep}{1.6pt}"]
L += [r"\resizebox{\textwidth}{!}{\begin{tabular}{@{}l" + "c" * 18 + "@{}}"] + part(METRICS[:2], True) \
    + part(METRICS[2:], False) + [r"\end{tabular}}"]
if mode in ("value", "relative"):
    L += [r"\par\smallskip", TC.colour_bar(mode)]
L += [r"\end{table*}"]
out.write_text("\n".join(L) + "\n")
print("written", out)
