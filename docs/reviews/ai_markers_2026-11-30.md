# AI-writing markers in the paper (2026-11-30)

Scan of every active line of the paper (body, appendix, captions, generated tables), then a manual read of the
prose sections. Nothing is changed until approved.

## What is already clean
- No em dashes (`---`), no typical AI vocabulary (delve, crucial, pivotal, moreover, robust, leverage, seamless,
  comprehensive, landscape, underscore, ...). The only hit is one "Indeed" in the appendix (item 10).
- "rather than" appears 12 times, each with a precise meaning (two stages rather than one, a constant rather than a
  function of the input). Kept.
- The absolute words are almost all mathematical and correct ("any two databases", "never empty", "loses
  nothing" for an exact search). One empirical "never" is wrong (item 5).
- Signposting is limited to standard academic openers ("In this paper, we study").

## Proposed changes

### 1. A tagline repeated three times: "privacy costs little once the views are fixed"
It appears in the summary of findings (experiments:11), as a paragraph title (experiments:321) and in the
contributions (introduction:191). Keep it once, in the summary.
- introduction:191, before: "... keeps $88\%$ of the utility of its noise-free counterpart, so privacy costs little once the views are fixed."
  after: "... keeps $88\%$ of the utility of its noise-free counterpart."
- experiments:321 (paragraph title), before: "Privacy costs little once the views are fixed."
  after: "The cost of privacy."

### 2. "trades X for Y", a phrase the skill already lists as coined
- experiments:327 (paragraph title), before: "The view stage trades difference score for coverage."
  after: "The effect of the view stage."
- solution:113, before: "...and Section~\ref{subsec:quality} reports how other values of $\tau$ trade the difference score of the explanations against the coverage of their views."
  after: "...and Section~\ref{subsec:quality} reports the difference score of the explanations and the coverage of their views at other values of $\tau$."

### 3. A catchy closing clause that repeats the sentence
- experiments:339, before: "... from $2.5$ to $4.9$ at no cost in ApproxRatio (Figure~\ref{fig:params-lambda}), so $\lambda$ controls diversity almost for free."
  after: "... from $2.5$ to $4.9$ at no cost in ApproxRatio (Figure~\ref{fig:params-lambda})."

### 4. A paragraph title that claims instead of naming the topic
- experiments:336, before: "The remaining parameters behave as designed."
  after: "The parameters $\tau$ and $\lambda$ and the budget split."

### 5. An empirical "never" that the data do not support
The mean ApproxRatio per dataset is higher with all attributes than with two on all six datasets, but single steps
lower it (COMPAS 0.62 -> 0.56 from 11 to 12 attributes, Law 0.78 -> 0.76, MEPS 0.72 -> 0.70).
- experiments:348 (paragraph title), before: "More explanation attributes do not lower the quality, but wide attributes attract the explanations."
  after: "More explanation attributes raise the quality, but wide attributes take most of the explanations."
- experiments:349, before: "Adding explanation attributes never lowers the ApproxRatio and raises it most on ACSIncome and Tax (Figure~\ref{fig:attrs-quality})."
  after: "With all explanation attributes, the ApproxRatio is higher than with two on every dataset, most on ACSIncome and Tax, although adding a single attribute can lower it by up to $0.06$ (Figure~\ref{fig:attrs-quality})."

### 6. The same "X, not Y" sentence twice
- introduction:80, before: "...so the rate of high earners falls from $1$ to $\frac{1}{3}$ because of who is counted, not because anyone's income changed."
  after: "...so the rate of high earners falls from $1$ to $\frac{1}{3}$ although no one's income changed."
- experiments:168, before: "...therefore falls from $6.89$ to $5.49$ because of who is counted, not because any defendant's risk changed."
  after: "...therefore falls from $6.89$ to $5.49$ although no defendant's risk score changed."
("because of who is counted" stays once, in the preliminaries.)

### 7. "not only"
- introduction:111, before: "...depends on the values of its factors and not only on how much each can change."
  after: "...depends on the values of its factors as well as on how much each can change."
- extension:22, before: "...so a contrast is explained by where in the data the two groups differ and not only by which attribute separates them."
  after: "...so a contrast is explained both by where in the data the two groups differ and by which attribute separates them."

### 8. (optional) A motif repeated three times: "which neither ... reveals"
introduction:85 "two differences that neither the queries nor their aggregate values reveal", experiments:10 "which
neither query states", experiments:162 (end of S1) "The analyst thus learns who was added, which the change of a
single predicate does not reveal." Proposal: delete the S1 closing sentence; the paragraph already shows who was added.

### 9. (optional) An idiom
- introduction:6, before: "The guarantee comes at a price for the analyst, who receives noisy aggregates and can no longer inspect the data to understand an answer, which has motivated..."
  after: "In return, the analyst receives noisy aggregates and can no longer inspect the data to understand an answer, which has motivated..."

### 10. "Indeed"
- appendix:604, before: "Indeed, in the notation of the proof of Lemma~\ref{lem:hd-sensitivity}, the numerators are now..."
  after: "In the notation of the proof of Lemma~\ref{lem:hd-sensitivity}, the numerators are now..."

### 11. A colon in a caption (attributes table, generated)
- before: "In italics: the attributes added only in the experiment on $|\Attrs|$ (Section~\ref{subsec:attrs})."
  after: "Attributes in italics are added only in the experiment on $|\Attrs|$ (Section~\ref{subsec:attrs})."
