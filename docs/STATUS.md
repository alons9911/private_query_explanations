# Status and next steps (handoff note)

Keeps the state of the work outside the chat context.

## 2026-11-27 evening: HANDOFF (a new session may continue)
Read this section first.  The user writes in Hebrew and wants answers in Hebrew.  WRITE THE CHAT REPLIES
IN HEBREW: the "English display" was not a platform translation -- the replies themselves were written in
English (file captions written in Hebrew showed in Hebrew; screenshot 2026-11-28).
* Paper: paper/ = the user's Overleaf version (zip "Private_Query_Refinement_5", copied 2026-11-27)
  + our refinement-only experiments chapter, figures, appendix tables, 3 bib entries (COMPAS, LSAC, MEPS),
  and `\input{sections/pairs_table}` in the appendix.  User: do NOT change sections/introduction.tex or
  Example B.2 in sections/appendix.tex for now (B.2 cites fig:case-c1, now commented out -> "Figure ??").
  Upload package for Overleaf: docs/overleaf_update.zip (rebuild it after changes; Overleaf does not unzip).
* Names (macros.tex, the user's): \sys = PEEQ, \sysopt = OptPEEQ, \Bone = NonPrivate, \BF = OPT (the
  non-private optimum over all views, computed exactly by greedy), \Btwo = Exhaustive (exhaustive search over
  the retained views).  Figure legends read these from paper/macros.tex (src/pqde/paper_figures.py NAME).
* Open decisions (ask the user, Hebrew):
  1. Erica's own pairs (pilot, results/erica_pilot/scores.csv, scripts/erica_pilot_*.py, pairs EA*/EC*/EH*):
     PEEQ 0.54-0.82 of OPT where the refinement changes hundreds of tuples (EA2, EC1, EC2), ~random where it
     changes tens (EA1, EC3, all Healthcare, N = 887).  User (2026-11-27 21:00): run the experiments on
     them now, decide later whether they go in the paper ("maybe only the running times").  Until then
     their results stay OUT of results/ and of the chapter.
  2. Contributions bullet of the introduction: user said "not yet".
* Quality suite on Erica's 10 pairs (EA1 EA2 EA4 EC1 EC2 EC3 EH1 EH2 EH3 EH5): running locally,
  `python -m pqde run e2 e3 e6 e8 | e7a e7g --pairs ... --out results_erica` (gitignored; logs
  results_erica/q1.log, q2.log).  When done: copy the raw CSVs to results/erica_pairs/ (committed), and
  summarise with their own script; do NOT append them to results/.
* Runtime rerun, RUNNING since 2026-11-27 21:17 (approved option a + the user's 21:00 go-ahead): every
  method of pqde.runner -- PRIV_EXPL (PEEQ), OPT_PRIV_EXPL (OptPEEQ), B1 (NonPrivate), B2 (Exhaustive), B3,
  OPT, SINGLE_STAGE, EXH_ALL (exhaustive over every view, pruned) and EXH_NAIVE (unpruned; E4 k sweep and
  E5 default point only; extrapolated, recorded as timeout + inferred, when its first block says it cannot
  fit in 30 min).  Methods without a view stage build without Use (stats rep="none") and pay for every
  view's histograms.  E4, E5, E7t, E7t7 on the 36 refinement pairs + Erica's 10.  12 cloud shards rt-1..12
  (tag pqde-rt, branches ...-rt-<n>, `scripts/shards_status.sh rt`; plan scripts/plan_runtime_shards.py,
  estimated ~32 h each, 1,500 process-hours in all).  Sessions: rt-1 session_01U646mbbEX3ZMekyoEYEhpW,
  rt-2 ..mYV6bZmAsH3QAAGRdV, rt-3 ..mcC7Vy6YNGeQhYJY8J, rt-4 ..maCX112GxzmvmUSoEy, rt-5 ..mbHYeTPcSDGUKifcmj,
  rt-6 ..mbXR5h1gsxCmbdpDYd, rt-7 ..mb572zPWHUN71WUGPZ, rt-8 ..maCBu4hm9MuJXpYZxD, rt-9 ..mYpHFm9PiYEHqRiEaW,
  rt-10 ..mZwjW8ruvGCNRwzaig, rt-11 ..mb8g6ZnDrwNgydVwZQ, rt-12 ..maJGX1JpTCk582CJfA (prefix session_01U646).
  When done: fetch the branches into results_shards/, merge (`scripts/merge_shards.py --shard 'rt-*'
  e4 e5 e7t e7t7`; keep Erica's pairs out of the paper's figures until the user decides), redraw Figure 11,
  rewrite the runtime paragraph, remove its \alon note.
* PREVIEW of the runtime rerun, RUNNING since 2026-11-27 21:36 (user chose option a: results within ~10 h
  for writing, the full rerun above continues and replaces them later): configs/experiments_preview.yaml
  (3 repeats per point, E7 3 attribute orders, early_stop_factor 2 for B2/EXH_ALL: stop after the first
  block when it says > 2x the time left; estimate within 10-16% of actual), E4 one job per (pair, sweep).
  12 cloud shards pv-1..12 (tag pqde-pv, branches ...-pv-<n>, `scripts/shards_status.sh pv`, plan
  scripts/plan_preview_shards.py, est. 6.3 h).  Sessions (prefix session_01U646): pv-1 mZEcyBPskN7uS4DVPG,
  pv-2 md7GK7UDEASmAAJhqd, pv-3 mcuz9yCpjG9nksJqbR, pv-4 mYxUscqpdKa4YEdckX, pv-5 mbYNP3iA3JFiu5X8zc,
  pv-6 maMmN7BAB8AT5c54wb, pv-7 maLftCki2CKHyPTUVk, pv-8 mbBoNLAB4KE9suQWvo, pv-9 mcAt5rKCemfxVBBAy6,
  pv-10 mYy6pVpTo4PVkHpkpx, pv-11 mcsQseSvEMspNhYTNq, pv-12 mYwpgLnTpataST7z7o.  When done: merge into a
  SEPARATE directory (not results/), draft the runtime paragraph and Figure 11 from it, marked provisional.
* pv-8 ARCHIVED 2026-11-28 10:10 (user): container restarted ~every 2 h on the old code and never finished a point at
  |Attrs| = 11; its four E7t7 jobs (ACS_Q1C1, ACS_Q2C2, ACS_Q3C5, CO1) stop at |Attrs| = 2..10 (branch ...-pv-8, 80e5778).
* pv-8b (session_01U646mdGaR1DfShdNea69Qj, 2026-11-28 08:56, user approved): the 29 short jobs queued on pv-8.
  pv-8 will run them too: when merging the preview, keep pv-8b's copy and drop pv-8's duplicate job dirs.
* Restart fix (checkpoint per run, user approved 07:08): merged on rt-1,2,3,5,6,10,11; rt-4,7,8,9,12 and pv-3,6,8
  refused a peer message -- the user must confirm in those sessions.  Preview merged in results_preview/,
  draft docs/runtime_draft.tex, checks scripts/runtime_sanity.py; figure options PQDE_RT_SCALE=linear,
  PQDE_RT_EXH_K_ONLY=1, PQDE_RT_SWEEPS=k,data_fraction,view_fraction,tau (user: drop eps and gamma),
  PQDE_RT_SPLIT_K=1 (user: the exhaustive searches against k in a column of their own).
* TopTauExhaustive is now UNPRUNED (user, 2026-11-28 10:00): every candidate of the retained views (EXH_TOPTAU);
  the pruned B2 of the rt/pv runs is no longer shown.  Supplementary run tt-1..5 (configs/experiments_toptau.yaml:
  EXH_TOPTAU + PEEQ + OPT, E4 sweeps k and tau, 10 runs, 46 pairs, ~5 h from 10:03): sessions (prefix session_01U646)
  tt-1 mYjvKLxrPG2LeDjwTg, tt-2 maH46SRze3x2n7uFos, tt-3 ma3jQnpbj8u8UQ5DfM, tt-4 mZuckkXFfeQiVPU7wy, tt-5 mae8cjzMwTfXkFwPnh.
  When done: merge (`merge_shards.py --shard 'tt-*' --out results_toptau e4`), add EXH_TOPTAU to the k column of the
  runtime grid and its numbers to the paragraph (replace the \alon note).  Names: \Btwo = TopTauExhaustive,
  \TopKExh = TopKExhaustive (EXH_ALL), \FullExh = FullExhaustive (EXH_NAIVE).
* Erica's copies of Adult and COMPAS are OUT of the paper (user, 2026-11-28 12:20, option 2): the paper has 40 pairs
  (our 26, ACSIncome 10, Healthcare 4); Healthcare is a regular dataset (own row, bullet, attributes, pairs HC1-HC4,
  running time only because its outputs hold at most 89 tuples). Numbers: `scripts/runtime_numbers.py DIR` reports
  the 40 pairs of the paper; ignore EA*/EC* in the rt/pv results.
* ADVISORS' VERSION (Overleaf v7 zip, synced 2026-11-28 22:40): Section 6 reframed, details in a new appendix section
  (app:exp-details), methods renamed in macros.tex: NonPrivOpt (=BF/OPT), NonPrivPEEQ (=Bone/NonPrivate), BatchPEEQ
  (=sysopt/OptPEEQ), ExhPEEQ (=Btwo/TopTauExhaustive), ExhTopK (=TopKExh), ExhAll (=FullExh); the old macros are aliases,
  and paper_figures.py resolves them for the legends. docs/overleaf_update.zip now holds only the files that differ from v7.
  Open AG comments: abstract results sentence, Figure cases (top-2 of A2 and C1), Table 2 column (mean of per-pair
  ratios), contributions item in the intro.
* TopTau supplementary run merged (2026-11-28 18:20): results_toptau (tt-1..5, 92 jobs, 46 pairs; the paper uses 40).
  TopTauExhaustive over the limit from k = 6 on every pair; k = 5: median 133 s. In Figure 8 (k column) and one clause of
  the runtime paragraph; details in the LaTeX comment. The runtime grid is drawn from results_fig (results_preview +
  the EXH_TOPTAU rows of results_toptau), built by scripts/draw_chapter_figures.sh and not committed.
* rt-12b (user, 2026-11-28 17:05): a new machine runs the 11 jobs of rt-12 that had not started (scripts/shards/rt-12b.jobs;
  e7t EA4 dropped), session session_01U646mc13jRJW1MCb3XoPED, branch ...-rt-12b. rt-12 keeps its four e7t7 jobs (M2, M4, CO1, CO3) and may later run the same 11 jobs:
  when merging the rt run, keep rt-12b's copy of those jobs and drop rt-12's duplicates.
* Reviewer pass decisions (user, 2026-11-28 ~16:30): B.2 only 'few' -> 'fewer' (view sizes in results/view_sizes,
  not in the paper); B.3 not in the paper (results/grouped_baselines: OPT/SingleStage with the grouped pass take
  0.87-0.89 of OptPEEQ's time, so claim no speed advantage over them); B.5 not in the paper (prior work only says
  'averaged over N runs'); DPClustX baseline, the intro and the Fig. 8 method choice left for later; COMPAS bullet kept.
* Figures (user, 2026-11-28 12:05): the tighter layouts of quality, view_stage, attrs and runtime_grid (same content,
  less height), and a Healthcare (Erica) row in the runtime grid.  Redraw ONLY with `scripts/draw_chapter_figures.sh`
  (it sets the env of the paper's figures; RT_RESULTS=<dir> for the running-time data, default results_preview).
  The user rejected aggregated figures (one line over the datasets): keep one curve per dataset.
* Runtime paragraph style (user, 2026-11-28 11:30): bottom lines only, few numbers; no extrapolated times
  (years/hours) -- say "exceeds the 30-minute limit from k = ..." instead.  The detailed preview numbers are kept as
  a LaTeX comment under the paragraph.  When the tt and rt runs arrive, update only the numbers left in the text
  (2%, R^2, the default times, ~8x, ~a third, the first k over the limit) and add \Btwo as "exceeds the limit
  from k = ..." in the sentence on the exhaustive searches.
* Still running (old 5-method runtime, superseded by the rerun above): shards new-3, fix-1..3
  (`scripts/shards_status.sh new|fix`).  Ask the user before stopping or archiving them.
* Overleaf Git: credential for git.overleaf.com saved but refused (probably saved as a bearer token; needs
  username "git" + token as password).  The user pasted a token in the chat: advise revoking it.

## 2026-11-27: refinement-only experiments (user: query refinement is the main use case)
* Later the same day (user: 1 yes, 2 replace, 3 a, 4 replace): refine() now tightens every changed
  condition over all data values and dominating_refinements() checks Erica's minimality; L3, L5, M2,
  M5, T4 (R5) tightened, A1 and T1 replaced (A1's draft Q' dropped a condition; T1's Q satisfied its
  constraint).  A2 is not minimal either (education unchanged and hoursPerWeek >= 40 dominates it):
  user chose (a), keep A2 and change the introduction's wording (not "Erica produced Q2") -- the
  intro lives in the user's Overleaf, so the sentence is given to the user to paste.
* Quality of the 7 pairs: scripts/fix_pairs_quality.sh (results_fix/, appended); runtime: shards
  fix-1..3 (tag pqde-fix7), `scripts/shards_status.sh fix`; their stale rows were dropped from
  results/e4, e5 and e7 runtime CSVs.  Merge later with priority to fix-*.
* Chapter: refinement only (36 pairs, 6 datasets), CQA/contrast commented out (not deleted); case
  studies A2, S1, C1 (CO1); experiments.yaml pairs = 36 refinement pairs (old list commented);
  figures/tables from DS_ORDER = adult, acsincome, tax, compas, law, meps.  Numbers from
  scripts/chapter_numbers.py.  B1 at eps = 1 is e2_b1 rows with value == 1 (the file has one row per eps).
* User decisions: COMPAS with our pairs, MEPS (healthcare), Law Students yes, Erica's Adult pairs no,
  keep Tax.  Contrast (IPUMS) and CQA (Tax-dirty, Hospital) pairs leave the experiments.
* Prior-work pairs checked (Erica repos JinyangLi01/query_refinement, alons9911/Query_refinement;
  Rodeo): COMPAS |Q1| ~100, Healthcare N = 887 (|Q1| 42-178), Erica's Adult 295-1,379 -- too small
  under DP.  Loaders: compas (ProPublica, PII dropped), law (Rodeo; sex 2 = male), meps (HC-181,
  both 2015 panels, 35,427; meps.ahrq.gov allowed in the environment).
* 15 new pairs approved: CO1-CO5 (COMPAS), L1-L5 (Law), M1-M5 (MEPS) in configs/pairs.yaml, from
  scripts/search_refinement_pairs.py (selection by data criteria only; view-stage accuracy reported,
  not used to select).
* Quality on the new pairs: run with --out results_new, appended by scripts/append_pairs.py (e2, e3,
  e6, e8 done; e7a/e7g running locally); rescore_bruteforce.py now merges per pair.
* Runtime: 6 cloud shards new-1..6 (tag pqde-new15), `scripts/shards_status.sh new`:
  new-1 session_01U646mZVd7ZErMCHn9UWHWn, new-2 session_01U646mcHVCxjAemRBgYmV4k,
  new-3 session_01U646mYyVPmimbNYMgLTJ9k, new-4 session_01U646mcocfvcRXhaE2z57iq,
  new-5 session_01U646ma1dAXokDXoQexKbF1, new-6 session_01U646mckYdZacLKVbLrkuNF.
  When done: fetch the branches into results_shards/, `python scripts/merge_shards.py --shard
  'eqbins-*' --shard 'all44-*' --shard 'new-*' e4 e5 e7t e7t7`, redraw.
* Then: experiments.yaml pairs/datasets to the 36 refinement pairs, case studies (A2, S1 + COMPAS),
  chapter update (remove IPUMS-CPS, Tax-dirty, Hospital; new headline numbers).

## 2026-11-26: third reviewer pass of Section 5 (user: apply all 34 comments; N-bar option A)
* experiments.tex rewritten per the review: numbers given their measure, aggregation and source;
  setup moved out of the case studies; 5.3 reordered (comparison, view stage, where the noise
  costs, tau, split, eps, gamma, lambda, |Attrs|, runtime); Runtime stays a paragraph (user).
* N-bar = |D| (option A): the Default setting says the dataset size is treated as public, as under
  the bounded relation of Sec. 3 (subsec:ideal-sensitivity).
* Figures: runtime_grid and attrs show OptPrivExpl instead of the undefined B3.
* scripts/review_numbers.py (resumable) writes results/rescored/review_numbers.csv and
  coverage_tau.csv: coverage of BF and per tau, best HD_gamma of the exact top-tau, output sizes,
  median bin support.  All 44 pairs done; every number of the chapter is filled from them.
  Table 4 per-tau rows average all 44 pairs with tau >= |P| read as all views (ApproxRatio at
  tau = 1000: 0.87, was 0.86 over the pairs with |P| > 1000).  BF's own coverage is 0.15.
* The old "median bin 17 tuples" on Adult does not reproduce (median bin support of the explained
  candidates: Adult 456, ACSIncome ~4,000, Hospital 23); the gamma paragraph no longer ties the
  gain to bin size, since IPUMS (18k) gains less than ACSIncome.

## 2026-11-25 ~02:10 UTC: running time on all 44 pairs merged
Shards all44-* (8 cloud workers, the 22 pairs not timed before) done; results/e4, results/e5 and
results/e7/raw/runtime*.csv now cover all 44 pairs (`merge_shards.py --shard 'eqbins-*' --shard
'all44-*' e4 e5 e7t e7t7`).  The pairs of a dataset ran on up to three machines; the methods of a
pair always on one.  Quality is scored against the one-stage brute force at the default gamma
(results/rescored, scripts/rescore_bruteforce.py).  The abstract is sections/abstract.tex.

## 2026-11-15 ~12:45 UTC: running time on the equal-width bins merged
All eqbins shards done (E4, E7 at k = 5 and 7, E5) and merged into results/e4, results/e5 and
results/e7/raw/runtime*.csv (`python scripts/merge_shards.py --shard 'eqbins-*' e4 e5 e7t e7t7`);
runtime_grid and attrs redrawn (attrs now with B2 at k = 7), Performance numbers updated, the \alon
note on the bins removed.  The whole chapter is now on the equal-width bins.  The old-bin k = 7 run
(results_shards branches ...-e7k7-<name>) finished too and is superseded; it is not merged.
Worker sessions can be archived once the user agrees.

## 2026-11-15 ~03:40 UTC: reviewer pass of Section 5 (user: "review as a reviewer and fix")
* Done and pushed: reviewer comments applied to paper/sections/experiments.tex, number audit applied,
  appendix table paper/sections/attributes_table.tex (generated by `python -m pqde.paper_tables`),
  case-study and quality figures redrawn (`pqde.paper_figures.fig_cases`, `fig_quality`).
* E8 (src/pqde/experiments/e8_review.py, results/e8/, view profile results/e8/view_profile.csv):
  fixed-gamma eps sweep, lambda, competitors (Table tab:competitors, user: report with a coverage
  axis) and tau are in the chapter; no "Sign acc." column (user: no).  Earlier open point, resolved:
  competitors (SingleStage beats the algorithm on F0 on all 44 pairs: 1.67 vs 0.85 of the filtered
  optimum, 1.57 vs 0.89 smoothed, but its views cover 0.52x as much of the outputs; OptAll is an
  artifact of gamma_eval = 0) and the tau results; and whether to add a "Sign acc." column to Table 4.
  Placeholder: \alon{[E8 running] ...} in the References paragraph.
* Reminders for the user: N-bar = |D| is outside Prop. 4.2 as stated (removal of a tuple from D not
  covered); Section 4 still says |P| = 1,052 and points to 5.4 for tau.
* Cloud containers restart every 1-2 h: E4/E7t/E7t7 now resume from their raw CSVs (commit 1bd33e9);
  all runtime workers were told to fetch the three files and relaunch without cleaning.
  E5 (equal bins) moved to a cloud worker: session_01U646maMtoiiod49oi5NoQc, branch ...-eqbins-e5,
  dir results_shards/eqbins-e5-local.  E8 worker: session_01U646maNhv1WNoWUndLCbvN (done).

## Running now: equal-width bins (approved 2026-11-15)
Bins in configs/datasets.yaml (`bins:`); |P| Adult 1144, ACSIncome 1084, Tax 2106, Tax-dirty 2300,
Hospital 502, IPUMS 1124.  User: draft the chapter now with case studies + accuracy on the new bins
and the running time measured on the old (quantile) bins, stated in the text; update later.
* Local: `rebin-local` (E1, cases, E2, E3, E6, E7a, E7g) -> merge with
  `python scripts/merge_shards.py --shard rebin-local e1 e2 e3 e6 cases e7a e7g`; then
  `scripts/after_rebin_e5.sh` runs `eqbins-e5-local` (E5); then rerun scripts/attr_precision_chance.py.
* Cloud (tag pqde-eqbins), check with `scripts/shards_status.sh eqbins-e4` / `eqbins-e7`:
  eqbins-e4-acs session_01U646maVpJNHCSbrJKT49E7, -ipums session_01U646mc7pXtzv8j1tgVp3CB,
  -tax session_01U646mbfQHgeiV8dBqKrPut, -taxdirty session_01U646mbmZdLL5USTwe5VmrD,
  -adult session_01U646mbrneQVwXJbDu9Zyep, -hospital session_01U646mZukSAysns7c5R6c15;
  eqbins-e7-acs session_01U646maZtsX9u6FYPhN7bVS, -ipums session_01U646mZMQWz99MJN9mR7Dx6,
  -tax session_01U646md5nGZtisbQepW6zZ8, -taxdirty session_01U646mbrTZQTJNa9MvuNtTa,
  -adult session_01U646mZehZsGGhrhEdvcFmJ, -hospital session_01U646maTaci4DvpodofDRej.
* The old-bin k=7 run (e7k7-*) keeps running (user: do not stop it).
* When all done: merge running time from the eqbins shards (`--shard 'eqbins-*'`), redraw, update
  the chapter so everything is on the new bins.

## Running now: E7 at k = 7 (started 2026-11-15 ~01:05 IST)
Running time against |Attrs| at k = 7 (tau = 21) on all 22 runtime pairs, same rules (10 runs,
30-min limit, 3 runs on timeout), to show B2 crossing the limit (expected at 11 attributes on Adult
and ACSIncome).  6 cloud sessions, branch `...-e7k7-<name>`, dir `results_shards/e7k7-<name>`,
check with `scripts/shards_status.sh e7k7`:
acs session_01U646magbT82u5c5AmUY89f (~11 h), ipums session_01U646mbTRhyP3Ax7ttttXVi,
tax session_01U646mbUyEcKxcAQFxmHpRM, taxdirty session_01U646mbScqieXtGXLWG7STj,
adult session_01U646mabfHFHHxRNd8HHb5M (~10 h), hospital session_01U646magz2ErFugt8fjmtMU.
When done: fetch the 6 branches into results_shards/, `python scripts/merge_shards.py e7t7`
(-> results/e7/raw/runtime_k7.csv), add k = 7 to the attrs figure, update the paragraph on
exhaustive search in the chapter, compile, commit; ask the user before archiving the sessions.

## E7, |Attrs|: complete (2026-11-06)
Merged into results/e7 (runtime 22 pairs, accuracy 44 pairs); figure paper/figures/exp/attrs.pdf;
chapter: paragraph "What the exhaustive search depends on" (Scalability) and subsection "The Number
of Attributes" (Quality).  Worker sessions (archived 2026-11-14):
acs session_01U646masakNHqcuvtD3XmYL, ipums session_01U646mZwW6yoEUvYuc4qmiY,
tax session_01U646mcYcXjShf6JNguuRjw, taxdirty session_01U646maG8J3kBq2VU5mYXJu,
adult session_01U646mYrPFcKGomH1cjVWKW, hospital session_01U646mbyH5CbdQRy8NNV1QP.
E7g (gamma fixed at its default) done: curves change by <= 0.04, so gamma is not the cause; the effect
is which attributes are added (HD sums over bins: wide attributes with large bins -- ACS POBP/ST --
raise accuracy; nativeCountry on Adult, many tiny bins, widens the smoothing gap). Open: cap wide
attributes or normalise HD by the number of bins (TODO in chapter).

## Re-run under paper v21: complete (2026-11-02)
Constants gamma_R = N/100, Delta_Use = 4/N; 10 runs per pair; time limit 30 min (3 runs per timed-out
point); dense sweeps; 22 runtime pairs; eps up to 20; E1 with 10 releases.
* Raw outputs per shard in `results_shards/` (local: E1, E2, E3, E6, cases, E5; one E4 shard per
  dataset, each run in its own cloud session); `scripts/merge_shards.py` assembled `results/`.
* Chapter updated (`paper/sections/experiments.tex`, figures `paper/figures/exp/`, Table 3 generated).
* Worker sessions (archived 2026-11-14):
  acs session_01U646mbkQvS45WsTNyuCADG, ipums session_01U646mYnRNxbxCHf39gWQDL,
  tax session_01U646maADqDsytAW6NFEGAW, taxdirty session_01U646mYqG3EeSV2N3cSiiue,
  adult session_01U646mYoRALdiAgsPZcxVDk, hospital session_01U646mbkoEZuZ7sF2YatrzP.

## Open points
* Chapter fixes applied 2026-11-14 (user approved): "Ratio vs B2/B3", B1 vs B3 differ only in gamma,
  F(B1)/F(B3) column (cost of smoothing), "optimum over the exact top-tau views", "Smoothing moves the
  target", Jaccard dropped (= p/(2-p)), attribute precision kept with its chance level
  (results/e2/attr_precision_chance.csv, scripts/attr_precision_chance.py).
* ACSIncome: ratio vs B2/B3 > 1 at large gamma -> views outside the exact top-tau (TODO in chapter).
* Wide attributes dominate HD (TODO in chapter).
* Absolute times differ between machines (up to 1.7x, Tax); compare methods within a machine only.
* The 12 worker sessions were archived on 2026-11-14 (user agreed); their results are in results_shards/.

## Decisions already taken by the user
* All experiments on the original route; optimisations only as OPT_PRIV_EXPL (O1 + O3).
* Derived constants (tau, gamma) follow their rules when k, eps or tau vary.
* Contrast pairs = DPXPlain's IPUMS questions, group attributes excluded.
* Erica pairs: Q' = Erica's own refinement that best tells the story; 44 pairs kept fixed.
* Tax CQA: Ni et al. 2024 rules without area_code->state (option b).
* Cite the source of every pair (Table 3 = paper/sections/pairs_table.tex, generated).
* Re-run: whole experiments in parallel, never a single timed run.

* 2026-11-29: Healthcare out of the experiments (user, after the meeting with the advisors): 6 datasets, 36 pairs
  (26 ours + 10 ACSIncome of Erica). Table 1 row, pairs/attributes tables, appendix text and the runtime-grid row
  removed (commented out); runtime numbers recomputed on the 36 pairs (scripts/runtime_numbers.py).
* 2026-11-29: Figure 7 (running time) shows Adult, ACSIncome and COMPAS (user's choice); the full grid of the six
  datasets is Figure 9 in Appendix C (runtime_grid_all.pdf), and the text says the other three show the same trends.
* 2026-11-29: Figures 4, 5 and 6 split into subfigures by rows (cases_top2_{a2,co1}, quality_{eps,gamma},
  attrs_{time,quality}; paper_figures._save_rows); references point to the subfigures (4a, 5a, 5b, 6a, 6b).
* 2026-11-29: no \added in captions (user): removed from every caption of the chapter, the appendix and Table 5.
* 2026-11-29: Figure 4 shows two of the five explanations of release 1 of all three case studies (subfigures a A2,
  b S1, c C1; S1: occupation and education, the user accepted the recommendation); the caption says the appendix
  (full version) has all five; each case-study paragraph cites its subfigure.
* 2026-11-29: case studies numbered 1 in their datasets (internal A2 = paper A1, internal A1 = paper A2;
  paper_tables._case_first); Table 2 (tab:cases) lists the queries and constraints of A1, S1 and C1 compactly; the A1
  paragraph cites Example 1.1, S1 and C1 say which query became which and why. Without the advisors' comments the
  conference version keeps 12 pages of body (references from p. 13, about 5 lines free on p. 12).
* 2026-11-29: parameter table (tab:params) replaced by Figure fig:params: (a) ApproxRatio and coverage against tau
  on two y axes, (b) distinct attributes against lambda (paper_figures.fig_params); the split and the flat
  ApproxRatio in lambda are kept as numbers in the text.
* 2026-11-30: paper/ synced with Overleaf v16 (PDF v34): old section versions, drafts, previews, main.pdf and the PNG
  copies of the figures removed (main.pdf and paper/figures/exp/*.png are git-ignored).
* 2026-11-30: template checked against the official VLDB-Template (github.com/vldbproceedings/VLDB-Template, linked
  from the PVLDB Vol. 20 formatting page): pvldb.sty and ACM-Reference-Format.bst identical, main.tex VLDB blocks
  as in the template; acmart.cls replaced by the pinned v2.19 (was v1.70) and the compatibility shim removed from
  main.tex. Same page breaks from p. 4 on (p. 1 holds about three more lines), 27 pages in the full version, no
  errors; the conference version still has 13 pages of body, as with v1.70.
* 2026-11-30: Figure 2 (fig:candidates) keeps its single PDF with the panels (a) and (b); two empty subfigures with
  \phantomsubcaption give the labels fig:candidates-a/-b, and Example 1.1 and the example in Section 3 cite
  Figures 2a and 2b instead of "panel a/b". Same figure and page count; about one line of text moves from p. 2 to p. 3.
* 2026-11-30: skill paper-write-review (.claude/skills/paper-write-review, packaged as docs/paper-write-review.skill):
  writing and reviewing the paper, distilled from this project's corrections, the advisors' comments and how each was
  resolved; includes scripts/paper_lint.py (references, float order, change markup, open comments, style leads, page budget).
* 2026-11-30: quality tables (Table 3 tab:quality and Table 6 tab:quality-all) coloured by value on [0,1] (the advisor's
  choice) instead of relative to PEEQ, and green replaces blue (red - grey - green, src/pqde/table_colors.py); PEEQ stays
  in bold; captions and colour bars updated. Coverage (0.01-0.45) is red throughout on this scale.
* 2026-11-30: table cells are coloured by the value as printed (two decimals), so equal printed values get identical
  colours (before, the unrounded value was used and 14 printed values of Table 3 had two slightly different shades).
  Verified: Table 3 77/77 and Table 6 217/217 coloured cells match the colour of their printed value. Open: the user
  finds 0.45/0.49 too neutral (by design of a scale with grey at 0.5); options A (linear) and B (steeper near 0.5) in
  docs/table3_scale_options.png.
* 2026-11-30: the user chose scale A (linear, grey at 0.5) for the quality tables; no change needed.
* 2026-11-30: CONTRASTS INTO THE BODY (user): contrast experiments on all datasets, plus IPUMS-CPS as a seventh dataset
  with both use cases. Approved: 24 contrasts on the six datasets (configs/pairs.yaml XA1-5, XS1-5, XT1-3, XC1-4, XL1-3,
  XM1-4), DPXPlain's 17 IPUMS-CPS contrasts (I1-I17), 4-5 IPUMS-CPS refinements from our search (IR*, pending), the
  tight calibration of Prop. 5.1 for disjoint outputs (Delta_Use = 2/N~, release L1 = 1; set from the pair's kind in
  pairs.py; tests), the full suite with 10 runs per point, 30 machines. Writing and the case study: later (user).
  Running time: configs/experiments_contrast.yaml times only what the figures draw (grid methods + EXH_TOPTAU in the
  same runs, sweeps k/data_fraction/view_fraction/tau, exhaustive methods in the k sweep only, PEEQ+ExhTopK at k=7),
  one job per point (pqde run --values; scripts/run_shard.sh 4th field), planned by scripts/plan_contrast_shards.py:
  22 timing shards ct-1..22 (~7 h each) and 5 quality shards cq-1..5. Tax XT2/XT3: views on the exemption attributes
  are near-copies of the groups (the generator derives the exemptions from MaritalStatus and HasChild) - flagged.
* 2026-11-30 08:56 UTC: 27 cloud sessions started from 091bd04 (tags pqde-ct, pqde-cq; branches
  claude/git-repo-experiments-f0705v-ct-<n> / -cq-<n>; `scripts/shards_status.sh ct|cq`). ct-1 session_01U646mYjt5ZAR5FVYkMYuFe,
  ct-2 ..mb2XFgNgTefdRVJVb2, ct-3 ..mcFtDLF6RxYqXP81Qy, ct-4 ..mZw8XzdmAWZYCjz538, ct-5 ..mcHq36TQHKyoMSCpwr,
  ct-6 ..maTCoJG5U5sLY2EKzS, ct-7 ..mZ5ERXGxjMdBC8syu9, ct-8 ..mbrM7GbzLFNMqKBbVQ, ct-9 ..mZsXzYX9LcZVTwx2aE,
  ct-10 ..md1y5EPnbvgxNpa7We, ct-11 ..maEmSHKQuqDpcuBJPR, ct-12 ..mbb7KxYr75AnrUsvtJ, ct-13 ..mZX8eR32QSJmn95GGZ,
  ct-14 ..mbfKKux5CCvZpHRUBm, ct-15 ..mbNscnBAm8uYw9bxfr, ct-16 ..mc78MLa7Bat9ZpJWBP, ct-17 ..mbWGNPd2dbk9zNwDfJ,
  ct-18 ..ma6vtZAU5G7Un4v8Em, ct-19 ..mbsgiuRwqyLsCJehBe, ct-20 ..mc89NzTx725KWbATFd, ct-21 ..mdERvG3SQRJFsgkNJW,
  ct-22 ..mbs13JMFmXhHiU3qLd, cq-1 ..mZfwjb4dJEjqqkFVfV, cq-2 ..mZZPaXLH4CtniSDP1s, cq-3 ..mZ8KiKVFpuUrcuYAc1,
  cq-4 ..maCBuoFimxg2WHpXTQ, cq-5 ..mcjTQKnroLr5dPacHD (prefix session_01U646). Three more for the IPUMS-CPS
  refinements once the search is approved.
* 2026-11-30: Tax XT1-XT3 stay as they are (user: option a; no special mention in the paper, they serve the experiments only).
* 2026-11-30: IPUMS-CPS refinements IR1-IR5 approved (configs/pairs.yaml): running time on 3 cloud shards irt-1..3,
  quality (irq-1) on the main session machine (quality is not timed, so it needs no machine of its own).
* 2026-11-30 09:02 UTC: irt-1 session_01U646maajyEabirc6VsVtCa, irt-2 ..mcCstJf7Z8aa7EPhqW, irt-3 ..maaBFDGnsXhGhShKsf
  (branches ...-irt-<n>, `scripts/shards_status.sh irt` once added); irq-1 runs locally (2 at a time) into
  results_shards/irq-1/ (log in the scratchpad). 30 cloud machines in all.
* 2026-11-30: ALPHA SWEEP (user: 1c, 2a, 3 yes; AG's open comment in model.tex): E8 part "alpha" (src/pqde/experiments/
  e8_review.py), alpha in {0.001, 0.003, 0.01, 0.03, 0.1, 1}, 40 runs of PEEQ and NonPrivPEEQ per alpha on all 82 pairs
  (36 refinement + 41 contrasts + IR1-5), with the mean Rep (at alpha and at the default) and Cov of the explained
  views; rescored by scripts/rescore_bruteforce.py (e8_alpha). configs/experiments_alpha.yaml, shard alpha-1, local.
* 2026-11-30 11:31 UTC: the main session's container restarted (data/raw, the pip install and the scratchpad were lost);
  re-installed, re-downloaded the seven datasets and relaunched irq-1 and alpha-1 (finished jobs kept; logs now in
  results_shards/<name>/shard.log). After a restart: `pip install -e ".[test]"`, `python3 -m pqde data adult acsincome
  tax compas law meps ipums`, delete a spurious DONE, relaunch with the same CONFIG.
* 2026-11-30 11:40 UTC: NO IPUMS-CPS DATASET (user): DPXPlain's questions are posed on ACSIncome instead (both are US
  Census Bureau household microdata; write it that way, not as "the same dataset"). XS1-XS5 mirror I1, I8, I6, I16,
  I12; XS6-XS15 add I2-I5, I7, I9, I13-I15, I17; I10/I11 (citizenship) have no ACSIncome attribute. IR1-IR5 dropped:
  irt-1..3 archived; the I1-I17 jobs inside ct-1..22 run to the end but are not used. cq-1..5 archived (finished).
  New shards cst-1..8 (running time, cloud) and csq-1 (quality, local) for XS6-XS15; alpha-1 restarted without IPUMS, with XS6-XS15
  (70 pairs: 36 refinement + 34 contrasts).
* 2026-11-30 12:04 UTC: cst-1 session_01U646maVoojwwxFjJVf8HKH, cst-2 ..mZsmdWAZHSCkZG2tYQ, cst-3 ..mcdbBKAHox8WwaofBC,
  cst-4 ..mb1L5DnvRcn2KrwHMw, cst-5 ..mbY9jCKuvWyYG8KabY, cst-6 ..mcfdU8NrUmZNswCRiC, cst-7 ..mYpjnNvkVKuMibCyfM,
  cst-8 ..mdFG32DhgyRXBLEgJ9 (`scripts/shards_status.sh cst`). Local: alpha-1 (70 pairs) and csq-1, 2 jobs each.
  Cloud machines now: ct-1..22 + cst-1..8 = 30.
* 2026-11-30: contrast case study SX1 (user; DPXPlain's default question, men against women, on ACSIncome): paper IDs of
  contrasts are dataset letter + X + number (XS1 = SX1, XA1 = AX1; paper_tables.display_ids); Figure 4d shows its
  occupation and hours explanations (CASES_TOP2), Figure 12 (appendix) a fourth row; Table 2 row; paragraph in 6.2;
  e1 results copied from shard cq-3 into results/e1/XS1. Body of the conference version about 9 lines longer.
  The container restart also removed TeX Live: reinstall with apt (latexmk texlive-latex-extra texlive-fonts-extra
  texlive-science texlive-publishers texlive-bibtex-extra).
* 2026-11-30: synced with Overleaf v18 (PDF v36): the advisors' edits taken (main.tex \balance; solution.tex: the
  paragraph "Scope of the guarantee" (threat model, eps_ref + eps); extension.tex: Section 5 is now a subsection
  "Extension: Contrasts Between Groups", CQA removed; conclusion rewritten; experiments.tex: "Baselines and variations",
  "For runtime, we also compare against"; bibliography: howpublished dropped). v18 did not contain the SX1 step (its
  figures were uploaded to figures/ instead of figures/exp/); SX1 re-applied on top of v18. Open: four references to
  the removed CQA material are broken in v18 (model.tex:23, related.tex:34, appendix proof of prop:cqa-sensitivity,
  appendix "Consistent Query Answering: Details").
- 2026-11-30: colon sweep (user: a colon only where really needed) applied without change markup, 27 places
  (docs/reviews/colon_sweep_2026-11-30.md). Synced with Overleaf zip v19 / PDF v37: every .tex file is identical to
  the repository, the PDF text is identical to our build, and figures/exp matches. Leftovers in Overleaf only, unused:
  figures/cases.pdf and figures/cases_top2_{a1,co1,s1,sx1}.pdf (copies at the wrong level),
  figures/exp/cases_top2_a2.pdf, "attrs (1).pdf", quality.pdf.
- 2026-11-30: appendix case-study figure (Figure 12) split into one subfigure per row (user), like Figure 4:
  fig_cases also saves cases_{a1,s1,co1,sx1}.pdf (row_parts); cases.pdf itself unchanged (pixel-identical);
  labels fig:cases-all-{a1,s1,co1,sx1}; the old block is commented out.
- 2026-11-30: OPEN (user: decide later): SX1 releases hold three occupation explanations each (HD_gamma 11.7, 10.6,
  10.5 against 2.5 for hours; 25 occupation bins against 6; the third copy at weight 1/4 still beats hours). Options
  given: explain it in half a sentence in the SX1 paragraph (recommended), a smaller lambda for this case study, or
  normalise HD_gamma by the number of bins. Paper unchanged for now.
- 2026-11-30: release counts ("6/10") removed from the case-study panels (user): fig_cases_compact badges=False;
  Figures 4 and 12 regenerated (same sizes), the caption sentence about them removed; the text already states the
  counts where they matter (A1, S1, C1, SX1 paragraphs). Skill reference figures-tables.md updated.
- 2026-11-30: AGGREGATE FRAMING (user/advisors: a DP paper must present aggregate queries; we "peel" the aggregate
  but the setting stays aggregate). Decided: S1 computes AVG(PINCP) ($70,390 -> $81,350), C1 AVG(decile_score)
  (6.89 -> 5.49); A1 AVG(income) (59.5% -> 57.3%), SX1 AVG(PINCP). Done: case-study paragraphs and Table 2 (columns
  Aggregate / Selection predicate of Q1 / of Q2 / Constraint). Open: aggregates for every pair of the appendix pairs
  table (user: add them there too), the term "output" for sigma_phi(D) (user asked for an explanation), and the
  sweep of the rest of the paper (abstract, intro, preliminaries, model, extension, conclusion).
- 2026-11-30: aggregate framing applied (user: "output" kept with a sharper definition; aggregates in the pairs
  table, one per dataset, as for the contrasts: Adult AVG(income), ACSIncome AVG(PINCP), Tax AVG(Rate), COMPAS
  AVG(decile_score), Law AVG(first_pf), MEPS AVG(UTILIZATION)). Preliminaries define aggregate queries, the
  selection predicate, the result and the output (the population the aggregate is computed over); abstract and
  introduction speak of the population an aggregate query aggregates over; model, extension (Prop. 5.1 wording),
  conclusion, setup and appendix (pairs construction, contrast details) follow. Pairs table: headers "Selection
  predicate of Q1/Q2", aggregate in each dataset row, and "A1 is the running example" (was A2, wrong). Abstract
  220 -> 226 words.
- 2026-11-30: synced with Overleaf zip v20 / PDF v38: every .tex file identical, the PDF text identical to our build,
  every figure the paper uses identical. Unused leftovers in Overleaf as before, plus the combined cases.pdf and
  cases_top2.pdf there still carry the release counts (not used by the paper).
- 2026-11-30: CQA removed from the paper entirely (user): appendix B.4 (Consistent Query Answering: Details) and the
  proof of prop:cqa-sensitivity (old A.9) commented out; model.tex and related.tex sentences on it commented out; the
  contributions bullet now names only the contrast extension; the conclusion's future work drops "consistent query
  answers". No undefined references remain; full version 27 -> 26 pages, conference version 15.
- 2026-11-30: synced with Overleaf zip v21 (after the CQA removal): every .tex file and every used figure identical; the same unused leftovers in Overleaf.
- 2026-11-30: reference audit (user): no undefined or multiply defined labels or citations in either version, no "??"
  in the PDFs; the word before every \ref matches the type of its target; every Section/Appendix reference points to
  a section with the content the sentence claims; all hard-coded algorithm line numbers (Lines 1, 3-9 of the two
  algorithms) still match after Algorithm 2 gained a line; no CQA mention, citation or bibliography entry remains
  (the CQA blocks are comments). Fixed: appendix B.3 "Other questions" wrote the queries as selections
  (Q1 = sigma...), now the pair of queries whose outputs are sigma...(D).
- 2026-11-30: bibliography audit (user): no key defined twice and no paper under two keys (titles, DOIs, first author + year compared over all 85 entries, 72 cited). Look-alikes are different papers: LMSJ23 (PVLDB 17(2) research paper) vs ERICA (PVLDB 16(12) demo), CSSM24 (PACMMOD 2024) vs CampbellSM24 (Rodeo demo, PVLDB 17(12)). No change.
- 2026-11-30: runtime methods (user): the Baselines paragraph no longer points to the appendix for them; the appendix
  paragraph "Methods for running time." is commented out (it repeated Section 5.1), and its timing protocol (what is
  timed, sequential methods on one machine with four jobs, the 30-minute rule and ExhAll's early check) stays as a
  short "Timing protocol." paragraph, which the setup's "(Appendix C gives the timing protocol)" points to.
- 2026-11-30 15:10 UTC: local alpha-1 (70/70) and csq-1 (60/60) done; cq-1..5 fetched into results_shards/.
  Contrast quality merged without IPUMS (I1-I17) by scripts/merge_contrast_quality.py into results_contrast/
  (34 pairs: AX1-5, SX1-15, TX1-3, CX1-4, LX1-3, MX1-4); alpha sweep merged into results_alpha/
  (scripts/merge_shards.py --shard alpha-1 --out results_alpha e8). Both rescoring with RESCORE_BASE=<dir>
  scripts/rescore_bruteforce.py in the background. cst-3 session found disconnected (no push since 14:03; its
  in-session wakeup could not fire), woken by a message at 15:12 UTC. ct: 12 shards still running, nearly done.
- 2026-11-30 15:12 UTC: cst-3 replied: its container had restarted (uptime 0 at 15:11), 3/77 jobs done, relaunched at 15:12 without cleaning, partial results pushed (5da4b8d); its checkpoints now use server-side send_later ticks every 30 min. The jobs it was running restarted from scratch, so cst-3 finishes about an hour later than the other cst shards.
- 2026-11-30 15:45 UTC: contrast quality and alpha sweep analysed (docs/reviews/contrast_alpha_analysis_2026-11-30.md).
  Contrasts at the defaults: PEEQ 0.73 of NonPrivOpt (refinements 0.62), cost of privacy 0.91, coverage 0.33 vs 0.18.
  Alpha: flat for 0.001-0.03, the default 0.01 is safe. OPEN (user): proxies of the grouping attribute explain
  TX2, TX3 (Tax exemptions derived from MaritalStatus / HasChild), AX3, SX3, SX6, SX7 (marital status and
  relationship); options (a) exclude declared proxies and rerun those pairs, (b) drop them, (c) keep and say so.
- 2026-11-30 15:47 UTC: cst-3 restarted again (~15:43); cst-4 stalled at 3 jobs since 14:37. Diagnosis: both went idle with server-side ticks only, and an idle session's container appears to be reclaimed, killing the nohup runner; the healthy shards keep a harness-tracked background wait running and relaunch it on each notification (e.g. ct-8). Both told to adopt that pattern and to relaunch.
- 2026-11-30 15:45 UTC: cst-3 and cst-4 confirmed: tracked background wait/checkpoint loop running (relaunched on each notification), server-side ticks as fallback, runners alive (cst-3 relaunched 15:44, cst-4 up since ~15:10). cst-4's container had restarted at ~14:36 and ~15:10 while idle; both at 3/77 jobs.
- 2026-11-30 15:57 UTC: REBALANCE (user): the 144 unfinished jobs of cst-3 and cst-4 (89 slot-hours by the measured
  durations of the finished contrast jobs; e4 k-sweep jobs take 1.5 h at k = 3, 3 h at k = 6, 4.8 h at k = 8) split
  over cst-3, cst-4 and six new shards cst-9..cst-14, about 4.7 h each (bounded by the longest single job); cst-3 and
  cst-4 told to stop, fetch their new lists and relaunch. New sessions: cst-9 session_01U646mbMxJnGDfwD9Lz8rjF,
  cst-10 ..mauYaC22M4TEVeTHeC, cst-11 ..mcv3sreX91KaYU5MET, cst-12 ..maNKcQfJwqqCWhtEHE, cst-13 ..mYjF8qCMDqPkenyRL8,
  cst-14 ..mYVJ155rnoomW6i6FQ (their prompt requires a harness-tracked background wait at all times). Cloud
  machines now: 36. Expected end of cst about 21:00 UTC; ct-8, ct-9 about 18:00-19:00 UTC.
- 2026-11-30: DECIDED (user): option (a) for proxies of the grouping attribute: exclude, besides A_gb, the attributes
  that the schema declares as determined by it or determining it; rerun the quality of the affected contrast pairs.
- 2026-11-30 16:00 UTC: proxies excluded (option a): configs/datasets.yaml group_proxies (adult: gender/maritalStatus <->
  relationship; acsincome: MAR <-> RELP; tax: MaritalStatus -> SingleExemp/MarriedExemp, HasChild -> ChildExemp),
  applied in pqde.pairs with the grouping attribute; tests pass. 10 contrast pairs change: AX1, AX3, SX3, SX6-SX10, TX2,
  TX3 (SX1, the case study, does not). Local reruns: cpx-1 (quality, 60 jobs, 3 at a time) and apx-1 (alpha, 10 pairs).
  scripts/merge_contrast_quality.py now lets a later shard override a pair (cpx-1 over cq/csq; apx-1 over alpha-1 with
  --out results_alpha --shards alpha-1 apx-1 --exps e8). Running time of these 10 pairs is kept from the old setting
  (one or two attributes more); to note or rerun.
- 2026-11-30 15:57 UTC: cst-3 and cst-4 relaunched on their rebalanced 16-job lists (jobs file from 98a16ae; code unchanged, so the proxies are included as in every other runtime run); cst-9..cst-14 cloned before the proxy commit (cst-9 launched 15:57:40), same setting.
- 2026-11-30 16:20 UTC check-in: ct: 6 shards left (ct-8 76/107, ct-9 102/105, others 1 job each); cst-1..8 pushing, cst-9..14 started 15:57; rescoring after the proxy reruns in progress.
- 2026-11-30 16:35 UTC: contrast results after the proxy reruns: PEEQ 0.71 of NonPrivOpt (was 0.73), cost of privacy 0.90,
  coverage 0.32 vs 0.15; TX2/TX3 fall from 0.98/0.97 to 0.50/0.45 (Tax contrasts 0.47), SX6 rises 0.42 -> 0.66; alpha
  flat at 0.71 for the contrasts. docs/reviews/contrast_alpha_analysis_2026-11-30.md section 6.
- 2026-11-30 16:45 UTC: cst-4 DONE (16 rebalanced jobs + 3 old; d74b781). Fast because its long jobs resumed the runs recorded before the restarts (each timed-out run is a complete 1800 s run). Its directory also holds partial outputs of jobs that the rebalance moved elsewhere (e4-XS13-k-v10, e4-XS15-k-v10, e7t7-XS13-v10; no done marker): the runtime merge must take only job directories with a done marker.
- 2026-11-30 17:02 UTC: cst-3 DONE (16 rebalanced + 3 old jobs; c283848f), also fast thanks to the runs recorded before its restarts. Remaining: ct (6 shards), cst-1/2/5-8, cst-9..14.
- 2026-11-30 17:27 UTC check-in: ct-9 and ct-15 have 1 job left, all other ct done; cst-3/4/7/13/14 done; cst-9..12 have only their longest jobs left (e4 k = 10 at 1 of 3 timeout runs, e7t7 |Attrs| = 10), so about 20:30 UTC; cst-1/2/5/6/8 at 24-38 of ~73 jobs. All shards pushed within the hour.
- 2026-11-30 17:55 UTC: alpha sweep final summary (section 7 of docs/reviews/contrast_alpha_analysis_2026-11-30.md): flat for contrasts; refinements within 0.04 of the default, all on ACSIncome.
- 2026-11-30: alpha sweep in the paper (user): appendix C paragraph 'Smoothing of representativeness' with Figure fig:alpha (subfigures alpha_ratio/alpha_rep/alpha_cov, pqde.paper_figures.fig_alpha, all 70 pairs pooled by dataset, default shaded), and two sentences in Section 5.3 ('The smoothing of representativeness hardly matters...') pointing to it. The appendix names the 34 contrasts, which the experiments do not yet describe (contrast shift pending).
- 2026-11-30 18:30 UTC: ALL RUNS DONE (ct-1..22, cst-1..14). Contrast running time merged into results_contrast_runtime/ (scripts/merge_contrast_runtime.py; 2,002 jobs, none missing) and checked (section 8 of docs/reviews/contrast_alpha_analysis_2026-11-30.md): same picture as the refinements.
- 2026-11-30: synced with Overleaf v22 / PDF v39 (user's edits in abstract, introduction, preliminaries, model, experiments, appendix; Figure 7 caption 'added one at a time in ten random orders'); the alpha additions (two sentences in 5.3, appendix paragraph and Figure fig:alpha), which v22 did not contain, re-applied on top of v22.
- 2026-11-30: ALL RESULTS MERGED (user: a new directory, results/ untouched) into results_all/ by
  scripts/merge_all_results.py: every raw and rescored CSV of both use cases with a column kind (refinement |
  contrast): 36 refinements (quality and rescoring from results/; running time from results_full/ plus the ExhPEEQ rows
  of results_toptau/, the sources of the paper's runtime figures and numbers), 34 contrasts (results_contrast/,
  results_contrast_runtime/), the alpha sweep on all 70 pairs; E1 reports of 58 pairs. Not run for the contrasts:
  E7 with a fixed gamma (e7/raw/trials_fixed_gamma.csv, rescored/e7g.csv). results_all/README.md lists the files.
- 2026-11-30: the 36 cloud sessions of the contrast runs (ct-1..22, cst-1..14) archived (user). Their results are on the shard branches and merged; what they had uncommitted was only the shard console logs.
- 2026-11-30: the older finished worker sessions archived as well (user): 67 sessions of the earlier runs (rt-1..12, rt-12b, pv-1..12, pv-8b, tt-1..5, fix-1..3, new-1..6, all44-*, eqbins-*, e7k7-*, e8-review). All had pushed their results to their shard branches; the branches stay on GitHub. No worker session of this project is active any more.
- 2026-11-30: PAPER ON ALL 70 PAIRS (user: pooled per dataset, Table 3 with summary rows for the 36 refinements, the 34
  contrasts and all 70; numbers plus short sentences; running time pooled; no split by kind in the epsilon figure,
  a sentence on small outputs instead, docs/reviews/eps_kind_analysis_2026-11-30.md). Figures redrawn from
  results_all (scripts/draw_chapter_figures.sh now defaults to it; the attribute figure stops at the |Attrs| that
  every pair of a dataset reaches, since the contrasts have one or two attributes fewer). Table 3 and the appendix
  every-method table from QA_BASE=results_all scripts/quality_all_methods.py (the refinement row reproduces the
  previous Table 3 exactly); the contrast view profile computed (results_contrast/e8/view_profile.csv). Appendix:
  Table tab:pairs-contrasts and a paragraph on how the contrasts were built and which attributes are excluded.
  Headline numbers: cost of privacy 0.89, PEEQ 0.67 and NonPrivPEEQ 0.75 of NonPrivOpt, coverage 0.25 against 0.12,
  attribute@k 0.75 (Random 0.36), BatchPEEQ about 7x faster, PEEQ within 1% of NonPrivPEEQ in time.
  Abstract, introduction and conclusion updated (89%, 36 refinements and 34 contrasts). Body still runs onto page 13
  (it did before); the additions take about a third of a column more. Numbers: docs/reviews/*_all70.txt.
  Next: the user uploads the current Overleaf version (the advisor is editing abstract and intro), and the changes
  are merged file by file onto it (three-way, base = the version before this step) for docs/overleaf_update.
- 2026-11-30: merged onto Overleaf v23 / PDF v40 (the advisor is editing the abstract and introduction). Three-way merge,
  base = 138037fa3: introduction and appendix clean; abstract results sentence conflicted, resolved with the
  advisor's wording, the 70-pair numbers and "more than doubles" (user; 0.25 against 0.11 for SingleStage).
  docs/overleaf_update (19 files: abstract, introduction, appendix, experiments, conclusion, pairs_table,
  quality_all_table and 12 figures) applied onto v23 compiles (28 pages). Overleaf's own cases.pdf and
  cases_top2.pdf (unused) left out. Flagged to the user: the advisor's "the two population" in the abstract.
- 2026-11-30: appendix 'Query pairs' rewritten as one paragraph on both kinds (user: it read as refinements with contrasts appended); docs/overleaf_update = appendix.tex only.
- 2026-11-30: old text of the appendix 'Query pairs' paragraph removed from the comments (user); the Healthcare comment kept.
- 2026-11-30: synced with Overleaf v24 / PDF v41 (user uploaded figures, tables and appendix; small edits in appendix and introduction). Introduction merged three-way (base v23) with my results bullet; docs/overleaf_update = abstract, introduction, experiments, conclusion, tested on v24 (28 pages). v24 has two consecutive contrast bullets in the introduction (asked the user).
- 2026-11-30: docs/overleaf_update = experiments.tex and conclusion.tex only (user: abstract and introduction at the end); tested on v24.
- 2026-11-30: experiments.tex without the commented copies of the replaced sentences (user: messy, cannot compare versions); 21 comment lines removed, the comments of v24 unchanged.
- 2026-11-30: synced with Overleaf v25 / PDF v42 (user's edits in experiments, conclusion, solution; old intro bullet commented out by the user). v25 compiles (28 pages, no undefined references, same overfull boxes). Repo = v25 plus three replacements given to the user as sentence swaps: abstract results sentence, intro results bullet, and the typo '$2.3$,GHz'.
- 2026-11-30: audit of Overleaf v26 / PDF v43: all numbers match the full experiments; found the duplicated 'Scope of the guarantee' paragraph in solution.tex (docs/reviews/audit_v26_2026-11-30.md). Repo synced with v26.
- 2026-11-30: representativeness (Rep_{N/100}) of the explained views of every method on 70 pairs, in results_all/rescored/quality_all.csv (other columns unchanged): PEEQ 0.91, NonPrivPEEQ 0.90, NonPrivOpt 0.84, SingleStage 0.83, Random 0.71; PEEQ above NonPrivOpt on 61 of 70 pairs; largest gaps on ACSIncome (0.90 vs 0.78) and Tax (0.92 vs 0.83). Not in the paper yet (user to decide).
- 2026-11-30: case-study figures with occupation names instead of codes (BIN_SHORT); captions of Figure 4 and Figure 13 without the code list and without the repeated pointer to the appendix. docs/overleaf_update = the 8 case figures.
- 2026-11-30: synced with Overleaf v27 / PDF v45 (user's edits in experiments, appendix, extension, solution; abstract, introduction and the 8 case figures as in the repo). The body now ends on page 12 (references from page 13). Found: 'keeps $89$' without the percent sign in the summary of findings; '(36 query refinements, and 34 contrasts ...)'; the four \\added{ ...} spaces still missing.
- 2026-11-30: Table 3 with the same order of methods in every group, PEEQ first (PEEQ, NonPrivPEEQ, SingleStage, Random, NonPrivOpt); scripts/quality_main_rows.py writes this order. docs/overleaf_update = experiments.tex (v27 plus this table).
- 2026-11-30: the user's newest experiments.tex (experiments_15) plus the Table 3 reorder (10 lines: header and 9 rows); docs/overleaf_update = this file.
- 2026-12-01: synced with Overleaf v28 / PDF v46 (main.tex inputs sections/experiments_revised.tex). All \\added removed for submission (user: only that): 167 wrappers in 9 files, outside comments only (scripts/remove_added.py); checked that only the characters of \\added{ and their closing braces were deleted, and that the PDF text is unchanged apart from three restored spaces. The body now ends 3 lines into page 13 (references from page 14); was full to the last line of page 12. docs/overleaf_update = the 9 files.
