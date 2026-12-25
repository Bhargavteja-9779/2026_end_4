# Analysis protocol (committed before outcome modelling)

**Data.** US EPA UCMR 5 occurrence file (release of October 2026), UCMR 3 occurrence file.
**Unit.** Entry point (EP = PWSID|FacilityID|SamplePointID); clusters are public water systems (PWS).
**Targets.** PFOS and PFOA.

**Already seen before this protocol (disclosed).** For 4-sample EPs only: counts of annual mean > 4 ng/L, any sample > 4,
and disagreement of the first sample with the four-sample mean. No model was fitted and no held-out outcome was analysed.

**Decision.** At the first sample (SE1) an EP is either *cleared* or *followed up*.
Outcome D = 1 if the mean of the LATER samples (non-detects = 0, as in the federal rule; two significant figures) exceeds 4.0 ng/L.
Secondary outcome T = 1 if any later sample is >= 12 ng/L.
The index sample is never part of the outcome.

**Predictors.** Only information dated on or before the EP's SE1 date: all SE1 analytes, source water, size, season,
SE1 results at sibling EPs already sampled, SE1 questionnaire answers, and UCMR 3 history. State/region rates come from training folds only.

**Methods compared.** first sample > 4; any target detection; any PFAS detection; univariate logistic; multivariable logistic;
random forest; gradient boosting; censored random-effects model (CRE); proposed CRE-informed boosting (CRE-GB).
Hyperparameters fixed in config or chosen inside training folds.

**Questions and experiments.**
- RQ1 How often does the first sample disagree with later samples? (E1, by source water, size, concentration band)
- RQ2 Does CRE-GB predict later exceedance better than the baselines? (E2 5-fold PWS-grouped CV, 5 seeds; E3 ablation of feature blocks)
- RQ3 Can follow-up be allocated with a controlled miss rate? (E4 conformal risk control, alpha = 0.05, 0.10, 0.20, clustered by PWS)
- RQ4 Does it hold elsewhere and later? (E5 leave-one-EPA-region-out; E6 chronological split; E7 reduced training data, removed covariates)
- RQ5 How far does an any-sample >= 12 ng/L trigger depend on the number of samples? (E8, subsampling within 4-sample EPs)
- E9 error analysis; E10 runtime.

**Primary metric.** Average precision (AP). Secondary: AUROC, Brier score, calibration slope, miss rate, follow-up fraction.
**Primary contrast.** CRE-GB minus the best baseline in AP. PWS-cluster bootstrap (2000 draws) 95% CI on seed-averaged out-of-fold predictions.
Holm correction over methods, separately per target. Seeds 0-4 fixed now.
**Negative results are reported.** If CRE-GB does not beat a simpler model, the simpler model is recommended.

---

**Note added on 25 December 2026, after all analyses. The text above is unchanged.** "Release of October 2026" is not accurate. EPA's page (last updated on 15 October 2026, read on 25 December 2026) says that the final UCMR 5 data set was released in August 2026. The data file inside the archive that we downloaded on 22 December 2026 (`UCMR5_All.txt`) is dated 15 October 2026; the data summary beside it is named "Jul2026". We do not know whether the data changed between August and October. The archive analysed has the SHA-256 checksum 313c88a247ab41c7e0c5da9487241a96f1cb03418c79db50261d6e4e74158f2a.
