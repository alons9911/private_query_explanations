#!/bin/sh
# Redraws the chapter's figures into paper/figures/exp with the settings the paper uses.
# Running time: RT_BASE (default results_preview; the full run replaces it; Healthcare is out, 2026-11-29). The
# runtime grid also draws TopTauExhaustive (EXH_TOPTAU) from the supplementary run
# TOPTAU (default results_toptau): its rows are added to a derived copy, results_fig/e4 (not committed).
# runtime_grid.pdf: Adult, ACSIncome and COMPAS (chapter); runtime_grid_all.pdf: all six datasets (appendix).
# Quality and view stage: results/ (the accuracy runs).
# Usage: scripts/draw_chapter_figures.sh [quality|view_stage|runtime_grid|attrs|candidates ...]
#        (default: quality view_stage runtime_grid attrs)
cd "$(dirname "$0")/.."
RT_BASE=${RT_BASE:-results_preview}
TOPTAU=${TOPTAU:-results_toptau}
figs=${*:-quality view_stage runtime_grid attrs}
RT_ENV="PQDE_RT_SWEEPS=k,data_fraction,view_fraction,tau PQDE_RT_SCALE=linear PQDE_RT_EXH_K_ONLY=1 PQDE_RT_SPLIT_K=1 PQDE_K7_METHOD=EXH_ALL"
METHODS=PRIV_EXPL,OPT_PRIV_EXPL,B1,OPT,SINGLE_STAGE,EXH_ALL,EXH_NAIVE
for f in $figs; do
  case $f in
    runtime_grid)
      if [ -f "$TOPTAU/e4/raw/runtime.csv" ]; then
        rm -rf results_fig && mkdir -p results_fig/e4/raw && cp "$RT_BASE/e4/metadata.json" results_fig/e4/
        python3 - "$RT_BASE" "$TOPTAU" <<'PY'
import sys, pandas as pd
base, tt = sys.argv[1], sys.argv[2]
a = pd.read_csv(f"{base}/e4/raw/runtime.csv", low_memory=False)
b = pd.read_csv(f"{tt}/e4/raw/runtime.csv", low_memory=False)
pd.concat([a, b[b.method == "EXH_TOPTAU"]], ignore_index=True).to_csv("results_fig/e4/raw/runtime.csv", index=False)
PY
        env PQDE_RESULTS=results_fig PQDE_RT_METHODS=$METHODS,EXH_TOPTAU $RT_ENV \
            PYTHONPATH=src python3 -c "from pqde import paper_figures as F; print(F.fig_runtime_grid(datasets=['adult', 'acsincome', 'compas'])); print(F.fig_runtime_grid(name='runtime_grid_all'))"
      else
        env PQDE_RESULTS="$RT_BASE" PQDE_RT_METHODS=$METHODS $RT_ENV \
            PYTHONPATH=src python3 -c "from pqde import paper_figures as F; print(F.fig_runtime_grid(datasets=['adult', 'acsincome', 'compas'])); print(F.fig_runtime_grid(name='runtime_grid_all'))"
      fi ;;
    attrs)
      env PQDE_RESULTS="$RT_BASE" PQDE_RT_METHODS=$METHODS $RT_ENV \
          PYTHONPATH=src python3 -c "from pqde import paper_figures as F; print(F.fig_attrs())" ;;
    *)
      PYTHONPATH=src python3 -c "from pqde import paper_figures as F; print(F.fig_$f())" ;;
  esac
done
