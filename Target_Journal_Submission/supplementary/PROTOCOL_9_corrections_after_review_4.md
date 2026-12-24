# Protocol 9: typical and large changes in wells, and corrections after an internal review

Date: 24 December 2026. Committed before the calculations below were run in this project. Everything here is exploratory. It follows from an internal, AI-assisted review that had already seen the results.

**Already seen.** All results of protocols 1 to 8, and these numbers computed by the reviewer:
- the median standard deviation over wells (same day with two analysis dates 7.7% for PFOS and 6.4% for PFOA; 1 to 45 days apart 8.4% and 8.6%; difference −0.3 to 2.8 and 0.8 to 4.0 points);
- the share of the 45-day variance held by the top 5% of wells (71% and 69%);
- the share of pairs that differ by more than 30% (two dates 2.3% for both compounds; 45 days 9.0% and 9.5%), and by more than a factor of two within 45 days;
- the same medians in wells with both kinds of pairs, and that most pairs with two analysis dates were analysed by two methods;
- the direction test with circular shifts (400 and 500 draws); the weighted model comparison at equal weighted workload; the five-state misses without the groundwater predictor; the French limit with "<SEUIL" counted as zero.

**Also seen, structure only.** Every value that the readers cannot turn into a number, in all raw files. Single PFAS in France: "TRACES" (33, all in 2025), "N.M." and "?" (not measured or no value). Sum of 20 PFAS: "<SEUIL" (5,816, which the ministry's own numeric column gives as 0), "N.D." (1), "N.M." and "?". Five states: 35 Michigan results marked "Unknown" with neither a concentration nor a limit, which had been read as non-detects. California and the two national files: none.

Not yet seen: anything marked **new** below.

## A. Typical wells and large changes (California wells)

Pairs, classes and versions as in protocol 8, part A1.
- **Typical well:** the median over wells of the well's mean variance, as a standard deviation. **New:** the same for every class of time between samples in Fig. 4a.
- **Concentration:** share of the summed well variances held by the 5% of wells with the largest (number of wells rounded to the nearest whole number, at least one).
- **Large change:** two results that differ by more than 30% (absolute log ratio above log 1.3). Share of pairs. **New:** the share averaged within wells and then over wells, with its interval, for all three classes, and the difference between classes.
- 95% intervals from 2,000 bootstrap samples of systems, drawn jointly for all classes.

**Reading, fixed now.**
- Whatever the result, the comparison of same-day results with results weeks apart leaves the abstract. The date of analysis and the method cannot be separated in it. The test with nitrate and conductivity, fixed in protocol 3, may take its place.
- If the interval for the typical well includes zero for a compound, the paper says that the typical well varied no more over weeks than within a day for that compound.
- Results may say that large changes were rarer within a day only if the interval of the new well-averaged difference (45 days minus two analysis dates) excludes zero for both compounds; and it must also give the share for one analysis date.
- The share of pairs by two methods and the numbers by one method are given with the comparison.

## B. Direction of the relation with nitrate

Consecutive changes in a well share a sample, so they are not independent. Free permutation is replaced by circular shifts of the nitrate changes within each well (uniform over all shifts, including none), 2,000 draws, seed 0. Only the spread of the correlations is tested. The shares of wells beyond the 2.5th and 97.5th percentile of the shifted correlations are descriptive.

## C. Corrections of planned or earlier analyses

Old and new values are both reported.
1. **Weighted comparison of model and rule** (California and France): points are followed up in order of predicted probability until their summed weight reaches that of the rule. The unweighted comparisons do not change.
2. **French values.** For the sum of 20 PFAS, "<SEUIL" and "N.D." count as zero. This departs from protocol 3, which dropped all text without a number. For single PFAS that rule stays, because the planned tests rest on it. **New:** the planned French tests F1 to F3 are repeated with "TRACES" counted as a non-detect.
3. **Five states.** The 35 results without concentration or limit are left out. The groundwater predictor is left out of the model, because the source of the water is not recorded.
4. **Raised reporting limit** (robustness): the limit now applies to first results of other entry points of the system as well as to the entry point's own. Location rates come from the national programme and keep their limit. **New.**
5. **Next four quarters** (California): results less than 30 days after the first are left out, as in every other outcome. **New.**

## D. Records left out

Every reader counts the records it reads by what became of them: number, non-detect, or left out with the reason. The counts are saved, and a test fails if a value that cannot be read is not counted.
