# PFAS follow-up from first samples: code

Reproduces every number, table and figure in "First PFAS samples are uncertain guides to later drinking water exceedances".

## Install

Python 3.13; CPU only (no GPU is needed or used).

    pip install -r requirements.txt          # or: conda env create -f environment.yml

## Data

Compact tables built from EPA files are included in `data/processed/`, so nothing needs downloading. All but two files (see below) can be rebuilt from the public sources:

    python -m src.data                       # UCMR 5 and UCMR 3 (about 22 MB)
    python -m src.california                 # California results (several hundred MB unzipped, about 2 minutes)
    python -m src.france                     # French results, downloaded from data.gouv.fr (1.8 GB, about 1 minute after download)
    python -c "from src import california; california.build_chemistry()"   # nitrate, conductivity and salts in California wells
    python -c "from src import california; california.build_records()"     # single PFOS and PFOA results with analysis date, laboratory and method
    python -m src.states data/source/epa_states_export.csv.gz        # other states: "Drinking Water (State) Data", exported by hand from EPA PFAS Analytic Tools; the export used is stored here because EPA updates it

Two stored files cannot be rebuilt by code in this repository:

- `data/processed/sdwis_population.csv.gz` (type, population served and wholesaler flag of the 10,307 systems with PFAS results in UCMR 5). It was extracted once from `SDWA_PUB_WATER_SYSTEMS.csv` in EPA's `sdwa.zip` (SDWIS data set, third quarter 2026), columns `PWSID`, `PWS_TYPE_CODE`, `POPULATION_SERVED_COUNT` and `IS_WHOLESALER_IND`, without change. No script for this step is in the repository; on 25 December 2026 the stored values were compared with that file and were identical.
- `data/source/epa_states_export.csv.gz`. EPA offers the state data only through a button, as an Excel file, which was exported by hand and saved as text. No script for this step is in the repository. Everything after this step can be rebuilt with `python -m src.states`.

Both source files are in `data/input_files.csv` with address, size and SHA-256; neither is in this repository.

Each reader writes what became of every record (number, non-detect, or left out and why) to `data/processed/reader_counts.json`; unknown text is counted and printed.

EPA replaces the UCMR 5 file from time to time. We used the final data set (released in August 2026 according to EPA; data file dated 15 October 2026; downloaded on 22 December 2026). The script checks its SHA-256 and warns if yours differs; results may then change. California and France also replace their files.

`data/input_files.csv` lists every source file with its size, SHA-256, download date and address. `python -m src.inputs` compares the files in `data/raw` and `data/source` with that list. The raw files are not in this repository (about 3 GB).
UCMR data are US Government works.

## Run

    python -m pytest tests                   # about 20 s
    python run_all.py --mode quick           # one seed, 200 bootstrap samples; writes to ../results/quick, which is not under version control
    python run_all.py --mode full            # five seeds, 2,000 bootstrap samples; writes to ../results, ../figures, ../tables
    python run_all.py --mode full --stages e8,e11    # selected stages (e9, e11 and e14 need e2 first)
    python ../manuscript/build.py            # needs pandoc and LibreOffice

The full run took 33 minutes with `JOBS=3` on 4 cores of an Intel Xeon at 2.10 GHz with 16 GB of memory (`results/experiment_logs`, which also record the hardware; e3, e5 and e7 take most of it). Other machines, or a busy one, may need an hour. `JOBS=3` limits the number of parallel processes of the experiments and of the French reader (default 4) and does not change results. Settings, seeds and thresholds are in `config/default.json`.

## Layout

| Path | Content |
|---|---|
| `src/california.py` (`MRL`) | the 13 PFAS of the any-PFAS rule with their limits, as in UCMR 5 |
| `src/inputs.py` | check of the source files against `data/input_files.csv` |
| `src/data.py` | download, checksum, entry-point-by-event table |
| `src/features.py` | index-sample predictors, later-sample outcomes, training-only location rates |
| `src/cre.py` | censored random-effects model |
| `src/models.py` | all methods compared |
| `src/risk.py` | conformal risk control |
| `src/counts.py` | record of values read and left out |
| `src/limits.py` | reporting limits of PFOS and PFOA by point and date |
| `src/stats.py` | metrics, cluster bootstrap, Holm correction |
| `src/figures.py` | figures and tables, read only from `results/` |
| `experiments/suite.py` | experiments e1 to e14 and stages x1 to x16 |
| `experiments/external.py` | external validation and the analyses of state data |
| `src/california.py`, `src/states.py`, `src/france.py` | tables of state and French results |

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
| x1 | external tests in California (protocol 2) | `x_confirmatory.json`, `x_risk_transport.csv` |
| x2 | variation, reporting limits, number of samples, decision bands (protocol 2) | `x_estimates.json` |
| x3 | five other states | `x_states.json` |
| x4 | additional analyses: contributions, trigger in wells, population, visits and their laboratory cost at EPA's prices (added later) | `x_extra.json`, `x_population.json`, `x_states_map.csv` |
| x5 | tests in France (protocol 3, part A) | `x_france.json`, `x_france_risk.csv` |
| x6 | changes in other constituents (protocol 3, part B; within-well and direction analyses added later) | `x_mechanism.json` |
| x7 | table for use by hand, local calibration, nitrate as a prompt (protocol 4) | `x_practice.json` |
| x8 | description of the data sets, rates by first result and by number of later samples | `x_describe.json` |
| x9 | any-PFAS rule against the federal trigger levels (protocol 5) | `x_trigger.json` |
| x10 | disagreement by reported treatment (protocol 6) | `x_treatment.json` |
| e14 | national models with the predictors of the external models (protocol 8, exploratory; needs e2) | `e14_matched_models.json` |
| x12 | variation and correlation of same-day results by analysis date (protocols 8 and 9, exploratory) | `x_batches.json` |
| x11 | any-PFAS rule against detections of PFOA or PFOS plus random sites; later results of unconfirmed exceedances (protocol 7, exploratory) | `x_baseline.json` |
| x13 | PFAS that were not measured, weights for the trigger comparison, concentration mix, limits, raw and treated water, overlap with UCMR 5 (protocol 10, exploratory; about 4 minutes) | `x_coverage.json` |
| x14 | gain of the any-PFAS rule within and between systems, values below 4 ng/L as zero as in the federal average, size of the falls, time between samples (protocol 11, exploratory) | `x_within.json` |
| x15 | share of sites where first and later decisions agree, restated from saved counts (added after review 10, no new analysis; needs e1, x2, x3, x5, x8, x14) | `x_agreement.json` |
| x16 | main national counts without the sampling events dated after December 2025, the end of sampling given by EPA (check of dates, added in the final check) | `x_dates.json` |

Tables are numbered in the order in which the paper cites them: `tables/Table_1.csv` and `Table_2.csv` in the main text, `Table_S1.csv` to `Table_S29.csv` in the supplement. Figures follow the same scheme (`Figure_1` to `Figure_4`, `Figure_S1` to `Figure_S7`).

Protocols, each committed before the calculations it describes were run, not registered with an independent service (overview with commit identifiers in `../tables/Table_S26.csv`): `../supplementary/PROTOCOL_2_external.md` (California), `../supplementary/PROTOCOL_3_france_and_mechanism.md` , `../supplementary/PROTOCOL_4_use_in_practice.md` (written after those outcomes had been used for other tests), `../supplementary/PROTOCOL_5_federal_trigger.md`, `../supplementary/PROTOCOL_6_treatment.md`, `../supplementary/PROTOCOL_7_baseline_and_later_results.md` and `../supplementary/PROTOCOL_8_batches_and_matched_models.md` (both exploratory, written after all other results were known) and `../supplementary/PROTOCOL_9_corrections_after_review_4.md` (typical and large changes in wells, corrections after an internal review) and `../supplementary/PROTOCOL_10_measured_compounds_and_weights.md` and `../supplementary/PROTOCOL_11_within_systems_and_federal_average.md` (both exploratory). `../tables/Table_S29.csv` holds results named in protocols 1 to 10 that earlier versions of the paper had left out, values before corrections, and details that were in table legends. `../results/correction_before.json` keeps the values from before the corrections described in the Methods.
Figures use Arial or Helvetica where installed and otherwise Liberation Sans, which has the same letter widths as Arial; the figures in this repository use Liberation Sans.

Recalculation from the raw files, without project code (the `independent_check_*.py` programs were written and run by the same language model that wrote the project code, so they can reveal coding errors but are not an independent check by a person): `python independent_check_us.py`, `python independent_check_france.py` , `python independent_check_states.py data/source/epa_states_export.csv.gz`, `python independent_check_trigger.py`, `python independent_check_treatment.py`, `python independent_check_batches.py`, `python independent_check_coverage.py`, `python independent_check_within.py` and `python independent_check_models.py` (one to two minutes each, the last several minutes; the raw files must have been downloaded).

The protocol, committed before any model was fitted, is `../supplementary/PROTOCOL.md`.
