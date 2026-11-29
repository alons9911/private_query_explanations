# PEEQ: Privately Explaining Query Differences

Code, data pointers, results and LaTeX sources of the paper
**"PEEQ: Privately Explaining Query Differences"**.
The full version of the paper, with the appendix, is [`full_version.pdf`](full_version.pdf),
and its sources are in [`paper/`](paper/).

PEEQ explains how a refinement of a selection query changes the selected population while
satisfying differential privacy. Given two queries `Q1` and `Q2` over a private database, it
releases noisy histograms of their outputs on views and attributes that it selects privately, in
two stages: a view stage that retains the views that are representative and cover the outputs
(Algorithm 1), and an explanation stage that selects `k` candidates of those views by a smoothed
difference measure with a diversity discount (Algorithm 2).

## Quick start

```
pip install -e ".[test]"                          # Python >= 3.10: numpy, pandas, matplotlib, pyyaml (+ pytest)
python -m pqde data adult acsincome tax compas law meps   # download the six datasets into data/raw/
python -m pytest -q                               # unit tests, incl. empirical checks of the sensitivity bounds
python -m pqde explain A2 --epsilon 1 --seed 0    # one private release of the running example, printed
```

`results/`, `results_full/` and `results_toptau/` are committed, so every number and figure of
the paper can be read or redrawn without running an experiment (see
[Reproducing the paper](#reproducing-the-paper)).

## Repository layout

```
configs/          datasets.yaml (public schema and bins) · pairs.yaml (query pairs) · experiments.yaml (defaults and grids)
src/pqde/         the library: measures, statistics cache, mechanisms, Algorithms 1-2, baselines, experiments, figures, tables
scripts/          rescoring, paper tables and numbers, figure drawing, sharded running-time runs, full-version build
tests/            unit tests
results/          case studies and quality experiments (raw runs in <exp>/raw/, rescored scores in rescored/)
results_full/     running-time experiments (E4, E5, E7), merged from the shards
results_toptau/   supplementary running-time run of ExhPEEQ
results_shards/   per-machine raw outputs of the sharded runs
paper/            LaTeX sources (main.tex, sections/, figures/)
full_version.pdf  the paper with the appendix
data/raw/         downloaded datasets (git-ignored)
```

## Datasets and query pairs

| Dataset | N | Pairs | Data | Pairs from |
|---|---:|---:|---|---|
| Adult | 48,842 | 7 | UCI census extract (train + test) | our refinements |
| ACSIncome | 1,664,500 | 10 | folktables ACSIncome as distributed with Erica | Erica (Li et al., PVLDB 2023) |
| Tax | 200,000 | 4 | Tax benchmark of the data-cleaning literature (clean file of Raha) | our refinements |
| COMPAS | 11,757 | 5 | ProPublica COMPAS scores | our refinements, groups of Erica |
| Law Students | 21,791 | 5 | LSAC bar-passage study | our refinements |
| MEPS | 35,427 | 5 | 2015 Medical Expenditure Panel Survey | our refinements |

`python -m pqde data` downloads each dataset from its public source (`src/pqde/data/sources.py`).
The public schema of every dataset (view, explanation and reference attributes, and the bins of
the numeric attributes) is in `configs/datasets.yaml`.

The 36 pairs are listed in `configs/pairs.yaml` and in the appendix of the paper (Table 5). The
pair IDs in the code differ from those of the paper, where each case study is pair 1 of its
dataset: `python -m pqde.paper_tables` writes the paper's pairs table, and
`pqde.paper_tables.display_ids()` maps the IDs (for instance, `A2` is A1 in the paper,
`ACS_Q1C1` is S1 and `CO1` is C1). `python -m pqde pairs <id>` prints the sizes of a pair's
outputs and how its constraint is met.

## Methods

| Paper | Code | What it is |
|---|---|---|
| PEEQ | `PRIV_EXPL` | Algorithms 1 and 2 |
| BatchPEEQ | `OPT_PRIV_EXPL` | PEEQ with the statistics of all views on the same attributes computed in one pass; identical releases |
| NonPrivPEEQ | `B1` | both stages of PEEQ without noise |
| NonPrivOpt | `OPT` | the `k` candidates of all views with the largest `F_λ`, computed exactly by greedy selection |
| SingleStage | `SINGLE_STAGE` | Algorithm 2 over the candidates of all views, without a view stage |
| Random | `RANDOM` | `k` candidates drawn uniformly at random |
| ExhPEEQ | `EXH_TOPTAU` | the view stage of NonPrivPEEQ, then an exhaustive search over the retained views |
| ExhTopK | `EXH_ALL` | an exhaustive search over the `k` best candidates of each attribute of all views |
| ExhAll | `EXH_NAIVE` | an exhaustive search over every candidate of every view |

The implementation follows the paper: `src/pqde/measures.py` (`HD_γ`, `Rep_γR`, `Cov`, `Use`,
`Div`, `F_λ`), `src/pqde/stats.py` (the statistics cache), `src/pqde/mechanisms.py` (the Laplace,
exponential and one-shot top-τ mechanisms), `src/pqde/algorithm.py` (Algorithms 1 and 2), and
`src/pqde/baselines.py` and `src/pqde/runner.py` (the other methods).

## Parameters

Every experiment starts from the `defaults` of `configs/experiments.yaml` and changes only the
parameter it studies: the whole dataset and every public view, `k = 5`, `λ = 0.5`, `ε = 1` split
equally between view selection, explanation selection and histogram release, `τ = min(3k, |P|)`,
`γ = 2 ln(τ|Attrs|) k / ε_S` and `γ_R = N/100`. Each accuracy point averages 40 private releases
per pair. Each running-time point is run 10 times per pair, all methods of a run on one machine,
with a limit of 30 minutes per run; a point that reaches the limit is run 3 times. All randomness
is seeded.

The quality metrics of the paper (ApproxRatio against NonPrivOpt and attribute@k) score every
release with `F_λ` at the pair's default `γ`; `scripts/rescore_bruteforce.py` computes them from
the selections stored in the raw runs into `results/rescored/`.

## Reproducing the paper

| Paper | Run | Outputs | Tables, figures and numbers |
|---|---|---|---|
| Case studies (Section 6.2) | `python -m pqde run e1` | `results/e1/<pair>/report.json` | `pqde.paper_figures.fig_cases_top2()`, `fig_cases()` |
| Quality at the defaults (Section 6.3) | `python -m pqde run e2 e8`, then `scripts/rescore_bruteforce.py` and `scripts/quality_all_methods.py` | `results/rescored/quality_all.csv` | `scripts/quality_main_rows.py` (Table 3), `scripts/quality_all_table.py relative paper/sections/quality_all_table.tex group` (Table 6), `scripts/chapter_numbers.py` |
| Parameters ε, γ, τ, λ and the budget split (Section 6.3, Appendix C) | `python -m pqde run e2 e3 e6 e8` | `results/e2`, `e3`, `e6`, `e8` | `scripts/draw_chapter_figures.sh quality view_stage`, `pqde.paper_figures.fig_params()`, `fig_split()` |
| Number of explanation attributes (Section 6.3) | `python -m pqde run e7a e7t` | `results/e7`, `results_full/e7` | `RT_BASE=results_full scripts/draw_chapter_figures.sh attrs` |
| Running time (Section 6.4, Appendix C) | `python -m pqde run e4 e5 e7t7` (sharded, below) | `results_full/`, `results_toptau/` | `RT_BASE=results_full scripts/draw_chapter_figures.sh runtime_grid`, `scripts/runtime_numbers.py results_full`, `scripts/runtime_sanity.py results_full` |
| Pairs and attributes tables (Appendix C) | | | `python -m pqde.paper_tables` |

`python -m pqde run <exp> --pairs <id> ...` runs an experiment on some pairs, `--quick` runs it
with few trials, and `python -m pqde plot <exp>` redraws its figures from the raw data alone.
Each experiment writes one row per run to `<results>/<exp>/raw/*.csv`, including the released
selections, and builds its figures only from those files.

The running-time experiments take several days on one machine, so we ran them in shards of
independent jobs, each one experiment on one pair, so that all methods of a run share a machine:
`scripts/plan_runtime_shards.py` and `scripts/plan_toptau_shards.py` write the job lists
(`scripts/shards/*.jobs`), `scripts/run_shard.sh <name>` runs a shard, and
`scripts/merge_shards.py` merges the outputs into one results directory.

`scripts/build_full_version.sh` builds `full_version.pdf` from `paper/`.

## Tests

`python -m pytest -q` runs the unit tests: the measures and the statistics cache against direct
computations, the mechanisms, Algorithms 1 and 2, the empirical checks of the sensitivity bounds
of the two stages, and the identity of the releases of PEEQ and BatchPEEQ.
