"""Paste edits: the cost of privacy as the mean of the per-pair ratios (AG), 0.86 -> 0.88 everywhere, the
contributions item and the results sentence of the abstract aligned with the reframed Section 6 (AG).
New text is wrapped in \\added{...}. Applied to a copy of the paper to check them.

Usage: python scripts/paste_edits_privacy.py PAPER_COPY_DIR
"""
import sys

root = sys.argv[1]


def edit(path, pairs):
    s = open(path).read()
    for o, n in pairs:
        assert s.count(o) == 1, (path, o[:70])
        s = s.replace(o, n)
    open(path, "w").write(s)


AG_TABLE = (r"\ag{Alon: the column \sys{} vs.\ \NonPrivPEEQ{} is now the ratio of the two dataset means, so please "
            r"replace it by the mean of the per-pair ratios.}")
edit(f"{root}/sections/experiments.tex", [
    # Summary of findings
    (r"At $\epsilon=1$, \sys{} keeps $86\%$ of the utility of its noise-free counterpart",
     r"At $\epsilon=1$, \sys{} keeps \added{$88\%$} of the utility of its noise-free counterpart"),
    # Table 2 caption
    (r"the fifth gives the ratio between the ApproxRatios of \sys{} and \NonPrivPEEQ{}, which is the cost of privacy",
     r"the fifth gives the ratio between the ApproxRatios of \sys{} and \NonPrivPEEQ{}, \added{computed per pair}, which is the cost of privacy"),
    # Table 2 rows whose value changes
    (r"ACSIncome  & 0.66 & 0.49 & 0.85 & 0.06 & 0.74 &", r"ACSIncome  & 0.66 & 0.49 & 0.85 & 0.06 & \added{0.78} &"),
    (r"Tax        & 0.58 & 0.56 & 0.99 & 0.02 & 0.97 &", r"Tax        & 0.58 & 0.56 & 0.99 & 0.02 & \added{0.96} &"),
    (r"MEPS       & 0.93 & 0.68 & 0.76 & 0.16 & 0.73 &", r"MEPS       & 0.93 & 0.68 & 0.76 & 0.16 & \added{0.74} &"),
    (r"All $36$ pairs & 0.72 & 0.62 & 0.92 & 0.08 & 0.86 &", r"All $36$ pairs & 0.72 & 0.62 & 0.92 & 0.08 & \added{0.88} &"),
    (AG_TABLE, "% (addressed) " + AG_TABLE),
    # Privacy costs little paragraph
    (r"At $\epsilon=1$, \sys{} keeps $0.86$ of the score of its noise-free counterpart",
     r"At $\epsilon=1$, \sys{} keeps \added{$0.88$} of the score of its noise-free counterpart"),
])

AG_INTRO = (r"\ag{Alon: align this item with the reframed Section~\ref{sec:experiments}, which reports $86\%$ of the "
            r"utility of \NonPrivPEEQ{} as the cost of privacy and $72\%$ of \NonPrivOpt{} with twice the coverage as the "
            r"cost of the view stage.}")
OLD_ITEM = (r"\item \textcolor{blue}{We evaluate \sys{} on seven datasets and $40$ query refinements "
            r"(Section~\ref{sec:experiments}). At $\epsilon=1$ a release keeps $62\%$ of the objective of the best "
            r"non-private selection on average and mostly explains the same attributes; restricting the selection to a "
            r"few views costs more of the objective than the noise does, in exchange for views that hold more of the "
            r"outputs.}" + "\n" + AG_INTRO)
NEW_ITEM = (r"\item \added{We evaluate \sys{} on seven datasets and $40$ query refinements (Section~\ref{sec:experiments}). "
            r"At $\epsilon=1$, averaged over the $36$ pairs on which we measure quality, \sys{} keeps $88\%$ of the utility "
            r"of its noise-free counterpart, so privacy costs little once the views are fixed. The larger loss comes from "
            r"the view stage, which keeps $72\%$ of the non-private optimum but explains views that hold twice as much of "
            r"the two outputs. Privacy adds no measurable running time.}" + "\n% (addressed) " + AG_INTRO)
edit(f"{root}/sections/introduction.tex", [(OLD_ITEM, NEW_ITEM)])

AG_ABS = (r"\ag{Alon: Section~\ref{sec:experiments} now starts with the cost of privacy ($86\%$ of the utility of "
          r"\NonPrivPEEQ{}) and the doubled coverage, so please update this sentence to match.}")
edit(f"{root}/sections/abstract.tex", [
    (r"On seven datasets and $40$ query refinements, a release at $\epsilon=1$ keeps $62\%$ of the objective of the best "
     r"non-private selection and mostly explains the same attributes." + "\n" + AG_ABS,
     r"\added{On seven datasets and $40$ query refinements, a release at $\epsilon=1$ keeps $88\%$ of its noise-free "
     r"utility, and the view stage doubles the coverage of the explanations.}" + "\n% (addressed) " + AG_ABS),
])
print("edits ok")
