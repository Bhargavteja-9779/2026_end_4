# PFAS follow-up from first samples: code

Reproduces every number, table and figure in "Repeat sampling and chemical co-occurrence guide PFAS compliance follow up in drinking water".

## Install

Python 3.13; CPU only (no GPU is needed or used).

    pip install -r requirements.txt          # or: conda env create -f environment.yml

## Data

Compact tables built from EPA files are included in `data/processed/`, so nothing needs downloading. To rebuild them from the EPA source (about 22 MB):

    python -m src.data

EPA replaces the UCMR 5 file from time to time. The script checks the SHA-256 of the release analysed (October 2026) and warns if yours differs; results may then change.
UCMR data are US Government works.

## Run

    python -m pytest tests                   # about 5 s
    python run_all.py --mode quick           # one seed, 200 bootstrap samples; writes to ../results/quick
    python run_all.py --mode full            # five seeds, 2,000 bootstrap samples; writes to ../results, ../figures, ../tables
    python run_all.py --mode full --stages e8,e11    # selected stages (e9 and e11 need e2 first)
    python ../manuscript/build.py            # needs pandoc and LibreOffice

The full run takes about 20 minutes on 4 CPU cores. Settings, seeds and thresholds are in `config/default.json`.

## Layout

| Path | Content |
|---|---|
| `src/data.py` | download, checksum, entry-point-by-event table |
| `src/features.py` | index-sample predictors, later-sample outcomes, training-only location rates |
| `src/cre.py` | censored random-effects model |
| `src/models.py` | all methods compared |
| `src/risk.py` | conformal risk control |
| `src/stats.py` | metrics, cluster bootstrap, Holm correction |
| `src/figures.py` | figures and tables, read only from `results/` |
| `experiments/suite.py` | experiments e1 to e13 |

| Stage | Question | Output |
|---|---|---|
| e1 | first against later samples | `e1_*.{csv,json}` |
| e2 | method comparison | `raw_results.csv`, `e2_*.json`, `oof_*.csv.gz` |
| e3 | ablation | `e3_ablation.json` |
| e4 | risk control in new systems | `e4_risk_control.csv` |
| e5 | left-out regions and states | `e5_*.csv` |
| e6 | later period | `e6_temporal.csv` |
| e7 | robustness | `e7_robustness.csv` |
| e8 | trigger and number of samples | `e8_trigger.json` |
| e9 | errors and sensitivity | `e9_errors.json` |
| e10 | run time | `e10_runtime.json` |
| e11 | matched workload (added after the protocol) | `e11_*` |
| e12 | any-PFAS rule against random follow-up, subgroups (added after the protocol) | `e12_rule_checks.json` |
| e13 | why surface water exceedances are confirmed less often (added after the protocol) | `e13_source_water.json` |

The protocol, committed before any model was fitted, is `../supplementary/PROTOCOL.md`.
