"""Paste edits: Healthcare out of the experiments (user, 2026-11-29), plus the case-study caption of change 6.
Applied to a copy of Overleaf v10 to check them. New text in \\added{...}; removed text is commented out.
pairs_table.tex and attributes_table.tex are replaced as whole files (generated, unchanged in Overleaf);
figures/exp/runtime_grid.pdf and figures/exp/cases_top2.pdf are uploaded.

Usage: python scripts/paste_edits_healthcare.py PAPER_COPY_DIR
"""
import sys

root = sys.argv[1]


def edit(path, pairs):
    s = open(path).read()
    for o, n in pairs:
        assert s.count(o) == 1, (path, o[:70], s.count(o))
        s = s.replace(o, n)
    open(path, "w").write(s)


HC_ROW = r"Healthcare~\cite{ERICA}          & patients        & 887         & 8  & 439     & 4  & Erica~\cite{ERICA} \\"
Q_SENT = (r"We measure quality on the $36$ pairs whose two outputs hold more than $1{,}000$ tuples each, and we use the "
          r"four Healthcare pairs, whose outputs are too small for either stage, for running time only.")
edit(f"{root}/sections/experiments.tex", [
    (r"We evaluate \sys{} on seven datasets and $40$ query refinements, $14$ of them from earlier work,",
     r"We evaluate \sys{} on \added{six} datasets and \added{$36$} query refinements, \added{$10$} of them from earlier work,"),
    (HC_ROW, "% Healthcare, out of the experiments (2026-11-29):\n% " + HC_ROW),
    (r"summarizes the seven datasets, which come from five domains and range from $887$ to $1.7$ million tuples",
     r"summarizes the \added{six} datasets, which come from five domains and range from \added{$11{,}757$} to $1.7$ million tuples"),
    (r"Fourteen pairs come from the experiments of Erica~\cite{LMSJ23,ERICA}",
     r"\added{Ten} pairs come from the experiments of Erica~\cite{LMSJ23}"),
    (Q_SENT, "% Healthcare, out of the experiments (2026-11-29):\n% " + Q_SENT),
    (r"at most $0.6$\,s on five of the seven datasets", r"at most $0.6$\,s on \added{four of the six} datasets"),
    (r"the two that recur in the most releases.", r"the two with the largest $\HD_\gamma$."),
])
edit(f"{root}/sections/introduction.tex", [
    (r"We evaluate \sys{} on seven datasets and $40$ query refinements (Section~\ref{sec:experiments}). At $\epsilon=1$, "
     r"averaged over the $36$ pairs on which we measure quality, \sys{} keeps",
     r"We evaluate \sys{} on six datasets and $36$ query refinements (Section~\ref{sec:experiments}). At $\epsilon=1$, \sys{} keeps"),
])
HC_DESC = r"Healthcare~\cite{ERICA} holds $887$ patients with their age group, race, county, income, number of children, smoking and complications."
Q1 = r"We measure quality only when both outputs hold more than $1{,}000$ tuples."
Q2 = (r"Below that size neither stage can work, since on Healthcare a refinement changes at most $26$ tuples, so every "
      r"candidate scores $\HD_\gamma\le26/\gamma\approx0.18$, far below the resolution of about one unit that the "
      r"selection achieves (Eq.~\eqref{eq:gamma-rule}).")
edit(f"{root}/sections/appendix.tex", [
    (HC_DESC, "% Healthcare, out of the experiments (2026-11-29):\n% " + HC_DESC),
    (r"The ten pairs on ACSIncome~\cite{LMSJ23} and the four on Healthcare~\cite{ERICA} use the queries",
     r"The ten pairs on ACSIncome~\cite{LMSJ23} use the queries"),
    (Q1 + "\n" + Q2, "% Healthcare, out of the experiments (2026-11-29):\n% " + Q1 + "\n% " + Q2),
])
print("edits ok")
