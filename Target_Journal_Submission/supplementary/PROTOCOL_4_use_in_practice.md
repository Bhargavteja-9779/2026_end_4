# Protocol 4: use in practice

Date: 23 December 2026. Committed before any analysis below was run. **This is weaker than protocols 2 and 3:** the French and Californian outcomes had already been used for other tests, and we knew that nationally calibrated thresholds missed too many PFOS exceedances in France and that PFAS changes go with nitrate changes. The analyses were chosen because of those results.

## Part A. A table that can be used by hand

Cells: first result for the target (not detected; up to 6; above 6 to 12; above 12 ng/L) by number of other PFAS detected (0; 1 or 2; 3 or more), at UCMR 5 reporting limits. The value of a cell is the share of US national entry points with a later mean of at least 4.05 ng/L, (x + 0.5)/(n + 1). California is left out when the table is tested there. Cells are fixed here and will not be changed.

- **T1 (confirmatory).** Applied unchanged to California wells and to France, the table has a higher average precision than logistic regression on the first result alone. Four tests (two compounds, two places), Holm, 2,000 bootstrap samples of systems.
- Descriptive: difference in average precision from gradient boosting; observed against expected number of exceedances; observed rate per cell in each place.

## Part B. How much local data does risk control need?

Scores from the US model are kept. The threshold is recalibrated on 10, 20, 40 or 80 randomly drawn local systems with a later exceedance, and tested on the remaining systems, 500 times, for targets of 10 and 20%, in France and in California wells. Reported: mean miss rate, 5th to 95th percentile over draws, workload. A size is not reported if fewer than 20 systems with an exceedance remain for testing. The theory promises the mean, not each draw; the spread is the quantity of interest.

## Part C. Does a change in nitrate tell a utility when to test for PFAS again?

California wells with any PFOS or PFOA detection. Consecutive PFAS samples 30 days to 24 months apart, the first with a detection of the compound, nitrate within 14 days of both. Event: the second result is on the other side of 4.05 ng/L.

- **N1 (confirmatory).** In a logistic model with distance of the first result from the limit (absolute log ratio), whether it is above the limit, and log time between samples, adding the absolute log change in nitrate increases average precision for the event in five-fold cross-validation by system. Two tests, Holm, 2,000 bootstrap samples of systems.
- Descriptive: share of events in the 20% of pairs ranked highest, with and without nitrate.

All results will be reported, whether or not they support the paper.
