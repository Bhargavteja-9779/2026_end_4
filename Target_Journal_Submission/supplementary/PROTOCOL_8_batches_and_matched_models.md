# Protocol 8: laboratory batches, and a like-for-like model comparison

Date: 24 December 2026. Committed before the analyses below were run. Everything here is exploratory: estimates with intervals, no hypothesis tests.

**Why.** An internal, AI-assisted review showed that (1) the correlation of PFOS and PFOA differences between same-day results was paired by row order in the file, so it cannot be interpreted; (2) the statement that the model's gain "did not transfer" compared a national model with all predictors with a reduced model abroad; (3) the number of later samples, which is not known at the first sample, was a predictor. It also turned out that the raw California files hold the sampling time, the analysis date, the laboratory and the method of every result, which had not been used.

**Already seen.** All results of protocols 1 to 7, including the standard deviation of a result from same-day pairs (all pairs together) and by time between samples, and the row-order correlation (0.05). For the new columns only their structure has been examined: PFOS and PFOA records are complete for analysis date and laboratory, 0.4% lack a sampling time and 12% a method (all before 2022); no analysis date precedes the sampling date (median 7 days later, maximum 378); no two records agree in every field; PFOS and PFOA of one sample share an analysis date in 99% of cases. Before restriction to wells with a mean of 4 ng/L or more, the same laboratory reported 816 same-day PFOS pairs with one analysis date and 788 with two, 725 of the latter by two different methods; their analysis dates lie a median of 2 days apart. No difference between results has been computed by any of these columns.

## A. Laboratory batches (California wells)

**Records.** All PFOS and PFOA results of the wells of protocol 2, filtered as there, not averaged by day. A sample is defined by well, sampling date, sampling time, laboratory, method and analysis date; where a compound has more than one record with the same values of all six, the records are left out of the correlation, because they cannot be paired.

**Meaning of the analysis date.** It is a stand-in for the batch. Results analysed on different dates come from different instrument runs, but may share an extraction; results of one date may come from different runs.

**A1. Size of the variation.** Wells whose mean is at least 4 ng/L for the compound, both results detected. For a pair with log ratio r the variance of one result is r²/2, averaged within wells and then over wells. Three classes, all within one laboratory:
1. same sampling date, same analysis date;
2. same sampling date, different analysis dates;
3. sampling dates 1 to 45 days apart, different analysis dates.

Identical same-day values are left out, as in the paper now; this makes same-day variation look larger and so works against a change in the water. They are included in a second version. Reported: standard deviation per class, variance of class 3 minus class 2, class 2 minus class 1, and the share 1 − (class 2 / class 3). 95% intervals from 2,000 bootstrap samples of systems, drawn jointly for all classes.

Repeated for: pairs by the same method; class 2 pairs with analysis dates at least 7 days apart; any laboratory; wells that supply pairs to both class 2 and class 3.

**A2. PFOS and PFOA together.** Differences between two same-day samples, each with a PFOS and a PFOA result, both detected, in wells with a mean of at least 4 ng/L for either compound; pairs identical in both compounds are left out. Rank correlation of the PFOS and PFOA log ratios, separately for one and for two analysis dates. The order within a day is arbitrary, so every pair enters in both directions. Intervals from resampling systems. The same calculation is repeated for samples 1 to 45 days apart.

**Reading, fixed now.**
- A class with fewer than 30 pairs or 10 systems is called small and supports no conclusion.
- If the interval of class 3 minus class 2 includes zero for a compound, the paper says that differences between batches could explain all of the variation within 45 days, and the abstract, Results and Discussion are weakened to match.
- If it excludes zero, the paper gives the share and its interval, and says that batches account for less than half only if the lower end of that interval is above 50%.
- If same-day differences of PFOS and PFOA are correlated, with an interval above zero, the argument that the two compounds move together only over time is withdrawn, and the new correlation is reported.

## B. Like-for-like model comparison (national data)

Out-of-fold predictions with the folds, seeds and settings of the national analysis, for boosting with (i) all predictors after the correction in C, (ii) only the predictors of the California model, (iii) only those of the French model. At the workload of the any-PFAS rule: missed exceedances minus those of the rule, and minus those of (i); average precision. For (iii) the rule and the predictors use the 11 PFAS measured in France. (ii) is repeated without entry points in California. 95% intervals from 2,000 bootstrap samples of systems.

**Reading.** If the gain of (ii) or (iii) over the rule has an interval below zero for a compound, "did not transfer" is supported for that model and compound. If not, the paper says that the gain depended on predictors not available elsewhere, or that this could not be separated from a failure to transfer.

## C. Correction of an error in the national predictors

The number of later samples is removed from all predictors. Where the censored random-effects model needs a number, it uses the sampling schedule of the national programme, known in advance from the source: three later samples for surface water, groundwater under its influence and mixed sources, one for groundwater. Rates by state and postal area use only first samples dated on or before the first sample being predicted. All national model results are recomputed with the same seeds and replace the old ones, whatever the direction; the average precision with undated rates is reported once for comparison.
