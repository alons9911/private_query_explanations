# Section-by-section guide

## Contents
1. Abstract
2. Introduction and running example
3. Preliminaries, model and definitions
4. Algorithms and pseudocode
5. Proofs, privacy and sensitivity
6. Experiments
   6.1 Opening paragraph · 6.2 Setup · 6.3 Methods · 6.4 Metrics · 6.5 Defaults and protocol ·
   6.6 Results paragraphs · 6.7 Case studies · 6.8 Running time · 6.9 What reviewers ask about
7. Related work
8. Conclusion
9. Appendix and full version
10. Keeping sections consistent with each other

---

## 1. Abstract

A pattern that worked, taken from a strong paper in the same area (DPXPlain):
context → the question → "we present X, to our knowledge the first framework that…" → what an
explanation is → which measures we adapt and that we bound their sensitivity → what the
algorithm does in its stages → what the guarantee is.

- That model abstract has no experimental results. The advisor later asked for **one** results
  sentence (datasets, number of query pairs, the headline number at the default ε). Make it
  concrete and as cautious as the experiments.
- Replace vague phrases with the actual statement. "bound their sensitivity" became the two
  bounds, 1/(1+γ) and 4/N.
- Keep to the length the advisors set (here 200–220 words).
- Whenever the experiments' headline numbers change, the abstract's change with them.

## 2. Introduction and running example

- **Start the running example early** (advisor: "start the running example here?") and use it
  throughout the paper.
- Make the example concrete: queries with an aggregate (AVG or SUM), a few example tuples, the
  changed predicate highlighted, all inside an `example` environment (advisor).
- Show the phenomenon in a figure right next to the example, as the system would release it.
  Here that meant noisy histograms with the real values as ticks, not exact counts.
- Contributions bullets must match the experiments as they now read. The advisor repeatedly
  asked to "align this item with the reframed Section 6": the cost of privacy (88% of the
  noise-free counterpart), the cost of the view stage (72% of the non-private optimum), and twice
  the coverage. Recheck the bullets after every change to the experiments.
- When an extension applies to only one setting, say which ("where the second output is not a
  selection" applies only to consistent query answering).
- If the example isn't fully consistent with the formal definitions (here the running example's
  refinement wasn't minimal), tell the author. Changing the example is their decision.

## 3. Preliminaries, model and definitions

- **Define every symbol before use, and every input of the problem.** An advisor asked "Should
  𝒜_R be part of the input as well?" The reference attributes were used inside Rep but missing
  from its arguments. The fix went through every level: Rep_γR(p, D, 𝒜_R), then Use(p, Q1, Q2,
  D, 𝒜_R), then Algorithm 1's Require line and the framework figure.
- **Don't let one symbol mean two things.** 𝒞 was both the output-constraint set and the
  candidate space. The candidate space was renamed ℰ.
- **Name what later text refers to.** "A_c has not been introduced. Adding one clause to the
  definition, writing A_c for the attribute of a candidate c, fixes it" (advisor). The same goes
  for a candidate named e in the definition and c everywhere else: use one name.
- **Give conventions for edge cases** (an index past the end of a group: "adopt the convention
  h_(j) = 0").
- **State hypotheses before results that need them.** A (1−1/e) guarantee needs monotone
  submodularity. If the proof is in the appendix, add one sentence stating the property and
  pointing there, before the guarantee is used.
- **Say how measures combine before using the combination** (advisor: "need to say how we
  combine the measures first?").
- Cite the most important reference for each adopted concept at the point where it's introduced.
- **Motivate each definition informally first.** For an explanation: why several and not one?
  Ask what makes a good one before giving the formal definition. Prefer text plus motivation over
  a formal definition for something simple (advisor: "No need to have a formal def for this").
- Use an example rather than a technical walkthrough where possible. "This is a technical
  explanation. Can it be explained intuitively? E.g., the first inequality ensures that…"
  (advisor).

## 4. Algorithms and pseudocode

Check pseudocode line by line, as a reader would.

- **Every symbol is defined** in the Require line or in an earlier line. Ê appeared in
  Algorithm 2 without definition, so a new line 2 defines it. The user put it at line 2, after
  the initialisation, not at line 1.
- **Every input is listed** (the reference attributes, the public size bound N̄ with its valid
  range, the budget split).
- **Arguments propagate.** If Use takes 𝒜_R, the call on its line does too.
- **No leftover symbols** (an unused "Counts" was removed from line 9).
- **Text line references match the lines.** After inserting a line, update every "Line 4" in
  the text. Here the renumbered references were not marked as changes.
- **The algorithm has a name in its caption** (Algorithm 1 is "PEEQ").
- **Explain the difference between similar symbols** (ℰ, all candidates, versus Ê, the
  candidates of the retained views).
- Place algorithm floats so they appear near their first mention without breaking the page
  budget. Moving the float's source earlier helped.

## 5. Proofs, privacy and sensitivity

The advisors' most consequential comments were here. Look for these failure patterns:

- **A data-dependent scale breaks DP.** "Line 5 passes Δ = 4/|D|, a data-dependent scale, so the
  runs on D and D′ are different mechanisms and the e^ε argument fails." The fix: a public N̄
  fixed before reading D, Δ = 4/N̄, the theorem stated on {D : |D| ≥ N̄}, and N̄ ≥ 1/α where a
  proof step needs it. A noisy count of |D| doesn't work: it costs budget and overshoots with
  constant probability.
- **The neighbouring relation matters.** Under the unbounded relation |D| isn't public, and
  neighbours have sizes N and N±1. Every "N is public" sentence has to go or be qualified.
- **Notation of global sensitivity**: GS_N(f) versus GS(f) = sup_N GS_N. Use the one that's
  meant.
- **Moving denominators.** Coverage has |D| in its denominator, and it changes between
  neighbours. Write the change exactly, for example |ΔCov| = |δN − s| / (N(N+1)) ≤ 2/(N+1).
- **Jointly versus separately maximised bounds.** Bounding three terms independently gave about
  5/(2(N+1)). The claimed 7/4 needed joint maximisation, and the justification had to say so.
- **Numerical maximisation is labelled numerical**, with how the maximum was found and why it
  doesn't depend on N. Or the claim is restricted to the values checked.
- **Integers aren't an interval.** Counts are integers, so "the values fill an interval" is
  false. State it for the real relaxation, or say the ends are approached.
- **Off-by-one in derived rules.** Setting 2 ln|C| / ((1+γ)ε) = 1 gives 1+γ = …, not γ = ….
- **Approximate versus exact.** If greedy is in fact exact for the objective, say so ("not
  merely a (1−1/e)-approximation…"), and give the right reason: each round takes the argmax.
  Then align the preliminaries that motivated the objective by the approximation guarantee.
- **Statement and proof must agree**, including the environment kind: a `thm:` label on a
  Proposition is a smell.
- **Complexity claims match the analysis.** "Two data passes" contradicted an analysis that
  charged one pass per view.
- Sanity-check bounds empirically when possible. A random search over small databases found
  N|ΔUse| ≤ 3.2, which supported the constant 4.

## 6. Experiments

The student rebuilt this section many times. The structure below is what survived.

### 6.1 Opening paragraph
State what is evaluated and the questions asked, each with its subsection: (1) do the
explanations reveal the change, (2) how much utility privacy costs and which design choice
causes the loss, (3) running time. End with a few sentences of main findings. Don't add a
separate "Summary" subsection; the user folded it into the opening.

### 6.2 Setup
- **Use bullet lists**, as in DPXPlain, for the datasets, query sources, methods and metrics.
  Anything in the setup that can be a list should be one.
- **Datasets**: one bullet each, with what the data is, its size, its source and a citation.
  "The 200,000-tuple clean file of Raha" isn't a description; say what the dataset contains.
  Don't treat a dataset specially because of where some pairs came from.
- **Query pairs**: one short paragraph or bullets on where they come from. Here: prior work
  (cited), and minimal refinements computed with an implementation of that work's search. Put
  the full table in the appendix. Show only the case-study queries in the body, compactly.
- Prefer existing benchmarks and query pairs from prior work over home-made ones. They are
  harder to dismiss. If prior pairs are too small for the method (DP noise swamps tens of
  changed tuples), use your own and say how they were built.
- Give each setting (here CQA, query refinement) one short line in the setup. Explain it fully
  in the matching case study.

### 6.3 Methods
- **One bullet per method**: a sentence on what it does and how it computes, and which stage
  or utility it evaluates (an exhaustive search over the explanation stage only).
- **Single out the baseline**: its own bullet, in bold, as the reference that ratios are
  measured against.
- Label methods used only for running time, and give each its own bullet.
- Make every compared method meaningful. Two exhaustive variants that coincide, or a variant
  equal to another, confuse readers. Decide which to show (ask the author).

### 6.4 Metrics
- One bullet per metric, with **a motivation sentence**: why this metric answers the question.
- Justify unusual choices against the standard one. Precision@k is the standard top-k measure,
  but many near-identical views show the same trend, so the paper measures attribute@k.
- Give a chance level for set-overlap metrics. Show it as a **Random** method in the same table,
  not in parentheses next to the main method.
- Say what each metric does and doesn't depend on (here the selection metrics don't depend on
  the release noise; that is a separate dimension).
- If the headline metric uses a parameter value different from the default (λ = 0 or γ = 0),
  justify it or change it. The user asked: "why not use the default γ?"

### 6.5 Defaults and protocol
- Every experiment varies one parameter and keeps the others at defaults that represent the
  most realistic case. State the defaults once.
- State runs per point (at least 10 per pair for timing, 40 for accuracy here), how results are
  aggregated, and a variance statement ("the runs move a dataset mean by at most 0.02 (standard
  error), far less than the pairs differ").
- Running time is measured end to end, for the whole algorithm.
- Compare methods' running times within one machine. Run parallel jobs as whole experiments,
  never by parallelising inside one run.

### 6.6 Results paragraphs
The structure the advisor and the student insisted on, for every paragraph:
1. **Title = the experiment**, not the conclusion ("Varying ε.", "Comparison with the optimum
   and the variants.").
2. **What was tested and the setting**: "All parameters at their defaults except…"
3. **Results, with a reference to the figure or table**: "The results are shown in Figure 5a."
4. **The conclusion** drawn from them, as a bottom line.

Also:
- Reference **subfigures** specifically (Figure 5a, not "Figure 5, top").
- Each figure is referenced and discussed. "Figure 11 is referenced only once and its content
  is never discussed. Either add a few sentences describing it, or drop the figure" (advisor).
- Number figures in order of first reference.
- Every insight in a table should be visible in a figure or the text. When removing a table,
  ask whether it held an insight that no figure shows.

### 6.7 Case studies
- Name and number them consistently. Each case study is pair 1 of its dataset (A1, S1, C1), and
  the running example's case study refers back to the running example.
- **Tell a story**: which query became which, which constraint forced the change (if it
  matters), and how the change produced the differences the explanations reveal. Keep it short.
- Show the queries compactly but visibly (a small table of Q1, Q2 and the constraint for each
  case study).
- In each case study, cite the subfigure with its explanations. Put the full top-k for every
  case study in the appendix and say so.
- Distinguish what the release shows (noisy) from what you computed exactly. Don't quote exact
  shares as if the release revealed them.

### 6.8 Running time
- A paragraph, not a subsection, unless the section is long. Use few numbers and bottom lines:
  "linear in N and |P|", "about eight times faster", "not feasible beyond k = 3".
- Show representative datasets in the body (three here) and the full grid in the appendix.
  State that the other datasets show the same trends, and cite the appendix figure.
- Watch log scales: they hide the growth of the faster methods. Give methods with a different
  growth regime their own column or panel.
- Be fair. If the paper's optimised variant is compared with competitors, either apply the same
  optimisation to them or say what happens when you do (with grouping, the competitors took
  0.87–0.89 of the optimised variant's time).
- Drop parameters that don't affect running time (ε, γ) from the timing grid.

### 6.9 What reviewers ask about (pre-empt in the text)
- Why there's no comparison with system X. Either adapt it or give one paragraph on why it
  doesn't apply (its output is predicates and can't be scored by the measure; it explains each
  group separately rather than the difference).
- Whether the headline metric is biased against or toward the method, and whether there's
  evidence that doesn't depend on it.
- Implementation language, hardware, memory, timeouts, and how many runs hit the timeout.
- Variance and standard error.
- Parameter selection: how k, ε and the defaults were chosen.
- The number of attributes of each dataset (put it in the dataset table).

## 7. Related work
- Group by theme. For each group, say how this paper differs; don't just list.
- Include the systems a reviewer will name as competitors, and say why they aren't compared, if
  the experiments don't say it.

## 8. Conclusion
Look at the conclusions of comparable papers. Here those were DPXPlain, the private clustering
explanations paper, and "Query Refinement for Diverse Top-k Selection". The shape that worked:
- **A summary paragraph**: the problem, the approach in one or two sentences, the key technical
  idea in plain words, and the main result. Make it plain. "so that each stage is calibrated to
  the sensitivity of its own score" confused the user. It became "so that the noise of each stage
  depends only on how much one individual can change that stage's score".
- **Future directions**: two or three concrete ones, each tied to a measured limitation. "The
  view stage ranks views by usefulness alone, which costs 28% of the non-private optimum;
  letting it also account for the best explanation that a view hosts, without raising its
  sensitivity, could narrow this gap." If the author can't follow a direction, rewrite it.

## 9. Appendix and full version
- The conference version (`\papertrue`) cites the full version for the appendix material; the
  full version (`\paperfalse`) includes it. Use `\ifpaper … \else … \fi` at each pointer.
- The full-version citation is a `@misc` entry with all authors, the title "(Full Version)", the
  year and a URL that resolves (check it).
- Put the full tables (all query pairs, every method on every metric, per-dataset grids, all
  case-study explanations, budget splits) in the appendix, each referenced from the body.

## 10. Keeping sections consistent with each other
After any change to results, check these places together:
- The abstract's results sentence.
- The introduction's contributions bullets and its example numbers.
- The experiments' opening findings.
- The conclusion's summary and future directions.
- Captions that quote numbers.
- The dataset and pair counts everywhere (for example "six datasets, 36 pairs, 10 from prior
  work").
