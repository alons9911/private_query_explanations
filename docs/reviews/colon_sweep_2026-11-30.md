# Colon sweep (2026-11-30)

Rule (user): use a colon only where it is really needed.

Applied already (our own sentence, approved):
- experiments.tex:170 (SX1) "...married white workers (Figure~\ref{fig:case-sx1}). Among them, $19\%$ of the women work..."

## Kept (needed)
- Before a display, an equation or a list: introduction 61, 70; preliminaries 49; model 181, 191;
  experiments 68 (before the itemize); appendix 218, 226, 235, 340.
- Math notation: $f:\mathcal{D}\to\mathbb{R}^d$ (preliminaries 83, 95, 100), set-builder (model 57; solution 43, 45).
- Headings: extension 3 "Extension: Contrasts Between Groups"; appendix "Step 1: ..." to "Step 6: ..."
  (285, 293, 304, 331, 358, 391), 556 "Contrasts Between Groups: Details".
- Tied to the broken-references decision (CQA): introduction 185; appendix 620, 627, 638, 641, 642, 647, 650.

## Proposed rewrites

### Introduction
**intro:82**
- Before: ...that neither the queries nor their aggregate values reveal: among Master's degree holders, the occupational mix shifts...
- After: ...that neither the queries nor their aggregate values reveal. Among Master's degree holders, the occupational mix shifts...

**intro:92 (Figure 2 caption, no markup)**
- Before: How the outputs of $Q_1$ and $Q_2$ of Example~\ref{ex:intro} differ on the full Adult dataset, by \texttt{occupation}: (a)~among Master's degree holders, whom both queries select, and (b)~among Bachelor's degree holders, whom only $Q_1$ selects. Bars: the two histograms as \sys{} releases them at the default setting (Laplace noise of scale $30$ per bar); ticks: the real values, which are not released; in each panel, the six occupations with the largest exact difference.
- After: How the outputs of $Q_1$ and $Q_2$ of Example~\ref{ex:intro} differ by \texttt{occupation} on the full Adult dataset, among (a)~Master's degree holders, whom both queries select, and (b)~Bachelor's degree holders, whom only $Q_1$ selects. The bars are the two histograms as \sys{} releases them at the default setting (Laplace noise of scale $30$ per bar), and the ticks are the real values, which are not released. Each panel shows the six occupations with the largest exact difference.

### Preliminaries
**prelim:15**
- Before: The domains are declared by the schema and are therefore \emph{public}: they do not depend on the contents of $D$, whereas...
- After: The domains are declared by the schema and are therefore \emph{public}. They do not depend on the contents of $D$, whereas...

**prelim:33**
- Before: ...a Boolean combination of \emph{atomic conditions}: comparisons such as $A \leq c$ or $A \geq c$, equalities $A = v$, and set memberships $A \in S$.
- After: ...a Boolean combination of \emph{atomic conditions}, which are comparisons such as $A \leq c$ or $A \geq c$, equalities $A = v$, and set memberships $A \in S$.

**prelim:45**
- Before: It is also given two public sets of attributes, which may overlap: the \emph{explanation attributes}...
- After: It is also given two public sets of attributes, which may overlap. These are the \emph{explanation attributes}...

### Model
**model:145**
- Before: ...which has analogous defects: it is undefined for an empty view and unstable on a small one.
- After: ...which has analogous defects. It is undefined for an empty view and unstable on a small one.

### Solution
**solution:13**
- Before: The first is cost: the selection must build the histograms of...
- After: The first is cost, since the selection must build the histograms of...

### Experiments
**exp:75 (ours, in \added)**
- Before: ...what one would run without Proposition~\ref{prop:greedy-exact}: they reach the optima of \NonPrivPEEQ{} and \NonPrivOpt{}, and they show the time that greedy selection saves.
- After: ...what one would run without Proposition~\ref{prop:greedy-exact}. They reach the optima of \NonPrivPEEQ{} and \NonPrivOpt{} and show the time that greedy selection saves.

**exp:245 (Figure caption for tau and lambda, no markup)**
- Before: The effect of $\tau$ and $\lambda$ on \sys{}, as the mean over the $36$ pairs, with the defaults shaded: (a)~the ApproxRatio... and (b)~the ApproxRatio (left axis) and the number of distinct explanation attributes per release (right axis).
- After: The effect of $\tau$ and $\lambda$ on \sys{}, as the mean over the $36$ pairs, on (a)~the ApproxRatio... and (b)~the ApproxRatio (left axis) and the number of distinct explanation attributes per release (right axis). The defaults are shaded.

### Appendix
**app:46**
- Before: A view sitting on a single value attains it: let one value occur exactly $m$ times...
- After: A view sitting on a single value attains it. Let one value occur exactly $m$ times...

**app:55**
- Before: ...both ends are attained on all reference attributes at once: by a database in which every reference attribute takes a single value, and by a database in which...
- After: ...both ends are attained on all reference attributes at once, one by a database in which every reference attribute takes a single value, and the other by a database in which...

**app:58**
- Before: Proposition~\ref{prop:rep-range} shows what smoothing costs: the scores of all views...
- After: Proposition~\ref{prop:rep-range} shows what smoothing costs. The scores of all views...

**app:109**
- Before: Add one tuple of the view that only $Q_1$ selects and whose $A$-value is $v_2$: the first distribution becomes uniform on $\{v_1,v_2\}$ and the distance drops to $\tfrac12$.
- After: Adding one tuple of the view that only $Q_1$ selects, with $A$-value $v_2$, makes the first distribution uniform on $\{v_1,v_2\}$ and drops the distance to $\tfrac12$.

**app:156**
- Before: ...together with $7$, gives $18$: the second copy of an attribute is discounted, which is what makes the greedy order follow the discounted gains rather than the raw scores.
- After: ...together with $7$, gives only $18$, because the second copy of an attribute is discounted. This is what makes the greedy order follow the discounted gains rather than the raw scores.

**app:257**
- Before: ...whose term is $\frac{1}{1+\gamma}$: adding a tuple of the same bin...
- After: ...whose term is $\frac{1}{1+\gamma}$. Adding a tuple of the same bin...

**app:260**
- Before: Step $(\star)$ is an equality exactly when $n(n-1)=0$, that is for $n\in\{0,1\}$: a bin the new tuple populates from empty, or one already holding a single tuple of the view.
- After: Step $(\star)$ is an equality exactly when $n(n-1)=0$, that is, for a bin that the new tuple populates from empty ($n=0$) or one that already holds a single tuple of the view ($n=1$).

**app:300**
- Before: What matters is that $w^A$ stays whole: when the view mirrors the database the arrival of $t$...
- After: What matters is that $w^A$ stays whole. When the view mirrors the database, the arrival of $t$...

**app:361**
- Before: The range of $\delta$ is the number of the two queries that select $t$: an output is $\sigma_\varphi(D)$...
- After: The range of $\delta$ is the number of the two queries that select $t$. An output is $\sigma_\varphi(D)$...

**app:369**
- Before: First, $\Cov(1+\kappa\theta)/2\le\Cov/2+1/(1+\alpha)$: by $\Cov\le2m/N$, ...
- After: First, $\Cov(1+\kappa\theta)/2\le\Cov/2+1/(1+\alpha)$. By $\Cov\le2m/N$, ...

**app:396**
- Before: ...by $4/N$, now when $\alpha N\ge1$: the computation is unchanged, because...
- After: ...by $4/N$, now when $\alpha N\ge1$. The computation is unchanged, because...

**app:441**
- Before: ...rather than a function of the input: by Eq.~\eqref{eq:gamma-rule} it is determined by...
- After: ...rather than a function of the input. By Eq.~\eqref{eq:gamma-rule} it is determined by...

**app:443**
- Before: The conditioning covers the candidate set as well as the utility: $C_i$ is fixed by...
- After: The conditioning covers the candidate set as well as the utility, since $C_i$ is fixed by...

**app:445**
- Before: ...the bound $4/\bar N$ that the algorithm passes to the mechanism: on a neighbouring pair of sizes...
- After: ...the bound $4/\bar N$ that the algorithm passes to the mechanism. On a neighbouring pair of sizes...

**app:446**
- Before: ...it is used for the calibration rather than for the bound: Lemma~\ref{lem:usefulness} already covers...
- After: ...it is used for the calibration rather than for the bound. Lemma~\ref{lem:usefulness} already covers...

**app:582 (contrasts)**
- Before: The aggregated attribute, in contrast, is kept, bucketised if it is numerical: a view on a range of $A_{agg}$ in which one group outnumbers the other, as in Example~\ref{ex:contrast}, or a candidate with the attribute $A_{agg}$, relates the explanation directly to the two aggregate values.
- After: The aggregated attribute, in contrast, is kept, bucketised if it is numerical. A view on a range of $A_{agg}$ in which one group outnumbers the other, as in Example~\ref{ex:contrast}, or a candidate with the attribute $A_{agg}$ relates the explanation directly to the two aggregate values.

**app:592 (contrasts)**
- Before: ...by post-processing, at no privacy cost: the bars of a group in a view sum to...
- After: ...by post-processing, at no privacy cost. The bars of a group in a view sum to...

**app:597 (contrasts)**
- Before: ...the counts reflect the size as well: if $Q_1(D)$ is three times as large as $Q_2(D)$...
- After: ...the counts reflect the size as well. If $Q_1(D)$ is three times as large as $Q_2(D)$...
