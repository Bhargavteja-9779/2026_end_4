# Protocol 3: France, and why concentrations change

Date: 23 December 2026. Committed before any French concentration, detection rate or outcome was tabulated and before any comparison of PFAS with other water chemistry.

**Already seen.** France: file layout, parameter codes, units, reporting limits of non-detects, dates and number of samples per point; and, from press coverage of a separate ANSES campaign, that about 19% of tap samples there contained PFOS. California: all PFAS results used under protocol 2; for other chemistry only the names, units and number of results.

## Part A. France

**Data.** Regulatory monitoring of distributed water, Ministry of Health (data.gouv.fr, "Résultats du contrôle sanitaire de l'eau distribuée commune par commune", files 2021 to 2026). Usual reporting limit 1 to 2 ng/L.

**Units.** Sampling point: the upstream installation when given, otherwise the distribution network. Cluster: the water management unit (UGE). Other points of the same unit are the siblings. Results from the same day are averaged. "TRACES" and other text without a number are dropped. PFOS or PFOA non-detects with a reporting limit above 4 ng/L are dropped.
**Index and later samples, outcome.** As in protocol 2: first date with both compounds; later samples 30 days to 36 months afterwards, averaged by quarter and then over quarters; outcome a mean of at least 4.05 ng/L. The US limit is used so that the same decision is tested everywhere; it is not the French limit.

**Confirmatory tests** (results censored at UCMR 5 limits; Holm over PFOS and PFOA within each test; 2,000 bootstrap samples of management units; two-sided 5%)

- **F1.** The any-PFAS rule misses fewer later exceedances than random follow-up of equal size.
- **F2.** Gradient boosting trained on all US national data has a higher average precision than logistic regression on the index result from the same data. Predictors not available in France (source water, system size, 6:2 FTS, HFPO-DA) are left out of training.
- **F3.** At the workload of the rule, that model misses fewer exceedances than the rule. After protocol 2 we expect no difference.

A test is reported as not informative if fewer than 30 points exceed later.

**Descriptive.** Disagreement rates at French and censored limits; F1 repeated at French reporting limits and with inverse-probability weights for resampling (index results and year); share resampled by index result; risk thresholds carried over from US data; the same disagreement for the limit that applies in France, 100 ng/L for the sum of 20 PFAS, if at least 20 first results exceed it.

## Part B. Why concentrations change (California wells)

If changes in PFAS come from changes in the water that a well draws, other constituents, measured by different methods, should change at the same time. If they come from PFAS measurement, they should not.

**Data.** Consecutive PFAS samples of the same well, 30 days to 24 months apart, both with a detection of the compound, in wells with a mean of at least 4 ng/L. Nitrate and electrical conductivity from the same well within 14 days of each PFAS sample.

**Confirmatory tests** (Holm over the four combinations of PFOS or PFOA with nitrate or conductivity; 2,000 bootstrap samples of systems)

- **M1.** The size of the change in the PFAS (absolute log ratio) is positively rank-correlated with the size of the change in the other constituent, after removing from both ranks a linear dependence on time between samples and on mean concentration.

**Descriptive.** The signed correlation of log ratios for nitrate, conductivity, chloride, sulfate and dissolved solids; the correlation of changes between PFOS and PFOA over time against that between same-day pairs, which shows shared laboratory error; the share of within-well variance explained by a linear trend and by season in wells with at least eight quarters.

All results will be reported, whether or not they support the paper.
