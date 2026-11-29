"""The paste edits for the case-study figure (AG comment), applied to a copy of the paper to check them.

Every new piece of text is wrapped in \\added{...} (macros.tex: blue), including the captions; the figure
environments themselves are not wrapped, since the colour does not reach the float.

Usage: python scripts/paste_edits_cases.py PAPER_COPY_DIR
"""
import sys

root = sys.argv[1]


def edit(path, pairs):
    s = open(path).read()
    for o, n in pairs:
        assert s.count(o) == 1, (path, o[:60])
        s = s.replace(o, n)
    open(path, "w").write(s)


FULL_CAPTION = (r"The five explanations of the first of ten releases of A2 (Adult, the running example, top row), "
                r"S1 (ACSIncome, from Erica, middle row) and C1 (COMPAS, bottom row). Bars show the released histograms "
                r"of $Q_1$ and $Q_2$ and ticks the exact counts, which are not released, for at most the six bins with "
                r"the largest exact difference. The number at the top right of each panel counts the releases that "
                r"contain the same explanation. The occupation groups of S1 are office and administrative support "
                r"(OASO), management (MBSA), sales (SRO), healthcare practitioners (HPTO), business operations (BOS), "
                r"and computer and mathematical occupations (CMO).")

OLD_FIG = (r"""\begin{figure*}[t]
\centering
\includegraphics[width=\linewidth]{figures/exp/cases.pdf}
\caption{""" + FULL_CAPTION + r"""}
\label{fig:cases}\label{fig:case-a2}\label{fig:case-acs}\label{fig:case-co1}
\end{figure*}
\ag{Alon: please regenerate Figure~\ref{fig:cases} to show only the top-2 explanations of each of the two strongest use cases (we suggest A2 and C1), as a compact figure.}
""")

NEW_FIG = r"""\begin{figure}[t]
\centering
\includegraphics[width=\linewidth]{figures/exp/cases_top2.pdf}
\caption{\added{Two explanations of the first of ten releases of A2 (Adult, the running example, top row) and C1 (COMPAS, bottom row), the two that recur in the most releases. Bars show the released histograms of $Q_1$ and $Q_2$ and ticks the exact counts, which are not released, for at most the six bins with the largest exact difference. The number at the top right of each panel counts the releases that contain the same explanation.\ifpaper\else{} Figure~\ref{fig:cases-all} in \Cref{app:exp-details} shows all five explanations of the three case studies.\fi}}
\label{fig:cases}\label{fig:case-a2}\label{fig:case-co1}
\end{figure}
"""

APP_ANCHOR = "\\label{fig:view-stage}\n\\end{figure}\n"
APP_NEW = APP_ANCHOR + r"""
\added{\paratitle{Case studies.}
Figure~\ref{fig:cases-all} shows all five explanations of the first release of each of the three case studies of Section~\ref{sec:usecase-results}.}

\begin{figure*}[t]
\centering
\includegraphics[width=\linewidth]{figures/exp/cases.pdf}
\caption{\added{""" + FULL_CAPTION + r"""}}
\label{fig:cases-all}\label{fig:case-acs}
\end{figure*}
"""

edit(f"{root}/sections/experiments.tex", [
    (r"Figure~\ref{fig:cases} shows the explanations of the first release of each.",
     r"\added{Figure~\ref{fig:cases} shows two explanations of the first release of A2 and of C1\ifpaper\else, and "
     r"Figure~\ref{fig:cases-all} in \Cref{app:exp-details} shows all five explanations of the three case studies\fi.}"),
    (OLD_FIG, NEW_FIG)])
edit(f"{root}/sections/appendix.tex", [(APP_ANCHOR, APP_NEW)])
edit(f"{root}/sections/introduction.tex", [
    (r"shows the five explanations of one release", r"shows \added{two} explanations of one release")])
print("edits ok")
