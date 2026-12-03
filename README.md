# CLDT-Net: pre-registered ablation study on DTSim and DTSim-Hard

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24789093.svg)](https://doi.org/10.5281/zenodo.24789093)

Code, pre-registration and complete results for the article
"A Pre-Registered Ablation Study of Graph-Based Cross-Layer Detection of Cascaded IT/OT Attacks"
(S. Mitra, N. J. Adiba, S. Aftab, N. T. Khan, A. A. Munia, M. H. Al Kayem; Ahsanullah University of Science and Technology).
It extends the ICCIT 2026 conference paper on CLDT-Net.

## Contents

| Path | What it is |
|---|---|
| `notebook/CLDT_Net_Q1.ipynb` | The full experiment: DTSim and DTSim-Hard simulators, CLDT-Net, all baselines and ablations, statistics, robustness. Run top to bottom on a Kaggle T4 GPU (about 3.1 h for all 149 runs). All randomness is seeded. Outputs from the reported run are kept in the notebook. |
| `results/PREREGISTRATION_DTSim_Hard.md` | DTSim-Hard specification and the ten expectations, written before any DTSim-Hard data existed (2026-12-03 11:12:54 UTC; sha256 of the spec `9514c013e722fa5de2e38441ff33185162789545e6f3201d8ceaa42433cdfc5c`). |
| `results/q1_runs.csv` | One row per (benchmark, model, seed): 149 runs. Every table is derived from it. |
| `results/q1_robust.csv` | Per-seed robustness results (fixed / recalibrated / ACI thresholds). |
| `results/tables_figures/` | All result tables (CSV and LaTeX), the forest plot and the robustness plot. |
| `results/preds/` | Validation and test scores per run, used for the paired block-bootstrap tests. |
| `results/models/` | Checkpoints of the robustness-study models. |
| `results/q1_manifest.json` | Configuration, seeds, package versions, and the run manifest. |
| `paper_figures/make_figs.py` | Regenerates Figs. 2, 3 and 5 of the article from the result tables. |

## Reproduce

1. Upload `notebook/CLDT_Net_Q1.ipynb` to Kaggle, select a T4 GPU, and run all cells (or "Save & Run All").
2. Outputs are written to `/kaggle/working/q1/`. If a session stops, attach the partial `q1` folder as a dataset and re-run; finished runs are skipped.
3. `python paper_figures/make_figs.py` writes Figs. 2, 3 and 5.

## Citation

Archived version: https://doi.org/10.5281/zenodo.24789093. See also `CITATION.cff`. Please also cite the ICCIT 2026 conference paper.

## License

Code: MIT (see `LICENSE`). Data and results: CC BY 4.0.
