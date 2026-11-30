"""Rows of the chapter's quality table (tab:quality), coloured like the appendix table (src/pqde/table_colors.py).
value mode (default; the advisor's choice, 2026-11-30): every cell by its value on the 0-1 scale;
relative mode: every cell by its ratio to PEEQ in the same row and metric. PEEQ is in bold in both.
Columns: PEEQ, NonPrivPEEQ, SingleStage, Random (ApproxRatio vs. NonPrivOpt) | PEEQ vs. NonPrivPEEQ | attribute@k
of PEEQ and Random (Random's is the chance level) | coverage of PEEQ, NonPrivPEEQ, SingleStage, NonPrivOpt. Prints the
rows and then the colour bar; from results/rescored/quality_all.csv.

Usage: python scripts/quality_main_rows.py [value|relative]
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pqde import table_colors as TC  # noqa: E402

ORDER = ["adult", "acsincome", "tax", "compas", "law", "meps"]
NAME = {"adult": "Adult     ", "acsincome": "ACSIncome ", "tax": "Tax       ", "compas": "COMPAS    ",
        "law": "Law Students", "meps": "MEPS      ", "all": "All $36$ pairs"}
q = pd.read_csv(__import__("os").environ.get("QA_CSV", "results/rescored/quality_all.csv"))
q["cost"] = q.ratio_PEEQ / q.ratio_NonPrivate
by = q.groupby("dataset").mean(numeric_only=True).reindex(ORDER)
SUMMARY = ["all"]
if "kind" in q and q.kind.nunique() > 1:  # all pairs (user, 2026-11-30): a summary row per kind, then all pairs
    import yaml  # noqa: E402
    for kind, label in (("refinement", "refinements"), ("contrast", "contrasts")):
        sub = q[q.kind == kind]
        by.loc[kind] = sub.mean(numeric_only=True)
        NAME[kind] = f"All ${len(sub)}$ {label}"
    SUMMARY = ["refinement", "contrast", "all"]
by.loc["all"] = q.mean(numeric_only=True)
NAME["all"] = f"All ${len(q)}$ pairs"
f2 = lambda x: f"{x:.2f}"
MODE = sys.argv[1] if len(sys.argv) > 1 else "value"
for ds in ORDER + SUMMARY:
    r = by.loc[ds]
    if MODE == "relative":
        rel = lambda x, ref: TC.cell(f2(x), TC.relative_pos(x, ref))
        peeq = lambda s: TC.cell(r"\textbf{" + s + "}", 0.5)
    else:  # value: the colour depends on the value alone
        rel = lambda x, ref: TC.cell(f2(x), TC.value_pos(x))
        peeq = lambda s: TC.cell(r"\textbf{" + s + "}", TC.value_pos(float(s)))
    # the same order of methods in every group, PEEQ first (user, 2026-11-30)
    cells = [peeq(f2(r.ratio_PEEQ)), rel(r.ratio_NonPrivate, r.ratio_PEEQ), rel(r.ratio_SingleStage, r.ratio_PEEQ),
             rel(r.ratio_Random, r.ratio_PEEQ), peeq(f2(r.cost)),
             peeq(f2(r.attr_PEEQ)), rel(r.attr_Random, r.attr_PEEQ),
             peeq(f2(r.cov_PEEQ)), rel(r.cov_NonPrivate, r.cov_PEEQ), rel(r.cov_SingleStage, r.cov_PEEQ),
             rel(r.cov_OPT, r.cov_PEEQ)]
    if ds == SUMMARY[0]:
        print(r"\midrule")
    print(NAME[ds] + " & " + " & ".join(cells) + r" \\")
print(r"\end{tabular}}")
print(r"\par\smallskip")
print(TC.colour_bar(MODE))
