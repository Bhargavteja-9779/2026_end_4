# External validation protocol (committed before any California outcome was computed)

Date: 23 December 2026. Written after the national (UCMR 5) analysis was finished. Its purpose is to test, on independent data, findings that were exploratory there.

**Already seen.** Only structure: file layout, analyte names, reporting limits, dates, facility types, sampling point names and the number of samples per point. No concentration, detection rate or outcome has been tabulated.

**Data.** California State Water Resources Control Board, Division of Drinking Water, laboratory results from 2019 to November 2026 (files SDWIS3, SDWIS4, SDWIS5; SHA-256 in `code/src/california.py`). Usual reporting limit 2 ng/L, against 4 ng/L nationally for PFOS and PFOA.

**Units.** Primary: wells (facility type WL) whose sampling point name shows no treatment, blending or process position. These are untreated sources, so treatment cannot explain changes. Clusters are water systems. Same-day results are averaged; non-detects are zero; target non-detects with a reporting limit above 4 ng/L are dropped.
**Index sample.** First date with both PFOS and PFOA. **Later samples.** 30 days to 36 months after the index sample. Results are averaged by calendar quarter, then over quarters. **Outcome D.** That mean is at least 4.05 ng/L, as in the national analysis.

## Confirmatory tests (Holm correction over PFOS and PFOA within each; two-sided 5%; 2,000 system bootstrap samples)

- **C1, any-PFAS rule.** Data censored at the national reporting limits. The rule misses fewer later exceedances than equal-sized random follow-up. Supported only if the interval of the difference excludes zero.
- **C2, portable model.** Gradient boosting trained on national data **without any California system** and without predictors that California lacks (questionnaire, lithium, UCMR 3, location rates, number of later samples), applied unchanged to censored California data, has a higher average precision than logistic regression on the index result trained on the same data.
- **C3, model against rule.** At the workload of the any-PFAS rule, that model misses fewer later exceedances than the rule.

## Transport of risk control (descriptive, reported whatever the result)

- **C4.** Thresholds calibrated on national systems outside California, targets 5, 10 and 20%: achieved miss rate and workload in California. Then recalibrated on a random half of California systems and tested on the other half (20 splits).

## Estimation, no hypothesis

- **X1.** Share of first exceedances not confirmed and share of later exceedances missed, at native and censored limits; also with later samples limited to 13 months, and with the mean of the next four quarters (running annual average) where present.
- **X2.** Effect of the reporting limit: misses at equal workload with native limits and with national limits.
- **X3.** Sources of variation: standard deviation of the log ratio of paired results from the same point on the same day, and against the time between samples.
- **X4.** Number of samples: in wells with at least eight sampled quarters, error of decisions based on the last 1, 2, 3 and 4 of the first four quarters, against the mean of the next four.
- **X5.** Decision bands: index concentrations below which at most 5% of wells later exceed the limit, and above which at least 95% do, estimated on half of the systems and checked on the other half.

**Known limits, stated now.** Wells are sources, not entry points. Resampling in California is not random: wells with detections are sampled more often. The share resampled will be reported by index result, and C1 to C3 repeated with inverse-probability weights for resampling. Some California systems are in the national data; all are removed from training.

**Secondary set.** Intakes, springs and treated points are analysed separately and never pooled with the primary set. If EPA's compiled file of other states can be obtained, C1 and X1 are repeated there by state where non-detects are reported.
