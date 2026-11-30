# Review checklist

Use this list in review mode. The point is a list of verified, actionable findings ordered by
impact, not an exhaustive one. Earlier passes on this paper found the problems listed under
each heading, so look for those patterns first.

## Contents
1. How to run the review
2. Errors and inconsistencies (tier A)
3. Correct but misleading (tier B)
4. Substantive reviewer concerns (tier C)
5. Writing and presentation (tier D)
6. Venue compliance and build (tier E)
7. Open co-author comments (tier F)
8. Verification discipline

---

## 1. How to run the review
- Read the compiled PDF first, the way a reviewer will. Then read the sources for line numbers
  and for anything hidden in comments.
- Do **two independent passes**:
  1. A content and clarity pass: claims, definitions, flow, structure, figures against text.
     A reader without prior context finds what the author no longer sees. If a fresh subagent
     is available, give it the paper and this checklist, not your conclusions.
  2. A **number audit**: every number in the text against its table, figure or data file. This
     pass found ten wrong numbers in one chapter: a claim that no release explained hours (four
     of ten did), a per-pair value presented as a dataset range, a double-rounded chance level,
     and wrong counts of views.
- Run `scripts/paper_lint.py` for the mechanical checks.
- **Verify every finding before reporting it**, including the fresh reviewer's. Drop what
  doesn't hold.
- **Don't edit the paper.** Hand over the report and wait for decisions.

## 2. Errors and inconsistencies (tier A)
- **Definitions misused in prose.** For example: "its views cover 0.14 of the outputs", when
  Cov is a fraction of |D| counted once per output (range 0–2).
- **Mixed denominators** in one sentence ("costs 30%… another 15%").
- **Text contradicting a figure.** For example: "exceeds the limit from 12 attributes" while the
  figure shows timeouts at 11.
- **Stale counts after the data changed**: datasets, pairs, how many are from prior work. Check
  the abstract, the introduction, the opening of the experiments, the captions and the
  conclusion together.
- **Wrong equation or section numbers** baked into figure labels ("γ / Eq. (14)" after the
  equations moved). Prefer wording that doesn't break ("γ / default").
- **A legend entry for a method the section never defines.**
- **"We time all methods"** when one method appears in no figure.
- **Undefined terms** ("grouped statistics", N/b).
- **Pseudocode problems**: symbols used without definition, line references in the text that
  don't match, arguments missing from calls, leftover variables.
- **Proof problems** (see section-guides.md §5): data-dependent scales, the wrong neighbouring
  relation, sup-versus-fixed-N notation, claims beyond the values checked, an environment kind
  that doesn't match its label.
- **The same default value appearing as 0.62 and 0.63** without explanation.

## 3. Correct but misleading (tier B)
Sentences that are true but that a reader will take as contradicting a figure or another
sentence:
- "Every release explains the Master's holders by occupation…" is true over all views, but the
  figure counts only the exact view (6/10, 7/10). Say what is counted.
- "On Tax-dirty the view stage is accurate" is true (it matches the exact top-τ), but the exact
  stage itself loses 0.66. Separate "the private stage matches the exact one" from "the exact one
  is limited".
- A right-end value of a sweep that doesn't match the main table, because the sweep adds
  attributes that exist only in it. Say so.
- "More attributes do not hurt" while attribute@k drops from 0.82 to 0.20 on one dataset. Narrow
  it to the metric that doesn't drop.

## 4. Substantive reviewer concerns (tier C)
Each needs a decision. Give the options and a recommendation.
- **Missing competitor.** Is there an existing system a reviewer will name? Adapt it, or give a
  paragraph explaining why it doesn't apply.
- **Metric bias or circularity.** Is the headline metric measured against a reference that
  ignores the method's design goal? Is the defence of a design choice based only on the quantity
  that design optimises? Suggest evidence that doesn't depend on the metric.
- **Fairness of comparisons.** Does the optimised variant face unoptimised competitors? Is the
  timing on one machine per comparison?
- **Missing implementation details**: language, hardware, memory, timeouts, number of runs, how
  many hit the timeout.
- **Variance**: standard errors, or at least one sentence on them.
- **Parameter selection**: why these defaults.
- **Generality**: do findings rest on a few datasets or pairs? Are the weak cases explained?
- **Unexplained results that look odd**: values above 1 for a ratio, a method that is linear
  where an exponential one is expected, noise that "helps".
- **Results against the design**, reported honestly.

## 5. Writing and presentation (tier D)
Check against writing-style.md. The most frequent findings:
- Numbers without measure, setting or source; paragraphs crowded with numbers.
- Overstatements and causal claims without evidence.
- "X, not Y" constructions, coined undefined phrases, change-log language.
- Paragraph titles that state conclusions instead of naming the experiment.
- Results paragraphs not structured as setting → results with reference → conclusion.
- Figures not cited in order, subfigures not cited specifically, figures never discussed.
- Overloaded terms, inconsistent names, abbreviations not explained.
- Setup prose that should be bullets; full tables that belong in the appendix.

## 6. Venue compliance and build (tier E)
- **Template**: the official template version (for VLDB, the pinned `acmart.cls` of the
  official VLDB-Template repository and an unchanged `pvldb.sty`), with the mandatory blocks
  present (PVLDB Reference Format, licence, Artifact Availability).
- **Page budget**: compile the conference version with the co-authors' comments disabled. Find
  the page where the references start. Here 12 pages of body means the references start on page
  13.
- **Anonymity**: single-blind (VLDB) requires names, affiliations and country. Double-blind
  forbids them.
- **Artifact and full-version links** resolve, and the bibliography entry for the full version
  is complete.
- **Compile log**: undefined references or citations, multiply defined labels, overfull boxes
  that show in the PDF, caption-package warnings.
- Floats that drift past the section they belong to.

## 7. Open co-author comments (tier F)
- Active comment macros (`\ag{…}`, `\yuval{…}`, `\alon{…}`) that would print in the PDF.
- Comments that are commented out **without** an "(addressed)" note. They may have been dropped,
  not resolved. List them, so the author can confirm.
- Comments addressed in one place but not in the parallel place. For example, the abstract was
  updated but the contributions bullet wasn't.

## 8. Verification discipline
- For every number you flag, show the value you found and where (table cell, data file, figure
  panel).
- For every "missing" item, search the whole paper including the appendix before reporting it.
- Distinguish "wrong" from "unclear" from "a reviewer may ask". They go in different tiers.
- If you couldn't check something (no access to data), say so in the item.
