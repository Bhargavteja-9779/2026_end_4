<!-- Final check, cycle 1: reviewer 4 (code). AI-assisted internal review material, not peer review. -->

**Internal AI-assisted review: code, and match with the manuscript (version c3fec52; results from a fresh clone)**

**Verdict: no fatal and no major problem remains.** One wrong attribution in the main Results must be corrected before submission (problem 1). It does not reverse any conclusion.

## 1. Claim of the paper
First PFOS and PFOA results agree with later samples at 97% of US sites, mainly because most sites have no exceedance. Between a fifth and a quarter of first exceedances are not confirmed, and a similar share of later ones is missed. Following up any detected PFAS beats equal random effort nationally, in California and in France. A machine-learning gain does not transfer, and the federal 2 ng/L trigger does better in California.

## 2. Comparison with accepted papers
nature.com returned 503 for all three pages I tried (nos. 6, 18, 19). This comparison therefore rests on the journal profile only.

- **No. 18, [Operational evidence standards for ML in wastewater treatment](https://www.nature.com/articles/s41545-026-00610-6):** public code in 7.3% of studies, public data in 13.2%, external validation in 18.2%. This project has all three once deposited, and it reruns to identical tables.
- **No. 19, [Phosphate soft sensing and data leakage](https://www.nature.com/articles/s41545-026-00647-7):** leakage inflates scores. Here, tests show that deleting later samples changes no model input. The earlier leak is disclosed with values before and after.
- **No. 6, [Electrostatic fog harvesting](https://www.nature.com/articles/s41545-026-00680-6):** transfer failure was published as a result. The failed transfer here is reported in the same way and matches the result files.

## 3. Problems

**1. Two percentages describe the wrong set of wells. Moderate; must be fixed.**
- **Location:** Results, first section: "In 74% (95% CI 64 to 84%; PFOS) and 78% (69 to 85%; PFOA) of the unconfirmed **four-quarter wells** the later mean, as reported, was still at least 2 ng/L". The last two rows of Supplementary Table 29 ("California, **next four quarters**, not confirmed…" and "The same…") have the same error. So does the Discussion, "Most contradicted wells there", where "there" means wells over four quarters.
- **Evidence:**
  - `fall()` in `code/experiments/within.py` uses `P['C'][a][1]`, the outcome over all later samples up to 36 months.
  - `x_within.json` gives n = 97 and 128. The four-quarter group has only 36 and 34 unconfirmed wells (`x_agreement.json`).
  - `independent_check_within.py` prints "72 of 97" and "100 of 128".
  - I recomputed the four-quarter wells in two ways, once without project functions. The true shares are **31 of 36 (86%, CI 76 to 95) and 30 of 34 (88%, CI 75 to 100)**.
  - Protocol 11, section 3, defines the analysis on all wells. The code is therefore right and the text is wrong.
  - The round 8 text said "these unconfirmed California wells"; round 10 introduced "four-quarter".
- **Exact fix (text only):**
  - Results: "In 74% (…; PFOS) and 78% (…; PFOA) of all California wells whose first exceedance was not confirmed (97 and 128 wells, all later samples), the later mean, as reported, was still at least 2 ng/L…"
  - Discussion: "Most contradicted California wells stayed at levels…"
  - `code/src/figures.py`, line 224: change the label to "California wells, all later samples, not confirmed with values below 4 ng/L as zero: …".
  - Add a test that ties the wording to n = 97 and 128.
  - If the four-quarter values are wanted, add them as a new exploratory result. Do not swap them in silently.

**2. "16% of pairs" is not a share of pairs. Minor to moderate.**
- **Location:** Results: "differed by more than 30% in 16% of pairs taken 1 to 45 days apart, against 1 to 3% of same-day pairs". The column header of Supplementary Table 15, "(% of pairs)", has the same fault.
- **Evidence:** 16% is `large_wells`, averaged within wells and then over wells. The share of pairs (`large_pairs`) is 9.0% and 9.5%, and `independent_check_batches.py` prints 8.9% and 9.5%. Only the legend of Table 15 explains this.
- **Exact fix:** "in 16% of pairs (averaged over wells; 9% of all pairs)…". Header: "Changes above 30% (% of pairs, averaged over wells)".

**3. Left-out states: the averaging matters and is not shown. Minor.**
- **Location:** Results: "on average across left-out states, where miss rates exceeded all three targets".
- **Evidence:** this is true when every state counts equally (PFOS 8.6, 19.0 and 36.5%; PFOA 5.5, 14.0 and 24.0%). Pooled over sites in `e5_state_risk.csv`, misses were below every target (PFOS 3.3, 7.4 and 17.3%; PFOA 3.0, 6.6 and 16.4%).
- **Exact fix:** add the pooled values to the legend of Supplementary Fig. 5 and say that each state counts equally. Keep the negative finding.

**4. README and repository for a new user. Minor.**
- **`JOBS`:** the README says `JOBS=3` limits the parallel processes. `experiments/matched.py` hard-codes `Parallel(n_jobs=4)` twice (lines 13 and 19). Use `JOBS`, as in `suite.py`. `src/france.py` (4 processes) and `independent_check_models.py` (`n_jobs=4`) also ignore it.
- **Old quick results:** the committed `results/quick/` dates from the first pipeline commit, before the date correction. It shows 26,097 PFOA sites and 605/606 exclusions, against 26,095 and 606/609 now. Delete it and add it to `.gitignore`.
- **Files that cannot be rebuilt:** the README gives commands "to rebuild" the processed tables, but no code builds `sdwis_population.csv.gz` or converts the EPA xlsx file to the stored CSV. Add a script or say so.
- **`test_run_time`:** it requires logs with exactly 4 cores, `JOBS=3` and 25 to 40 minutes. A user who runs the documented full command with the default (`JOBS=4`), or on another machine, will then see a failing test. My run, with other work beside it, took 38.8 minutes. Test the authors' logged run only, or skip on other hardware.
- **Test time:** tests took about 20 seconds here, not "about 5 s".

**5. Two weak pointers. Minor.**
- The dollar costs cite Supplementary Table 8, whose legend gives only the ratios (0.24 to 0.42) and refers back to the Results. Add the four dollar values there.
- "217 of the 1,229 systems… 9.2 of 58 million people" cites Supplementary Fig. 1, which shows sites by state, not systems or people. Add these totals to its legend.

## 4. What I checked

**Full pipeline** (`--mode full`, `JOBS=3`), with results, tables and figures emptied first; only `correction_before.json` was kept, because no stage produces it.
- Exit 0.
- All 31 tables are byte-identical. All 11 PNG figures are identical; the PDF files differ in bytes, which I did not examine further.
- All result files are the same except run times. `e7_robustness.csv` differs in its bytes, but all 264 rows are equal when read.
- `full_run.log` is not written by `run_all.py`.
- In my copy I changed `n_jobs=4` to 3 in `matched.py` to respect the process limit. `e14_matched_models.json` still came out identical.

**Tests:** 65 of 65 pass with the updated `test_manuscript.py`. The old version failed only at the line you named (line 112), and I confirmed that this line is the only difference. Without the raw files, 63 pass and 2 are skipped.

**Independent checks:** all nine ran and agree with the saved results (`models` with 3 threads instead of 4).

**Readers:** I rebuilt the UCMR 5, UCMR 3, five-state and California tables, including the single results, from the source files. All are identical to the committed ones. All 12 source files that are present match their checksums.

**Manuscript build:** same text, `values.json`, and Word paragraphs and tables. The abstract has 150 words.

**Quick mode:** runs to the end.

**Numbers:** I traced more than 80 to result files. Only those in problems 1 and 2 were wrong or mislabelled. They cover:
- the abstract, and the cover letter (97%, 22 to 25%, 14 against 58 visits);
- Table 1 (all rows) and Table 2 (all rows);
- agreement (97, 92/93, 94, 35/38%) and one against two samples (35 to 23, 33 to 25, 21 to 26, 25 to 32);
- gain within systems (2.1 of 5.0; 814 of 10,228; 13 against 24) and costs;
- trigger comparisons (4.1, 2.2; 42 against 34%; 13 of 39) and G1 with its p values;
- concentration mix (18/23%; France 18 and 18), California and France tests, and restricted models (1.8 to 2.6);
- risk control (17.4, 5.4, 9.4%; 22 to 51%), nitrate and conductivity correlations, the 12 ng/L trigger, and records left out.

**Citations of tables and figures:** Supplementary Tables 1 to 29 and Figs 1 to 7 are first cited in order. I compared each citation with the legend of its target. All point to the right item, apart from the two weak pointers above. Numeric cells of all 29 supplementary CSV files appear in the supplement text.

**Protocols:** all 11 commit identifiers exist, each commit added its protocol, and none contains result files.

**Units, dates and data loss:** sound. Every record read is counted as a number, a non-detect or left out with a reason, and nothing is unreadable.

**Not checked:** I did not rebuild the French or California chemistry tables with the project readers. The French counts and the nitrate correlations were reproduced from the raw files by the independent checks. I could not check the population file or the original EPA xlsx (not present), or the full text of the comparison papers. I looked at only two figures by eye (1 and 4).

The project folder was not changed. My copy and logs are in `/tmp/claude-0/s/451418284574/scratchpad/final04/` (`pipeline.log`, `chk/`, `compare.py`, `fourq.py`).

## 5. Recommendation
**Minor revision:** the code reproduces the paper, but the "four-quarter wells" sentence, its two rows in Supplementary Table 29 and the "16% of pairs" wording must be corrected first.
