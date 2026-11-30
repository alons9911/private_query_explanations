# Writing style

These rules come from the student's corrections and the advisors' comments on one paper. Every
"Before" below is a sentence that was actually in the paper. Every "After" is what replaced it,
or a principle stated by the user or an advisor.

## Contents
1. Voice: human, concise, no overstatement
2. Numbers in context
3. Claims and evidence
4. Words and terms
5. Sentence shape
6. Things that don't belong in a paper
7. Shortening without damage

---

## 1. Voice: human, concise, no overstatement

The user asked for this more than anything else: "Write it like a human, not a machine.
Concise and to the point. No overstatements." Prose that sounds machine-written tends to have
these features. Remove them:

- **"X, not Y" constructions.** They appeared about ten times in one chapter, in titles and in
  the body. State what is true and drop the foil.
- **Coined phrases that are never defined**: "moves the target", "trades score for coverage",
  "guard", "found reliably". Replace each with a plain description of what happens.
- **Dramatic quantities where a judgement is enough.** Before: running times extrapolated to
  "5,000 years" or "10^4 hours". After: "not feasible". The user called that "more dignified and
  academic", and it removes numbers nobody can check.
- **Absolute words**: always, never, indispensable, nothing, entirely, dramatically,
  significantly (unless a statistical test backs it). Before: "Smoothing is indispensable".
  After: the numbers, "0.85 with smoothing against 0.39 without". Before: "Privacy costs
  nothing". After: "adds no measurable running time".
- **Trivial findings explained at length.** If a reader would predict the result, state it in a
  clause or drop it. Spend the words on findings that raise a discussion.

Paragraphs end in a bottom line: one sentence that says what the reader should take away.

## 2. Numbers in context

Two advisor comments set the bar. One asked "Average of what? The same applies to 'reaches
0.55'… Name the measure once per paragraph, at least." The student asked to check for "numbers
that are written detached from context, where it is unclear where they come from".

For every number, the reader must be able to answer:
- **Which measure** (ApproxRatio against which reference, coverage, attribute@k)?
- **Which setting** (the defaults, or which parameter is varied)?
- **Which aggregation** (mean over the pairs of a dataset, over all pairs, median, the mean of
  per-pair ratios or the ratio of means)? These differ. An advisor caught a column computed as
  the ratio of two dataset means and asked for the mean of per-pair ratios. That changed 0.86 to
  0.88, and the paper had to say which one it reports.
- **Where to see it** (which table or figure)?

Also:
- Don't stack four or five numbers in parentheses in one sentence. Keep the one that carries the
  point and put the rest in a table.
- If two baselines are involved, say which one each percentage is relative to. Before: "costs
  30%… another 15%" mixed two denominators. After: "restricting the selection to the top-τ views
  costs 0.30 of the optimum's score, and the noise a further 0.10".
- Use the same value everywhere. If the same default point comes from separate runs and differs
  in the second decimal, say so in the caption ("each block comes from a separate run, so the
  defaults differ by up to 0.01"). Otherwise a reviewer sees two values for one point.
- Round consistently. Double rounding once turned 0.39 into 0.40.
- Use precise quantifiers. The data said views were "fewer" than another method's, not "few",
  and the text had to follow the data.

## 3. Claims and evidence

- **Match strength to evidence.** Before: "the repair, not the taxpayers, explains the change".
  After: "dropping them raises the average". A causal "because" was removed where the experiment
  didn't isolate the cause. Use "suggests" for an interpretation, and state measured facts
  plainly.
- **Don't imply a ground truth that doesn't exist.** Advisor: "'Right' implies a ground truth.
  Here it means agreement with the filtered optimum. Say so directly: 'The explained attributes
  mostly agree with the filtered optimum.'"
- **Don't give words a connotation you don't mean.** Advisor: "'Hide' sounds negative, as if the
  scores were misleading. Suggest: 'A high score ratio does not mean the same explanations'."
- **Say exactly what a section or theorem does.** Advisor: "Slightly overstated. Section 4.1
  bounds the smoothed Histogram Distance… but it gives no bound for Rep or Cov on its own.
  Suggest rephrasing to what it actually does." A sentence summarising a later section should
  pass the same test.
- **State a claim at the parameter values you checked.** If a bound was verified numerically at
  α ∈ {1/100, 1/20}, don't claim it for every α ∈ [0,1]. Either restrict the claim or prove the
  general case.
- **Report results that go against your design, and frame them honestly.** A single-stage
  competitor beat the paper's method on score in every pair. The paper reported it, explained
  the trade-off (lower coverage), and gave a measure that doesn't depend on the method's own
  objective (output tuples per explanation). Defending a design only with the quantity it
  optimises is circular, and a reviewer will see it.
- **Don't let an extrapolation pass as a measurement.** Say "estimated" or "not feasible".

## 4. Words and terms

- **One term per concept, throughout.** "random orders" in the text and "random attribute sets"
  in the caption had to be unified.
- **Don't overload the paper's key terms.** In a query-refinement paper, "a view and its
  refinement by one more condition" collides with "refinement". Use "specialization" or
  "sub-view".
- **Use meaningful names, even if the code uses other names.** Advisor: "Use meaningful value
  names, even if they are different in the code." Method names should say what the method is:
  NonPrivPEEQ (PEEQ without noise), BatchPEEQ (same release, batched statistics), ExhPEEQ,
  NonPrivOpt. Codes like B1/B2/OPT_PRIV_EXPL don't belong in the paper. Keep names in macros so a
  rename is one edit, and rename figure legends too ("the legends don't have the new names").
- **Explain each abbreviation or don't use it** (advisor).
- **Use technical words correctly.** Advisor: "Is 'tractable' a correct term here? I believe the
  problems are still hard but can be solved efficiently in practice."
- **Write legends and labels for the reader.** "q1 (released)" became "Noisy Q1", and "exact"
  became "real values".
- **Don't tag datasets "(real)" or "(synthetic)" in parentheses.** The user removed it. Put what
  the reader needs (domain, size, source) in the dataset description.

## 5. Sentence shape

- Split sentences that chain colons and semicolons. One sentence in the paper had 62 words.
- Avoid nested parentheticals and parentheses inside parentheses.
- Cite the figure or table up front ("The results are shown in Figure 5.") rather than at the
  end of a list of numbers (advisor).
- Use paragraph titles that name the experiment or topic ("Comparison with the optimum and the
  variants."), not a long result claim the reader can't interpret yet (advisor).
- Keep the original order and wording of a sentence the user or a co-author wrote, unless asked
  to change it.

## 6. Things that don't belong in a paper

- **Change-log language.** Advisor: "Reads as a change log ('it scored', 'now'); a reader never
  saw γ_R = N. Rephrase as a counterfactual: 'Had we set γ_R = N, every view of this size would
  score 0.53…'"
- **Internal history**: "earlier drafts", "in an earlier version we bucketed by quantiles", which
  machine ran what. The user: "no need to go into 'earlier drafts' etc. Just where each query
  set comes from." A paragraph about shared cloud machines and an earlier bucketing was deleted
  whole.
- **Notes to co-authors** left uncommented in the body.
- **Sentences that only repeat a caption** or the previous sentence.

## 7. Shortening without damage

The user asked to shorten often ("where can text be reduced and merged?"). Ways that worked:
- Merge paragraphs that make the same point about different datasets: one paragraph, with the
  reason.
- Turn setup prose into bullet lists (datasets, query sources, methods, metrics).
- Move full tables (all query pairs, all methods, per-dataset grids) to the appendix. Keep a
  representative subset in the body and say that the trends are the same.
- Replace a crowded parameter table with one or two focused figures.
- Fold a separate "Summary" subsection into a few sentences at the end of the section's opening
  paragraph.

After shortening, re-read for claims that got stronger. In one pass, three had to be restored:
"at least" came back, a causal "because" went out, and an "X, not Y" came out.
