# Comment casebook

These are the comments made on the paper and how each one was resolved. They come from the two
advisors (AG and Yuval, as LaTeX comment macros in Overleaf) and from the student, who passed on
their own and the advisors' notes from meetings. Use it two ways: to find a similar earlier
comment when a new one arrives, and as examples of the standard the paper is held to.

Format: **who: comment** → resolution. "(open)" marks comments the advisors commented out
without an "addressed" note. Confirm those with the author before treating them as done.

## Contents
1. Framing and consistency across sections
2. Model, definitions and notation
3. Proofs, privacy and sensitivity
4. Algorithms
5. Experimental setup
6. Results and their presentation
7. Case studies
8. Figures
9. Tables
10. Wording
11. Conclusion, abstract, venue
12. Process requests from the student

---

## 1. Framing and consistency across sections
- **AG: "Section 6 now starts with the cost of privacy (86% of the utility of NonPrivPEEQ) and
  the doubled coverage, so please update this sentence [abstract] to match."** → The abstract's
  results sentence was rewritten around the cost of privacy and the coverage. It changed again
  when the ratio became per pair (88%).
- **AG: "align this item [contributions] with the reframed Section 6, which reports 86% of the
  utility of NonPrivPEEQ as the cost of privacy and 72% of NonPrivOpt with twice the coverage as
  the cost of the view stage."** → The bullet was rewritten with those three numbers. The student
  first asked what the difference between the old and new framing was.
- **AG: align with "60% of the best non-private selection… remove the 17 contrast pairs from the
  counts… note that 'where the second output is not a selection' applies only to consistent
  query answering."** → Counts fixed, contrast pairs removed, the CQA qualifier added.
- **Student: "should we mention that quality was measured on 36 pairs and running time on more?"**
  → They considered it, then kept one number in the abstract. The lesson: decide once how counts
  are stated, and use it everywhere.

## 2. Model, definitions and notation
- **Yuval: "Should 𝒜_R be part of the input as well?" / "discuss, where is 𝒜_R?"** → The
  student concluded, and it was confirmed, that 𝒜_R must be an argument of Rep_γR(p, D, 𝒜_R),
  and therefore of Use and of Algorithm 1's Require line. It was also added to the framework
  figure. The comment was marked "(addressed: …)".
- **Student: "E appears in Algorithm 2 but isn't defined as part of the algorithms."** → A new
  line 2 defines Ê = {(p, A) ∈ P̂ × Attrs : A ∉ attr(p)}. Line 4 draws candidates from Ê. The
  difference between ℰ (all candidates) and Ê (the candidates of the retained views) was
  explained to the student.
- **AG: "𝒞 already denotes the output-constraint set… Suggest renaming one of the two, for
  instance ℰ for the candidate space."** → Renamed.
- **AG: "A_c has not been introduced. Adding one clause to the definition… fixes it."** →
  Added. **AG follow-up: "the definition names a candidate e = (p, A), but every later use calls
  it c. Use c throughout."** → Unified.
- **AG: "The inner sum has no upper limit… adopt the convention h_(j) = 0 for j beyond the
  group."** → Convention added.
- **AG: "The (1−1/e) guarantee requires F_w to be monotone submodular, which is now proved only in
  the appendix… add one sentence."** → Added. Later superseded: greedy was shown to be exact (see
  §3).
- **AG: "Is γ_R a tunable argument or a fixed constant?… If it is always N, drop it from the
  argument list. If it stays tunable, the bounds should record that they hold at the default."**
  → γ_R = αN with a public α. The bounds are stated for that form.
- **Yuval: "need to say how we combine the measures first?"** (open)
- **Yuval: "start the running example here?"** (open)
- **Yuval: "add the most important reference for each one here?"** → References added for each
  adopted measure.
- **AG (early drafts): "What is an explanation? Why would we want several and not just one? Need
  to motivate this." / "No need to have a formal def for this. Just explain in text and add
  motivation."** → Motivation before formalism, and text instead of a definition for simple
  notions.
- **Yuval (early drafts): "This definition limits to histograms over numerical attributes.
  Simplify?" / "Add a query distance measure Δ… such that Δ(Q(D), Q′(D)) is minimal."** → The
  definitions were generalised and minimality was made explicit.

## 3. Proofs, privacy and sensitivity
- **AG: "Line 5 passes Δ = 4/|D|, a data-dependent scale… the e^ε argument fails. Fix: add Ñ
  and α to Require and pass Δ = 4/Ñ"**, under three conditions: Ñ fixed before reading D (not a
  noisy count), the guarantee on {D : |D| ≥ Ñ}, and Ñ ≥ 1/α. → A public bound N̄ with
  1/α ≤ N̄ ≤ |D| went into Algorithm 1, with Δ = 4/N̄. γ_R = α|D| stays inside Use, and the
  text no longer calls γ_R public.
- **AG: "Publicity of |D| is necessary here but it is not sufficient… a mechanism that takes its
  scale from |D| runs the exponential mechanism at two different temperatures… Either adopt the
  bounded relation, or fix the scale from a public N̄."** → The public N̄ was chosen. **AG
  follow-up: "Only half fixed… the section still calls N public elsewhere"** → Every "N is
  public" sentence was rewritten. Only N̄ is public.
- **AG: "The statement contradicts its proof… Also the label thm: sits on a Proposition."** →
  The statement was restated with N̄ and the label fixed.
- **AG: "The bound depends on N, so the left-hand side should be GS_N(Use) and not GS(Use)."** /
  **"GS(Use) above is sup_N GS_N, a constant, not the 4/N̄ the mechanism uses; write
  GS_N̄(Use)."** → Notation fixed.
- **AG: "The bound is right, but the details are incomplete, since Cov has |D| in its
  denominator… |ΔCov| = |δN − s|/(N(N+1)) ≤ 2/(N+1)."** → The derivation was completed.
- **AG: "These two movements fix N and γ_R on D, but the neighbor has |D′| = N+1… the subsection
  currently uses three different conventions… the true constant is 7/(4N)."**, and later: "the
  three bounds applied independently yield roughly 5/(2(N+1)). Getting 7/4 needs s·m/K′ maximised
  jointly…" → The case analysis was rewritten with N and γ_R both moving, and the constant was
  justified by joint maximisation.
- **AG: "This step is a numerical maximisation at two values of α, yet the proposition claims
  every α ∈ [0,1]… say how the maximum was found and why it is independent of N."** → The
  numerical step was labelled and the claim restricted. **AG: "Overclaim… say 'at every γ_R = αN,
  α ∈ [0,1]' in both places."** → Fixed.
- **AG: "Gap: Step 4 shows |ΔUse| < 4/N, not 4/(N+1)… holds only for N ≥ 1/α."** → The
  condition N̄ ≥ 1/α was added.
- **AG: "Counts are integers, so the admissible pairs are not a convex set… state the proposition
  for the real-valued relaxation."** → Restated.
- **AG: "At γ = 0 this bin is excluded from the sum on D… and included on D′… As written it reads
  as though the bin sat in both sums."** → One clarifying sentence added.
- **AG: "This sentence is dense… state that a neighbour of a database of size N has size N+1 or
  N−1, since that asymmetry is exactly what the two cases turn on."** → Rewritten.
- **AG: "The wording reads as if the in-view case were the worst case, which is the reverse…"**
  → Corrected.
- **AG: "The sensitivity of the product is o1 + o2 + 1, so it grows with the two output sizes…
  Saying it grows with the outputs would be more accurate."** → Reworded.
- **AG: "Slightly overstated. Section 4.1 bounds the smoothed Histogram Distance… but gives no
  bound for Rep or Cov on its own"**, with a follow-up suggesting the exact sentence. → Replaced
  with what each section actually bounds.
- **AG: "The workflow paragraph says γ is refreshed each round… Suggest carrying the index."** →
  The bound was stated for the round's γ_i.
- **AG: "The response replaces the (1−1/e) claim with exactness, which is correct and better,
  but: (1) the first sentence reads as a negative result… (2) 'precisely its marginal gain' holds
  only when each round takes the argmax… (3) Preliminaries still motivate the objective via the
  (1−1/e) guarantee; align it."** → All three were done. The lesson: when a result gets stronger,
  update every place that relied on the weaker one.
- **AG: "The first sentence gives the wrong reason. The score equals the marginal gain only
  because each round takes the argmax…"** → The reason was fixed ("With the argmax in place of
  ExpMech…").
- **AG: "Off by one: setting … = 1 gives 1 + γ = …"** → Fixed. The text also notes that
  |C_i| ≤ τ|Attrs| is an upper bound, the safe side.
- **AG: "'which fixes the form τ = ck' is stronger than the argument… Call it a heuristic and
  point to the experiment that varies c."** → "As a heuristic, we keep τ a small multiple of k",
  pointing to the τ experiment.
- **AG: "Incorrect: diversity is soft (λ > 0 allows repeats)… the k explanations need not carry
  distinct attributes."** → The clause was dropped.
- **AG: "'Two data passes' contradicts the analysis above…"** → Corrected to "the two
  data-dependent terms".

## 4. Algorithms
- **Student: "go over the algorithms carefully to find gaps, undefined things, etc."** → A full
  pass found: Ê undefined (fixed with line 2); the reference attributes missing from the inputs;
  an unused Counts in line 9; the Use call missing 𝒜_R; the diversity term needing its
  arguments, written Div_S(A, ℰ_out); text line references needing renumbering.
- **Student: "the line you added should be line 2, not line 1"** and **"don't put all the line
  numbers you updated in \added, just update them"** → Done.
- **Student: "Algorithm 1 should be called PEEQ"** → `\caption{\sys{}}`.
- **Student: shorten the Require line to keep the page budget** → "⊆ Attr(D)" and "privacy" were
  removed from it.

## 5. Experimental setup
- **Student: datasets as a bullet list, as in DPXplain; the same for competitors, metrics and
  anything in the setup that can be a list.** → Done.
- **Student: "remove the brackets real/synthetic from the datasets"** → Removed.
- **Student: describe Tax properly ("you say 'the 200,000-tuple clean file of Raha' but not what
  this dataset is")** → A full description, like the other datasets.
- **Student: don't mark some datasets as special because their pairs came from another paper;
  merge the rows** → Table 1 merged and the special marker removed.
- **Student: query tables out of the chapter into the appendix; describe the sources in one
  paragraph** (prior query-refinement work, and pairs generated with its mechanism). → Done.
  **Follow-up: "don't separate into bullets what we used only for running time and what for
  quality; write in one point which pairs served what and by which rule, and point to the
  appendix table."** → Done.
- **Student: prefer benchmarks and query pairs from prior work over our own** → The ACSIncome
  pairs were taken from Erica. Own pairs were kept where prior pairs were too small for DP, and
  the paper says how they were built.
- **Student: "is the refinement mechanism based on prior work? is it minimal?"** → Every
  refinement was made exactly minimal. The running example was not, and that was flagged.
- **Student: "change the baselines paragraph to 'baseline and algorithm variations' and define
  one baseline to measure against (the brute force in one stage); the rest are variants."** /
  **"make the baseline a bullet too and emphasise it."** → A bold "Baseline" bullet; variants as
  separate bullets.
- **Yuval: "No description of these methods in paper?"** → One bullet per method, with what it
  computes and which stage it evaluates.
- **Student: "add to each algorithm's definition which utility it checks, since e.g. exhaustive
  top-K or full only check the explanation stage."** → Added.
- **Student: names. "FullExhaustive" and "TopKExhaustive", later ExhAll, ExhTopK, ExhPEEQ;
  NonPrivate later became NonPrivPEEQ.** → Names live in macros, and the figure legends were
  regenerated (the student: "the legends don't contain the new names").
- **Student: a motivation sentence for each metric; present precision@k as the standard, explain
  why it doesn't fit, and measure attribute@k instead.** → Done.
- **Student: "why measure the approximation ratio with λ = 0? against which baseline?" / "why not
  use the default γ?"** → The evaluation was moved to the defaults, and the reference was stated.
- **Student: "remove 'All measures use exact histograms, so the release noise does not enter
  them' and put a short sentence that these metrics measure the quality of the explanations, and
  why we define them."** → Replaced.
- **Student: "remove the paragraph 'Independent runs shared a 4-core cloud machine…'"** →
  Removed. Machine details stay out unless needed for fairness.

## 6. Results and their presentation
- **Yuval: "Start the section by describing the experiment: what did you run, and what question
  does it answer?… consider a paragraph title that names the experiment."** and **Student:
  "the paragraph title should be the title of the experiment, not the conclusion. Each paragraph:
  what the experiment included (what we wanted to test, the settings, e.g. all parameters at
  defaults except…), then the results with a reference to the figure or table, then the
  conclusions."** → This became the structure of every results paragraph.
- **Yuval: "When discussing a figure/table, open with 'The results are shown in Table X / Figure
  Y' (and what is measured) before the numbers."** → Adopted.
- **Yuval: "Average of what?… Name the measure once per paragraph, at least."** → Adopted
  everywhere.
- **Yuval: "Figure 11 is referenced only once and its content is never discussed. Either add a
  few sentences describing it, or drop the figure… place it after Figures 9 and 10 or
  renumber."** → The figure was discussed or moved, and figures were renumbered in order of
  appearance.
- **Student: "figures must be numbered by order of appearance in the text"**, and later **"go
  over the chapter and make sure all figures appear in the same order"** → Done. Floats were
  moved, not references.
- **Student: "remove the summary paragraph and put a few sentences at the end of the first
  paragraph"** → Done.
- **Student: "make runtime a paragraph with a title under 6.2 instead of a subsection"** → Done
  (later moved back once on request).
- **Student: "don't talk about 5,000 years or 10^4; just say not feasible… there are many, many
  numbers in the runtime paragraph; fewer numbers, more bottom lines."** → Done.
- **Student: runtime figure with 3 representative datasets; say the trends are the same; full
  grid in the appendix.** → Adult, ACSIncome, COMPAS in the body, and a six-dataset grid in the
  appendix.
- **Student: "the problem is that on this graph we don't see the growth of the other methods
  because of the log scale."** → Separate handling for the exhaustive methods.
- **Student: "epsilon and gamma don't affect running time, so drop them?"** → Dropped from the
  timing grid.
- **Student: "be critical of the results and make sure we don't get strange results that may
  come from mixing machines."** → Sanity checks were run on machine mixing, and comparisons were
  kept within a machine.
- **Reviewer-pass proposals that were discussed but are not in the paper** (status checked
  against the git history: never added): a fair runtime comparison (with grouping applied to
  them, the competitors take about 0.87–0.89 of BatchPEEQ's time); a variance statement; concrete
  evidence for the view stage (output tuples per explanation) instead of only coverage. The
  student asked where each would go and whether experiments or prior work back it, and the
  sentences were not inserted. Raise them again as decisions, not as accepted fixes.

## 7. Case studies
- **AG: "regenerate Figure 4 to show only the top-2 explanations of each of the two strongest
  use cases (we suggest A2 and C1), as a compact figure."** → The student kept three case
  studies. First two had top-2 figures in the body. Then all three got them (subfigures a/b/c),
  the full top-5 figure went to the appendix, and each case study cites its subfigure.
- **Student: "I want the top 2 with the highest score / most insightful"** → Tried, then
  reverted to the earlier choice ("let's keep the previous version for now").
- **Student: "the Adult case study lacks a reference to the running example"; "reverse the
  order so all case studies are index 1"; "show the queries themselves… which query became
  which (and the constraint if interesting)… tell a story of how the change led to the
  differences… don't lengthen excessively; show the queries prominently but compactly."** →
  Done: the case studies are A1, S1 and C1, with a compact query table (tab:cases) and a short
  story for each.
- **Yuval: "Include the queries for the use case?"** → Same table.

## 8. Figures
- **AG: Figure 2 spec** (single column, 3.33 × ~1.5 in, vector, 7–8 pt, shared y-axis, one
  legend, (a)/(b) only, light grid, framework colours, noisy histograms instead of exact counts;
  update the caption; `figure*` → `figure`). → Regenerated to that spec with a fixed seed. Later
  the student asked to cite its panels as subfigures 2a/2b; done with `\phantomsubcaption`.
- **AG: compact released-histogram figure with ±2σ dashed lines.** → The advisors later removed
  the figure.
- **Student: legends "Noisy Q1", "Noisy Q2", "real values".** → Applied to every histogram
  figure.
- **Student: bins of numeric attributes must be equal-width** → Re-binned, and the affected
  experiments re-run.
- **Student: reduce the space of the histogram figures and make them nicer, inspired by a
  related paper.** → A compact two-explanations-per-row design. The student rejected a later
  structural change and asked only for tighter plots.
- **Student: "split Figures 4, 5, 6 into subfigures by rows and fix the references to be
  specific."** → Done, with no `\added` in captions.
- **Student: "fix this so they are on the same line"** (y-labels) → `align_ylabels`.

## 9. Tables
- **Student: the parameter table "is crowded and inconvenient to read"; it partly overlaps
  Figure 5. Replace it with (a) distinct attributes against λ and (b) a dual-axis plot of
  ApproxRatio and coverage against τ, "and ask if there's another insight in the table worth a
  figure."** → Two figures. The budget split went to the appendix, and the other metrics were
  offered for panel (a).
- **Student: make the main quality table clearer, so the conclusions stand out (a heatmap, or
  highlight good and bad cells); verify every value.** → All 77 cells were verified against the
  data. The colour options converged on a continuous red–grey–blue scale, with equal values
  getting equal colours, at first coloured relative to PEEQ. Corrections along the way: "the
  colours aren't coherent", "two 0.16 cells have different colours", "PEEQ looks bad next to the
  rest". **Advisor (via the student): prefer the 0–1 version, and change blue to green.** →
  Both tables were coloured by value on [0, 1], red–grey–green, with PEEQ still in bold.
- **Student: "why is the chance level only on attribute@k and only on PEEQ?… then put Random next
  to it in Table 3."** → A Random column replaced the parenthesised chance level.
- **Student: "I don't want 'references' written"; header "ApproxRatio vs. NonPrivPEEQ".** →
  Done.
- **Student: caption of the full table, "missing why there are empty values", and two sentences
  that were unclear and unnecessary.** → Explained the dashes and removed the two sentences.
- **Student: "table 5 in the appendix is now split and fits on the same page; merge it."** → One
  tabular.
- **Student: "remove the Query sizes columns… and the constraints column from the table that has
  none."** → Done.
- **Student: "give me a block of the whole table to replace", "no \added inside the table".** →
  Whole-table blocks without markup.

## 10. Wording
- **Yuval: "'Hide' sounds negative…"** → "A high score ratio does not mean the same
  explanations".
- **Yuval: "'Refinement' is overloaded… 'a view and its specialization by one more
  condition'"** → Adopted.
- **Yuval: "'Right' implies a ground truth… 'mostly agree with the filtered optimum'."** →
  Adopted.
- **Yuval: "is tractable a correct term here?"** → Replaced with "efficient in practice".
- **Yuval: "explain what each abbreviation stands for, or don't use abbreviation."** → Adopted.
- **AG: "Reads as a change log ('it scored', 'now')… Rephrase as a counterfactual."** → Adopted.
- **Student: "why did you reverse the order in this sentence? restore the original wording."** →
  Restored. Don't reorder co-authors' sentences.
- **Student: "what does 'noise sometimes helps' mean?" / "what does F(B1)/F(B3): cost of
  smoothing alone mean?"** → The unclear phrasing was replaced with what was measured.
- **Student: remove "The noise of the release (standard deviation about 42 per bar) is small
  against the bars of S1 and C1 but not against the smaller bars of A2." and "Percentages below
  are exact".** → Removed. Don't add asides the reader doesn't need.

## 11. Conclusion, abstract, venue
- **Student: add an abstract "inspired by DPXplain's abstract; e.g., it doesn't mention
  experiments at all."** → Written in that shape. The advisors later added one results sentence.
- **AG: abstract results sentence, the two sensitivity bounds, 200–220 words.** → Done.
- **Student: a conclusion "with examples from earlier papers (DPXplain, Clusters, Query
  Refinement for Diverse Top-k Selection)"** → A summary paragraph and a future-directions
  paragraph. Two sentences were rewritten after the student asked what they meant.
- **Student: the VLDB Artifact Availability URL; the full-version citation must be valid; push to
  main.** → The URL set in `\vldbavailabilityurl`, a `@misc` full-version entry with a working
  URL, and `full_version.pdf` at the repository root.
- **Student: "do we need the country in the authors for VLDB?"** → VLDB is single-blind: names
  and affiliations are mandatory, and country is part of the affiliation block.
- **Student: "make sure I'm using the right VLDB template."** → Compared against the official
  repository. Only `acmart.cls` differed (v1.70 against the pinned v2.19). It was replaced and
  the temporary compatibility shim removed.

## 12. Process requests from the student
- "If you make any decisions, ask me first." → The working agreement's first rule.
- "Don't fix anything, just bring me the review." → Review mode.
- "Do all the direct fixes and short additions; for the computations, explain each one to me
  first." → Split findings by whether they need a decision.
- "For now don't change the introduction and Example B.2." / "Ignore Yuval's comments for now."
  → Freezes.
- "Comment out, don't delete" (the CQA and contrast experiments). → Removal policy.
- "Put in overleaf_update only the files relevant to this change." → Hand-back policy.
- "It's fine to exceed 12 pages for now; we'll think about shortening later." → Waivers are
  temporary. Keep reporting the overflow.
- "Answer in Hebrew." → The user's language in chat.
