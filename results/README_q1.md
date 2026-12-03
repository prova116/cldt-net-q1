# CLDT-Net Q1 extension: release

* `q1_runs.csv`: one row per (bench, model, seed); every table is derived from it.
* `preds/*.npz`: validation/test scores, used for the paired bootstrap tests.
* `PREREGISTRATION_DTSim_Hard.md`: DTSim-Hard spec + hash, written before its data existed.
* `q1_manifest.json`: config, seeds, versions, data statement, any missing runs.
* Re-generate everything: run the notebook top to bottom (all randomness is seeded).
