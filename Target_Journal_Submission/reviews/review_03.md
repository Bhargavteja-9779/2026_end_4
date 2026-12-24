<!-- Round 3, statistics, splits, leakage and baselines, 24 December 2026. AI-assisted internal review material, not peer review. -->

# Internal AI-assisted review: statistics, splits, leakage, baselines

I read `journal_profile.md`, then the full manuscript and supplement. I am not a reviewer of the journal.

## 1. Claim
A first PFAS result near the 4 ng/L limit is often contradicted later. With high reporting limits, following up any PFAS detection finds more missed exceedances than equal-sized random follow-up. Low reporting limits work better still, a machine-learning gain seen nationally did not transfer, and the water itself probably changes.

## 2. Comparison with accepted papers
I searched passages in the saved copies; I did not read these papers in full.

- **No. 19, [Phosphate soft sensing](https://www.nature.com/articles/s41545-026-00647-7).** It treats predictor availability as a result in its own right (R² 0.697 with controller-response inputs; the text attributes much of the accuracy to them). It also shows random splitting inflates R² (0.834 against 0.688). This manuscript's grouping by system is sound. But it compares a full-predictor model at home with a reduced-predictor model abroad and calls the difference failed transfer (problem 1).
- **No. 6, [Electrostatic fog harvesting](https://www.nature.com/articles/s41545-026-00680-6).** It separates within-curve, held-out-curve and cross-study prediction, and says its ablation results must be read against the reference of the same configuration. That discipline is missing in Fig. 3b.
- **No. 2, [Ethiopia drinking water](https://www.nature.com/articles/s41545-023-00272-8).** One stratified 80/20 split with confidence intervals. The manuscript is well above this level.
- **No. 4, [Cross-basin prediction](https://www.nature.com/articles/s41545-025-00466-2).** First 80% of time for training, last 20% for testing. The manuscript's chronological test is stricter, because test systems are removed from training.

## 3. Problems

**1. "This gain did not transfer" compares two different models. Major.**
- *Location:* Abstract ("small advantage did not transfer"); Results ("This gain did not transfer (Fig. 3b). Applied unchanged, the model…"); Discussion ("Internal validation alone would have led us to recommend a model…"); shaded row of Fig. 3b.
- *Evidence:*
  - The national gains (−2.6 and −3.1 points) come from the full model (`e11_matched_workload.json`; `fig3()` in `figures.py` plots them in the national row).
  - The external models are retrained without the questionnaire, lithium, UCMR 3 history, location rates and number of later samples (`PORT` in `external.py`; France drops more).
  - Location is the one single predictor group whose removal clearly hurts for PFOA (AP −0.017, Holm p = 0.024, `e3_ablation.json`, measured on CRE-informed boosting).
  - I found no result for the reduced model's national miss rate at the rule's workload. The gain may already vanish at home once those predictors go.
  - The finding that the reduced model does not beat the rule in California stands.
- *Fix:*
  - Compute out-of-fold national predictions for the reduced California and French versions, at the rule's workload, with intervals. Show them beside the full model in Fig. 3b and Supplementary Table 15.
  - If the gain persists, "did not transfer" is supported. If not, write "depended on predictors not available elsewhere".
  - Replace "Applied unchanged, the model" with "A version restricted to shared predictors, trained on national data and applied unchanged".

**2. French miss rates rise strongly after weighting, and the main text does not say so. Moderate.**
- *Location:* Results, "The rule passed again. It missed 13.1% and 8.2%"; Discussion, "French points were also resampled more often after a detection".
- *Evidence:*
  - Weighted misses for the rule are 22.1% (PFOS) and 16.0% (PFOA). For random follow-up they are 34.8% and 24.7% (Supplementary Table 9, `x_france.json`).
  - Only 28% of French points with nothing detected were resampled, against 50% after PFOS detection.
  - The rule's advantage survives weighting, but the absolute rates do not. The main text discusses weighting only for California, where the rule's misses also rise (6.0 to 8.5%, 4.6 to 6.0%).
  - `ipw()` also caps weights at the 99th percentile, which is not reported.
- *Fix:* Give weighted miss rates for both sources in the Results. State the French resampling shares. Note under Tables 1 and 2 that they are unweighted and probably understate misses among all points. Report the weight cap, and that weights were not re-estimated in the bootstrap.

**3. The same-day PFOS–PFOA correlation may be an artefact of row order. Moderate.**
- *Location:* Results, "their differences between same-day results were unrelated (0.05, −0.03 to 0.12)"; Fig. 4b; Discussion, "but not between same-day results".
- *Evidence:*
  - `mechanism()` numbers same-day results within each compound by file order (`cumcount`), then correlates signed differences. `california.py` keeps no sample identifier or time.
  - If the two compounds' rows are ordered differently, signs are scrambled and the correlation is pulled towards zero. I could not tell from the code whether the order matches.
  - The interval resamples wells, not systems, contrary to the Methods.
- *Fix:* Pair by sample identifier or time if the raw file has one. Otherwise correlate the absolute log ratios, which do not depend on order. Resample systems. If neither can be done, delete this argument from the Results, Fig. 4b and Discussion. The 9% and 7% same-day standard deviations are not affected.

**4. Six headline tests used 1,000 bootstrap samples, not 2,000. Moderate.**
- *Location:* Methods, "p values and 95% confidence intervals came from 2,000 bootstrap samples… smallest possible value before adjustment is 0.001"; caption of Supplementary Table 23; Protocols 2 and 3.
- *Evidence:*
  - `compare()` in `external.py` uses `W[:min(B, 1000)]` for average precision. The stored p = 0.001998 is 2/1001, hence the adjusted 0.004 where 2,000 samples would allow 0.002. This covers model against index result in California and France, including the weighted and other-point versions.
  - The intervals by time lag (Fig. 4a), the first-result bands (Fig. 2c) and the reporting-limit differences also use 1,000.
  - The section on departures from the protocols does not mention it.
- *Fix:* Rerun with 2,000 and update Supplementary Tables 10, 16 and 23. Do not merely edit the text, because the protocols promised 2,000.

**5. Two national predictors break the stated time rule. Moderate.**
- *Location:* Fig. 1a, "Only information dated on or before the index sample is used"; Methods, "number of later samples in the design" and "Unit tests confirm that altering all later samples leaves the predictors unchanged".
- *Evidence:*
  - `n_later` is the count of later samples actually observed, not the design number. It also enters the CRE model.
  - The unit test overwrites later values but keeps the rows, so it cannot detect this.
  - State and postal-area rates use training systems' index samples of any date, including later ones. This is not outcome leakage, but it is not "dated on or before".
  - The fixed rules, external models and chronological training are unaffected by the rates. External models also omit `n_later`.
- *Fix:* Replace `n_later` with the scheduled number (by source type) or drop it. Date-limit the rates, or state the exception. Report the change in average precision and in misses. Add a test that deletes later rows.

**6. The abstract joins two different random baselines. Moderate.**
- *Location:* Abstract, "equal-sized random follow-up left 13–14%. Preplanned tests in California and France favoured the rule over random follow-up."
- *Evidence:* The 13–14% comes from the exploratory baseline (PFOA or PFOS detected, plus random points). The planned tests used detection of the target compound alone, which is weaker. The planned California PFOA gain is 5.9 points, against 3.4 with the stronger baseline. The Results explain this; the abstract does not.
- *Fix:* Write "Preplanned tests against a weaker random baseline favoured the rule in California and France; exploratory tests against the stronger one agreed."

**7. A non-significant French result is over-read. Moderate.**
- *Location:* Results, "Other PFAS are therefore mainly a substitute for a low reporting limit."
- *Evidence:* For French PFOS the difference is −2.1 points (−3.9 to −0.4), unadjusted p = 0.016, adjusted 0.064 (`x_trigger.json`). The interval appears only in Supplementary Table 23. California is close to zero with narrow intervals. The data support "no clear gain in California, uncertain in France".
- *Fix:* Give all four intervals in the text. Replace "therefore mainly" with "in California", and say a gain of up to about 4 points cannot be excluded in France. Keep the statement that the planned test was not passed.

**8. "Next year" is not what was tested. Minor.**
- *Location:* Discussion, "predicted the next year no better"; axis of Fig. 4c, "Wrong decisions, next year".
- *Evidence:* `estimate()` uses the fifth to eighth *sampled* quarters, whatever the gap. Calendar quarters are enforced only in the 776-well analysis.
- *Fix:* Write "the next four sampled quarters" and report the median and range of time they span.

**9. Two different "four-sample" sets. Minor.**
- *Evidence:* Supplementary Table 12 uses 6,559 and 6,561 entry points; the trigger analysis uses 6,390 and 6,392. The first ignores the 30-day gap (`extra()`), the second applies it.
- *Fix:* Apply the same rule, or explain the difference in the caption.

**10. "It also held… in California wells" is slightly too strong. Minor.**
- *Evidence:* At the 5% target the mean PFOS miss rate was 5.4% over five calibrations, with single values from 3.3 to 7.5% (my average from `x_risk_transport.csv`).
- *Fix:* Write "close to or below the target" and give the three PFOS values. The guarantee does not cover this transfer anyway.

## 4. Checked and not checked

**Sound:**
- Tables 1 and 2 match their CSV files. The text figures I compared with the JSON files agree: disagreement rates, matched workload, federal trigger, France, nitrate, visits and trigger ratios.
- System-level bootstrap for the main comparisons, and Holm families as the protocols specify.
- The conformal threshold formula and its code agree. The state-unit variant is honestly called approximate.
- Splits keep systems whole. California, and each tested state, are removed from training.
- The index-only baseline is trained on the same systems. All models use fixed settings, so none had a tuning advantage.
- Failed planned tests are reported in the main text.

**Not checked:**
- I could not run code, so nothing was recomputed from raw data.
- I did not verify commit times of the protocols.
- I did not recompute the left-out-state averages ("5 of 6 cases", 36%).
- I did not open nature.com, and I did not test novelty claims.

## 5. Recommendation
**Major revision.** The disagreement rates and the rule-against-random results hold up. The claim of failed model transfer lacks its like-for-like national comparison, and the bootstrap count, French weighting and same-day correlation need correction before submission.

Main files: `/home/user/2026_end_4/Target_Journal_Submission/code/experiments/external.py`, `/home/user/2026_end_4/Target_Journal_Submission/code/experiments/france.py`, `/home/user/2026_end_4/Target_Journal_Submission/code/src/features.py`, `/home/user/2026_end_4/Target_Journal_Submission/code/src/figures.py`, `/home/user/2026_end_4/Target_Journal_Submission/code/tests/test_core.py`, `/home/user/2026_end_4/Target_Journal_Submission/results/x_confirmatory.json`, `/home/user/2026_end_4/Target_Journal_Submission/results/x_france.json`.
