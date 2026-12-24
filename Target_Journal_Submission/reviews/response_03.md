<!-- Response to review 03, 24 December 2026. AI-assisted internal review material, not peer review. -->

**Response to review 03 (statistics, splits, leakage, baselines)**

All ten points are accepted, points 1 and 6 with qualifications. All 36 tests pass, and the PDF, supplement and cover letter were rebuilt. Paths are relative to `/home/user/2026_end_4/Target_Journal_Submission/`; text changes are in `manuscript/manuscript.md`. I committed only `supplementary/PROTOCOL_8_batches_and_matched_models.md` (ae24cdf), before its analyses ran.

**1. "Did not transfer" compared two models. Accepted; the comparison supports the claim.**
- I ran national out-of-fold models with only the external predictors. Values are points missed against the rule (`results/e14_matched_models.json`):

| Model | PFOS | PFOA |
|---|---|---|
| All predictors | −2.4 (−3.6 to −1.3) | −2.9 (−4.1 to −1.7) |
| As in California | −1.9 (−3.1 to −0.8) | −2.6 (−3.8 to −1.4) |
| As in France | −1.8 (−3.0 to −0.7) | −2.2 (−3.5 to −0.9) |

- The gain survives at home, so "did not transfer" stays.
- The California intervals (from −0.7 upwards) exclude it. For French PFOA (−5.0 to 0.6) the text says a gain of that size remains possible.
- Now in Fig. 3b, Supplementary Table 16, Results and Discussion.

**2. French weighting. Accepted.**
- Results give weighted misses for rule/random (PFOS; PFOA): France 22.1/34.8% and 16.0/24.7%, California 8.5/11.1% and 6.0/12.2%.
- Results also give the resampling shares. The table notes say rates are unweighted.
- Methods report the 99th-percentile cap and that weights were not re-estimated.

**3. Same-day correlation. Accepted; the reviewer was right.**
- Paired by sampling time, analysis date, laboratory and method, the PFOS–PFOA correlation is not 0.05. It is 0.31 (0.19 to 0.42) with one analysis date and 0.58 (0.42 to 0.67) with two. The argument is withdrawn from Results, Fig. 4b and Discussion.
- Columns: analysis date and laboratory are complete, 0.4% lack a time and 12% a method. No analysis precedes sampling, and no record is fully duplicated.
- New batch test (exploratory, one laboratory; `results/x_batches.json`), standard deviation of one result, with pairs:

| | PFOS | PFOA |
|---|---|---|
| Same day, one analysis date | 13% (613) | 9% (463) |
| Same day, two analysis dates | 8% (529) | 8% (311) |
| 1–45 days apart | 23% (6,297) | 22% (6,373) |
| Variance not explained by analysis date | 88% (82–93) | 88% (80–93) |

- In wells with both kinds of pairs the share is 75% for each (PFOS 23–87, PFOA 47–83).
- Limits:
  - The two dates are a median of 2 days apart, so slower drift is not excluded.
  - Most two-date pairs used two methods; same-method pairs are few (41 and 45).
- Batch statements in the abstract, Results, Discussion and cover letter are updated.

**4. 1,000 bootstrap samples. Accepted.**
- All now use 2,000, and Methods records the departure.
- Adjusted p, model against index result: California 0.004→0.002 (PFOS) and 0.024→0.020 (PFOA); France 0.004→0.002 and 0.14→0.13. No conclusion changed.

**5. Predictors breaking the time rule. Accepted.**
- `n_later` is removed as a predictor. The CRE model uses the scheduled number (three, or one in groundwater), which I read in 40 CFR 141.40.
- Location rates now use only first samples dated on or before the one predicted. I chose this over stating an exception because it makes the paper's claim literally true. Undated rates give the same AP (0.817 and 0.793).

| National | Before | After |
|---|---|---|
| Boosting AP, PFOS / PFOA | 0.819 / 0.794 | 0.817 / 0.793 |
| Gain over rule (points) | 2.6 / 3.1 | 2.4 / 2.9 |
| CRE-boosting minus boosting, PFOS | −0.0032 (−0.0055 to −0.0011) | −0.0016 (−0.0042 to 0.0008) |
| Left-out states above target | 5 of 6 | 6 of 6 |

- Our proposed model is therefore level with the best other method (random forest), no longer "slightly worse" for PFOS.
- Old values are kept in `results/correction_before.json`. New tests delete later rows and check that rates use only earlier samples.

**6. Two random baselines in the abstract. Partly accepted.** It now says the planned tests used "a weaker random baseline". The clause on exploratory tests did not fit in 150 words; Results has it.

**7. French PFOS over-read. Accepted.** All four intervals are given. The text limits "substitute" to California and says a gain of up to about 4 points cannot be excluded in France.

**8. "Next year". Accepted.** Now "next four sampled quarters": median span 12 months, range 12 to 81 (`results/x_estimates.json`).

**9. Two four-sample sets. Accepted.** The 30-day gap now applies to both (6,390 and 6,392 points). The gain from a second sample is now just clear for PFOA too (−0.3 points, −0.66 to −0.03), and the text says "barely".

**10. California risk control. Accepted.** "Close to or below the target", with 5.4, 9.3 and 15.5% for PFOS.

**Independent checks**
- `code/independent_check_batches.py` (new, from raw files) reproduces the point 3 deviations and correlations, the spans, and the four-sample results.
- `code/independent_check_models.py` (new, other folds) gives misses of 7.8/6.3% (California version) and 8.2/6.7% (French) for PFOS/PFOA, against 7.9/6.3% and 8.0/6.7% in the paper.

**Experiments run:** all stages e1–e13 and x1–x11 with the same seeds, plus new e14 and x12. e10 (timing) ran alone.

**Files changed**
- **New:**
  - `code/experiments/batches.py`, `code/experiments/matched.py`, the two checks above
  - `code/data/processed/california_records.csv.gz`
  - `results/x_batches.json`, `results/e14_matched_models.json`, `results/correction_before.json`, two stage logs
  - `tables/Table_S24.csv`
- **Code:**
  - `code/src/`: `features.py`, `models.py`, `california.py`, `figures.py`
  - `code/experiments/`: `external.py`, `france.py`, `suite.py`
  - `code/tests/`: `test_core.py`, `test_external.py`, `test_manuscript.py`
  - `code/README.md`
- **Manuscript folder:** `manuscript.md`, `build.py`, `cover_letter.md`, `submission_guide.md`, `author_verification.md` (new rows 5d and 5e, one table number)
- **Regenerated:** results, tables, figures, and the built manuscript, cover letter and supplement
- The batch table is new Supplementary Table 11, so old 11–23 are now 12–24.
- `values.json` now holds only values the text uses.

**Please note**
- **Approved wording:** "A plausible cause is", "(usually one)", the one-later-sample statement and the trigger-level sentences keep their meaning. The batch caveat before "A plausible cause" now reads "slow laboratory drift could contribute".
- **Test changed on purpose:** the phrase "laboratory batches could contribute" became "slower laboratory drift could contribute".
- **Removed as no longer true:** the sentence that a complete second run gave identical results; I did not repeat that run on the new code.
- **Cut for length:**
  - the sibling-rule result (still in Fig. 2 and Supplementary Table 16)
  - the "three-fifths between 4 and 6 ng/L" remark
  - the index-only risk-control remark

**Not resolved**
- By my count the text from abstract to Methods is 9,787 words, against 9,743 before. Results grew by 135 and Discussion fell by 149.
- No batch identifier exists; the analysis date is only a stand-in.
- I checked page layout at reduced size only, and did not open the DOCX files in Word.
- `PROGRESS.md` is untouched.
