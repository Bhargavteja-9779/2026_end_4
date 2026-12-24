<!-- Response to review 06, 24 December 2026. AI-assisted internal review material, not peer review. -->

# Response to internal review 6

No new data analysis was run, so no protocol was needed. The cost figures are arithmetic on saved counts and two EPA prices.

**1. The $309 price: partly accepted.**
- **Confirmed** in EPA's Economic Analysis (Table 5-17, notes b and c; I read the saved text). $309 is for Method 537.1 in 2022 dollars. A field blank adds $273 when PFAS are detected.
- **Computed in code** (`visit_cost` in `code/experiments/external.py`, saved in `results/x_population.json`):

| Cost per point flagged | Rule | Random | Ratio |
|---|---|---|---|
| No blanks | $4,300 | $17,800 | 0.24 |
| Blank wherever the first sample held PFAS (every rule visit, 11% of random visits) | $8,200 | $19,500 | 0.42 |

- **Text:** Results give visits first (14 against 58), then this range in one sentence. The Discussion gives visits only; "about a quarter" of the cost is gone. Price basis, assumptions and exclusions are in the note to Supplementary Table 7.
- **Disagreed in part:** "a method that cannot run the rule". The priced visits are follow-up samples, which need only PFOS and PFOA, and Method 537.1 covers both. The gap is in the *first* sample. I opened EPA's method table: PFBA, PFPeA, PFPeS and 6:2 FTS are in Method 533 only. UCMR 5 used Method 533 for all 13. The note says we did not price it.

**2. Local calibration workload: accepted, with one of the reviewer's numbers corrected.**
- Results now say that recalibration raised follow-up from 22% to 51% of points (PFOS, 10% target; `results/x_france_risk.csv`, `results/x_practice.json`). The Discussion says "about half of all points for PFOS".
- **Correction:** the reviewer's "290 of 2,821 units" for French PFOS is wrong; 290 is the *Californian* PFOA count. The French PFOS count is **234 of 2,821**, or one unit in twelve, not one in ten. About 240 units would need repeat sampling to obtain 20.
- PFOA rose from 17% to 31%. All counts are in the note to Supplementary Table 23.

**3. Rule never defined: accepted.**
- Methods ("Methods compared") now define it once:
  - **3 ng/L:** PFHxS, PFBS, PFHxA, PFPeA, PFHpA, PFDA
  - **4 ng/L:** PFOS, PFOA, PFNA, PFPeS
  - **5 ng/L:** PFBA, 6:2 FTS, HFPO-DA
- Lower results do not count, except where the rule is combined with the federal trigger.
- The list is filled from `california.MRL`. The limits match all 13 in the raw UCMR 5 file, and a new test checks text, code and data against each other.
- Results, the notes to Table 2 and Supplementary Table 8, and the closing advice refer to it. "Every PFAS in the laboratory report" is gone.
- I kept the predictor list "(12 individual concentrations, …)", because it is a definition.

**4. No cost for reporting to 2 ng/L: accepted.** The Discussion now says we did not price lower limits, which may cost more or be unavailable from some laboratories.

**5. "Added visits" against required samples: accepted.** The Discussion says the saving applies only where follow-up is optional. Where all samples are required, the rule changes their order, not the cost.

**6. Run time and stale log: accepted, with a different time.**
- I ran the full pipeline in a scratch copy. **Every result and table matched the committed values exactly**, apart from the timing file.
- It took **33 minutes** (1,976 s) with three processes on a 4-core Intel Xeon at 2.10 GHz with 16 GB, not the hour the reviewer suggested. One boosting model took 0.8 s.
- Code availability says "about half an hour with three processes on four CPU cores, without a GPU".
- The new log replaces the stale one, and logs now record processor, cores and memory.

**7. No trained model: accepted as text only.** The Discussion says the models must be retrained with our code. Code availability says none are deposited.

## Length
Abstract to Methods, counted the same way (captions and tables included): **9,869 to 9,772 words**.

| Section | Before | After |
|---|---|---|
| Introduction | 939 | 933 |
| Results | 4,283 | 4,216 |
| Discussion | 1,197 | 1,221 |
| Methods | 3,298 | 3,250 |

**Moved to a supplementary table or note, or already there:**
- ranges of single calibrations in the later period (now in the note to Supplementary Table 22)
- confidence intervals for entry points without treatment (Table 5)
- differences from the national share at equal concentrations (Table 2)
- weighted estimates for the other-PFAS test; the text still says every weighted interval includes zero (Table 10)
- variables of the weighting model (Table 10)
- counts of unmeasured PFAS in the main Table 2 note (still in Results)

**Cut from the text:**
- "The five other states gave the same picture with more errors" (still in Fig. 4c and Supplementary Table 15)
- "French supplies were no steadier"; the statement that French first exceedances were contradicted more often at equal concentrations stays
- "so single states come first"
- a second mention that changes were rarer within a day than over weeks
- "half the limit for PFOA and PFOS" (Discussion)
- "Seeds were fixed" (the Evaluation section still says the seeds were fixed in advance)
- repeated wording in Methods

No planned test, limit or correction was removed. The author-approved wording is unchanged.

## Files changed
All under `/home/user/2026_end_4/Target_Journal_Submission/`:
- `code/experiments/external.py`, `code/run_all.py`, `code/README.md`, `code/tests/test_manuscript.py` (3 new tests)
- `manuscript/manuscript.md`, `manuscript/build.py`, and `manuscript/submission_guide.md` (cost row added; a wrong table reference corrected, Supplementary Table 7 to 1)
- `results/x_population.json`, `results/e10_runtime.json`, `results/experiment_logs/` (all)
- built documents: manuscript, supplement, cover letter, `values.json`

Figures, tables, references (60) and all numbering are unchanged.

## Runs and tests
- Stage `x4` was rerun in the project; the only change to its results is the added cost fields. The full run was in scratch.
- All **49 tests pass**. The manuscript, supplement and cover letter PDFs were built; the abstract is 150 words.

## For the coordinator
- **Commit I did not make:** `59b983d` ("WIP, unchecked", 23:02) contains my earlier edits. The later ones are uncommitted. The full round is `git diff a93ea51`.
- The new run-time test expects the logged hardware settings (4 cores, `JOBS=3`). If someone reruns stages elsewhere, update the test and the sentence together.

## Not resolved
- No sourced price for Method 533 or for reporting to 2 ng/L.
- The higher random cost assumes later samples hold PFAS as often as first samples did. This was not measured.
- The Discussion grew by 24 words, for the statements added under points 1, 2, 4, 5 and 7.
