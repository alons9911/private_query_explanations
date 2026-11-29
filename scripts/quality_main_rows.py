"""Rows of the chapter's quality table (tab:quality), coloured relative to PEEQ like the appendix table
(src/pqde/table_colors.py): every cell by its ratio to PEEQ in the same row and metric, PEEQ in bold and grey.
Columns: NonPrivPEEQ, PEEQ, SingleStage, Random (ApproxRatio vs. NonPrivOpt) | PEEQ vs. NonPrivPEEQ | attribute@k
of PEEQ and Random (Random's is the chance level) | coverage of NonPrivPEEQ, PEEQ, SingleStage, NonPrivOpt. Prints the rows; from results/rescored/quality_all.csv.

Usage: python scripts/quality_main_rows.py
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pqde import table_colors as TC  # noqa: E402

ORDER = ["adult", "acsincome", "tax", "compas", "law", "meps"]
NAME = {"adult": "Adult     ", "acsincome": "ACSIncome ", "tax": "Tax       ", "compas": "COMPAS    ",
        "law": "Law Students", "meps": "MEPS      ", "all": "All $36$ pairs"}
q = pd.read_csv("results/rescored/quality_all.csv")
q["cost"] = q.ratio_PEEQ / q.ratio_NonPrivate
by = q.groupby("dataset").mean(numeric_only=True).reindex(ORDER)
by.loc["all"] = q.mean(numeric_only=True)
f2 = lambda x: f"{x:.2f}"
for ds in ORDER + ["all"]:
    r = by.loc[ds]
    rel = lambda x, ref: TC.cell(f2(x), TC.relative_pos(x, ref))
    peeq = lambda s: TC.cell(r"\textbf{" + s + "}", 0.5)
    cells = [rel(r.ratio_NonPrivate, r.ratio_PEEQ), peeq(f2(r.ratio_PEEQ)), rel(r.ratio_SingleStage, r.ratio_PEEQ),
             rel(r.ratio_Random, r.ratio_PEEQ), peeq(f2(r.cost)),
             peeq(f2(r.attr_PEEQ)), rel(r.attr_Random, r.attr_PEEQ),
             rel(r.cov_NonPrivate, r.cov_PEEQ), peeq(f2(r.cov_PEEQ)), rel(r.cov_SingleStage, r.cov_PEEQ),
             rel(r.cov_OPT, r.cov_PEEQ)]
    if ds == "all":
        print(r"\midrule")
    print(NAME[ds] + " & " + " & ".join(cells) + r" \\")
