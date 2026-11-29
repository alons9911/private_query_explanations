import sys
root=sys.argv[1]
def edit(path, pairs):
    s=open(path).read()
    for o,n in pairs:
        assert s.count(o)==1, (path, o[:60])
        s=s.replace(o,n)
    open(path,"w").write(s)
OLD_FIG=r"""\begin{figure*}[t]
\centering
\includegraphics[width=\linewidth]{figures/exp/cases.pdf}
\caption{The five explanations of the first of ten releases of A2 (Adult, the running example, top row), S1 (ACSIncome, from Erica, middle row) and C1 (COMPAS, bottom row). Bars show the released histograms of $Q_1$ and $Q_2$ and ticks the exact counts, which are not released, for at most the six bins with the largest exact difference. The number at the top right of each panel counts the releases that contain the same explanation. The occupation groups of S1 are office and administrative support (OASO), management (MBSA), sales (SRO), healthcare practitioners (HPTO), business operations (BOS), and computer and mathematical occupations (CMO).}
\label{fig:cases}\label{fig:case-a2}\label{fig:case-acs}\label{fig:case-co1}
\end{figure*}
\ag{Alon: please regenerate Figure~\ref{fig:cases} to show only the top-2 explanations of each of the two strongest use cases (we suggest A2 and C1), as a compact figure.}
"""
NEW_FIG=r"""\begin{figure}[t]
\centering
\includegraphics[width=\linewidth]{figures/exp/cases_top2.pdf}
\caption{Two explanations of the first of ten releases of A2 (Adult, the running example, top row) and C1 (COMPAS, bottom row), the two that recur in the most releases. Bars show the released histograms of $Q_1$ and $Q_2$ and ticks the exact counts, which are not released, for at most the six bins with the largest exact difference. The number at the top right of each panel counts the releases that contain the same explanation.\ifpaper\else{} Figure~\ref{fig:cases-all} in \Cref{app:exp-details} shows all five explanations of the three case studies.\fi}
\label{fig:cases}\label{fig:case-a2}\label{fig:case-co1}
\end{figure}
"""
edit(f"{root}/sections/experiments.tex", [
 (r"Figure~\ref{fig:cases} shows the explanations of the first release of each.",
  r"Figure~\ref{fig:cases} shows two explanations of the first release of A2 and of C1\ifpaper\else, and Figure~\ref{fig:cases-all} in \Cref{app:exp-details} shows all five explanations of the three case studies\fi."),
 (OLD_FIG, NEW_FIG)])
APP_ANCHOR=r"""\label{fig:view-stage}
\end{figure}
"""
APP_NEW=APP_ANCHOR+r"""
\paratitle{Case studies.}
Figure~\ref{fig:cases-all} shows all five explanations of the first release of each of the three case studies of Section~\ref{sec:usecase-results}.

\begin{figure*}[t]
\centering
\includegraphics[width=\linewidth]{figures/exp/cases.pdf}
\caption{The five explanations of the first of ten releases of A2 (Adult, the running example, top row), S1 (ACSIncome, from Erica, middle row) and C1 (COMPAS, bottom row). Bars show the released histograms of $Q_1$ and $Q_2$ and ticks the exact counts, which are not released, for at most the six bins with the largest exact difference. The number at the top right of each panel counts the releases that contain the same explanation. The occupation groups of S1 are office and administrative support (OASO), management (MBSA), sales (SRO), healthcare practitioners (HPTO), business operations (BOS), and computer and mathematical occupations (CMO).}
\label{fig:cases-all}\label{fig:case-acs}
\end{figure*}
"""
edit(f"{root}/sections/appendix.tex", [(APP_ANCHOR, APP_NEW)])
edit(f"{root}/sections/introduction.tex", [
 (r"Figure~\ref{fig:case-a2} in Section~\ref{sec:usecase-results} shows the five explanations of one release at $\epsilon=1$",
  r"Figure~\ref{fig:case-a2} in Section~\ref{sec:usecase-results} shows two explanations of one release at $\epsilon=1$")])
print("edits ok")
