---
name: paper-write-review
description: Write, revise and review academic research papers (computer science, databases, data privacy; LaTeX/Overleaf, often co-edited with advisors). Use this skill whenever the user asks to draft or rewrite any part of a paper (abstract, introduction, model, algorithms, proofs, experiments, related work, conclusion, appendix), to address advisor, co-author or reviewer comments, to make or fix figures and tables for a paper, to sync with a new Overleaf version, to prepare a submission or camera-ready version (page limit, VLDB/SIGMOD/ACM template, full version), or to "go over the paper like a reviewer". Use it even when the user only pastes one sentence or one comment from the paper and asks what it means or how to fix it.
---

# Writing and reviewing an academic paper

This skill comes from a long collaboration on one paper (a VLDB submission on differentially
private explanations). It was written with a PhD student and edited by two advisors in Overleaf.
It records what the student asked for again and again, what the advisors' comments taught, and
how each comment was resolved. The rules are general; the examples come from that paper.

## First decide the mode

- **Review mode**: the user asks for a review, a reviewer pass, comments, or "what's wrong with
  this". Report, and don't touch the paper. A review the user didn't ask to apply is a list of
  proposals; they decide what goes in. Follow [Review mode](#review-mode) below.
- **Write/revise mode**: the user asks you to write, change, shorten, fix or answer a comment.
  Make the change, and only that change. Follow [Write/revise mode](#writerevise-mode).
- **Explain mode**: the user quotes a sentence and asks what it means ("מה הכוונה ב...", "what is
  X?"). Answer plainly in their language. A question like that usually means the sentence is
  unclear, so offer a clearer version, but don't apply it unasked.

If the request mixes modes ("review it and fix the obvious things"), split the findings. Apply
the direct, local fixes (typos, wrong numbers, short clarifications). Bring everything that
changes a claim, a result, the structure or the length back as a decision, with your
recommendation.

## The working agreement

These came from the user's corrections. Each one exists because breaking it cost a round trip.

1. **Ask before every decision.** That covers choosing between framings, dropping or adding
   content, changing a number's definition, running new experiments, renaming methods, and
   touching sections the user froze. Give the options with a one-line trade-off each and a
   recommendation. Make it easy to answer briefly ("1a, 2b, 3 keep"). Don't ask about things
   with an obvious conventional answer; do those and say so.
2. **Change only what was asked.** Don't "improve" a figure, a sentence order or a neighbouring
   paragraph on the side. An unrequested change to a figure ("why did cases_top2 change?") or a
   reordered sentence ("why did you flip the order of this sentence? restore it") costs trust
   and a revert.
3. **Co-authors edit concurrently.** Before any change, sync with the user's latest version and
   diff it against yours. Never overwrite the co-authors' edits. Hand back only the files changed
   in this step, compared with what the user already has. See
   [references/coediting-workflow.md](references/coediting-workflow.md).
4. **Mark changes the way the group does.** Here new body text goes in `\added{...}`. It doesn't
   go in captions, inside tables, or on renumbered line references. Removed material is
   commented out with a short note, not deleted. An addressed comment is commented out with
   "(addressed)".
5. **Respect freezes.** "Don't change the introduction for now" or "ignore Yuval's comments for
   now" holds until the user lifts it. Report anything you notice there instead of fixing it.
6. **Talk in the user's language; write the paper in its language.** Here that means Hebrew in
   chat and English in the paper. Quote paper text verbatim when you discuss it.
7. **Report honestly.** If something failed, was skipped, or is still running, say so. A number
   you didn't verify is labelled as unverified.

## Writing principles (short form)

The full rules, with before/after examples from the paper, are in
[references/writing-style.md](references/writing-style.md). Read it before writing more than a
sentence or two of paper text.

- Write like a person: concise, specific, no filler, no overstatement.
- Every number carries its measure, its setting and its aggregation, and the reader can tell
  where it comes from. "Average of what?" is the comment you're preventing.
- Give bottom lines and interesting findings. Skip trivial ones ("larger ε gives better
  accuracy").
- Make claims exactly as strong as the evidence. Use no causal "because" without evidence. Don't
  imply a ground truth ("right") when you mean agreement with a reference.
- Use one term per concept. Don't reuse the paper's key word for something else ("refinement"
  for a sub-view in a query-refinement paper).
- Don't write change-log language ("now", "previously", "it scored") or internal history
  ("earlier drafts"). The reader only sees this version.
- Shortening must not sharpen claims. Re-read every shortened sentence for new overstatements.

## Section-by-section guidance

[references/section-guides.md](references/section-guides.md) covers the abstract, introduction,
model and definitions, algorithms and pseudocode, proofs (with DP and sensitivity checks),
experiments (setup, methods, metrics, results paragraphs, case studies, running time), related
work, conclusion, and the appendix or full version. Read the part for the section you're
touching.

## Figures and tables

[references/figures-tables.md](references/figures-tables.md) covers compact vector figures,
shared legends, consistent colours, subfigures and how to cite them, numbering in order of
appearance, heatmap tables with a colour scale that stays consistent, captions, and when to turn
a crowded table into figures.

## Write/revise mode

1. Get the current version (the user's latest zip or PDF, or the repo) and diff it against what
   you last had. Note the co-authors' changes before editing.
2. Find the exact place and read the surrounding paragraph and everything it depends on:
   definitions, the figure it cites, the numbers' source.
3. If the change involves a choice, stop and ask (working agreement 1).
4. Write the change according to the style rules. For numbers, recompute or look them up from the
   data. Never re-type them from memory.
5. Compile. Check for undefined references, overfull boxes, the page budget, and that floats
   land where intended.
6. Hand over: the changed files only, a short list of what changed and why, and anything left
   open. In this project that means `docs/overleaf_update/` and a zip.

When answering an advisor's comment, look in
[references/comment-casebook.md](references/comment-casebook.md) for a similar earlier comment and
how it was resolved. Many comments come back in a new form.

## Review mode

Read [references/review-checklist.md](references/review-checklist.md) for the full checklist.
The procedure:

1. **Collect the paper as the reader sees it.** Read the compiled PDF (the conference version
   and, if there is one, the full version) and the sources. Note the venue rules: page limit,
   template, anonymity, mandatory blocks.
2. **Run the mechanical checks.** `python scripts/paper_lint.py <main.tex> [--pdf <pdf>]` from
   this skill's directory. It reports undefined or unused labels, figures cited out of order,
   change markup in captions or tables, open comment macros, overstatement words, long
   sentences, number-heavy paragraphs, abstract length, and the page where the references start.
   Treat its output as leads. Verify each one before reporting it.
3. **Read once as a reviewer at the venue.** Ask what the paper claims, whether the evidence
   supports each claim, what a reviewer would ask for (missing baselines, fairness of
   comparisons, circular metrics, variance, implementation details), and whether a newcomer can
   follow the definitions.
4. **Audit the numbers.** Check every number in the text against its table, figure or data
   source. Check every number repeated across sections (abstract, introduction, experiments,
   conclusion) for agreement. On this paper, one audit found ten wrong numbers.
5. **Check internal consistency.** Notation, symbols defined before use, algorithm lines against
   the text's line references, method names, figure order, captions against plots.
6. **Check open comments.** List advisor comments that are still active, and commented-out ones
   that carry no "addressed" note, so they don't silently disappear.
7. **Write the report** in the format below. Don't edit the paper.

### Review report format

Write the report in the user's language. Quote the paper in its own language. Keep each item
self-contained: a reader should act on it without opening the chat.

```
# Review: <paper title> (<version>, <date>)

## Summary
<3-5 sentences: what the paper does, the main strengths, the main risks a reviewer would raise>

## A. Errors and inconsistencies (fix in any case)
1. **<short title>** (<section, page or file:line>)
   - Quote: "<the exact text>"
   - Problem: <what is wrong, with the evidence: the figure, table or data value>
   - Suggested fix: "<concrete rewrite>" or <action>

## B. Correct, but reads as wrong or unclear
## C. Substantive concerns a reviewer is likely to raise
   (each with options and a recommendation, since they need a decision)
## D. Writing and presentation
## E. Venue compliance and build
   (page budget, template, mandatory blocks, references, compile warnings)
## F. Open comments from co-authors
## Decisions for the author
<numbered list of the items that need the author's choice, answerable as "1a, 2b">
```

Order the items in each tier by impact. Prefer fewer, verified items over many speculative ones.
If something can't be verified (no data access), label it.
