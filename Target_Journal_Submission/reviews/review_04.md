<!-- Round 4, code and match with the manuscript, 24 December 2026. AI-assisted internal review material, not peer review. -->

# Internal AI-assisted review, round 4: code and match with the manuscript

## 1. Claim
A first PFAS result often disagrees with later ones. Low reporting limits, or any PFAS detection where those are lacking, find missed exceedances better than equal random follow-up. Machine learning's gain does not transfer to independent data, and the disagreement is attributed mainly to changes in the water.

## 2. Comparison with accepted papers
nature.com returned 503 for papers 1, 6 and 19, so this rests on the journal profile only.

- **Paper 6, "Electrostatic fog harvesting, cross-study prediction"**: transfer failure is published as a result there. The like-for-like restricted models (`e14_matched_models.json`) support the same kind of finding here.
- **Paper 19, "Phosphate soft sensing and data leakage"** (abstract only in the profile): leakage is its subject. Here I found no remaining leakage in the national predictors.
- **Paper 1, "Inferring failure risk of on-site wastewater systems"**: it reports out-of-sample accuracy and says openly that ground truth is missing elsewhere. This paper has more external testing. Its weak point is the mechanism claim, not validation.
- **Paper 18, "Operational evidence standards for ML in wastewater treatment"** (a Comment): public code is found in 7.3% of studies. This code reproduces exactly, but the repository URL and DOI are still placeholders.

## 3. Problems

**1. The contrast between same-day results and results weeks apart comes from a small minority of wells. MAJOR**

*Location:*
- Abstract: "Same-day results agreed, even if analysed on different dates, unlike results weeks apart, suggesting the water changes."
- Results: "far smaller than for samples taken up to 45 days apart".
- Discussion: "results weeks or years apart did not."

*Evidence:* The published values (8% against 23% and 22%) are correct, but they are roots of mean variances. I recomputed from `california_records.csv.gz` with the project's own `pairs()` and the primary filter.

| | PFOS | PFOA |
|---|---|---|
| Share of 45-day variance from the top 5% of wells | 71% | 69% |
| Median well s.d., same day with two analysis dates | 7.7% | 6.4% |
| Median well s.d., 1–45 days | 8.4% | 8.6% |
| Difference in points (95% CI, 1,000 system bootstraps) | −0.3 to 2.8 | 0.8 to 4.0 |
| Same medians, wells with both kinds of pairs | 7.5% and 6.5% | 6.2% and 8.8% |
| Wells with both kinds where 45-day variance is larger | 49% of 90 | 70% of 73 |
| Pairs changing by more than 30%, two dates and 45 days | 2.3% and 9.0% | 2.3% and 9.5% |

For PFOS, the typical well varies no more over weeks than between two same-day analyses. What differs is a minority of large jumps. A wrong tap or a recording error could cause those as well as water could.

*Fix:*
- Add median-well s.d. and the share of large changes to `batches.py` and Supplementary Table 11.
- Say in Results: "The typical well varied little more over weeks than within a day; the difference came mainly from a small share of wells with large changes."
- Limit the abstract to: "Large changes were rarer between same-day results than between results weeks apart, which is consistent with changes in the water in some wells."
- Correct the Discussion in the same way.

**2. The "two analysis dates" pairs are mostly two different methods, and this is not stated. MODERATE**

*Location:* Results, "even when the laboratory had analysed them on different dates"; "It was no larger than with one analysis date (13% and 9%)"; Methods, "An eighth protocol…".

*Evidence:*
- `x_batches.json` → `two_dates.by_two_methods` is 488 of 529 PFOS pairs and 266 of 311 PFOA pairs. They are EPA 533 against 537.1.
- Only 41 and 45 pairs use one method. Supplementary Table 11 shows that row but never says the primary comparison is 92% and 86% cross-method. Date and method are therefore confounded.
- Three systems supply 56% (PFOS) and 53% (PFOA) of these pairs.
- "No larger" holds only across different wells. In the "wells with both" set, two dates vary more than one date: 7.8% against 7.1% (PFOS) and 8.1% against 6.2% (PFOA). For PFOA the variance difference excludes zero (`var_2_minus_1` 0.0027, 0.0005 to 0.0059). The text omits this.

*Fix:* State the cross-method share and the same-method counts in Results and in the table caption. Replace "It was no larger than…" with both comparisons, including the PFOA result.

**3. The weighted model comparison is not at equal workload. MODERATE**

*Location:* Supplementary Tables 9 and 10, weighted rows ("model, gradient boosting at that size"; "at equal workload"). Code: `external.py`, `compare()`, line `g = top(score, int(any_.sum()))`.

*Evidence:* The model gets the same unweighted number of points, but misses are then weighted. In France for PFOS, the model follows up 14.7% of weighted points and the rule 12.0%. At equal weighted workload the difference changes sign, from −0.8 to +2.1 points (−3.7 to 8.3).

| At equal weighted workload | Before | After |
|---|---|---|
| France, PFOA | −7.3 | −6.9 |
| California, PFOS | 0.4 | 0.3 |
| California, PFOA | 0.5 | 1.0 |

All intervals still include zero, so no conclusion changes.

*Fix:* When `wt` is given, choose the top-ranked points until their summed weight reaches that of the rule. Regenerate both tables.

**4. The French reader silently drops "<SEUIL" results. MINOR**

*Location:* `src/france.py`, `build()`, regular expression on `rqana`; Results, "Of 88 first results above it, 59% were not confirmed later".

*Evidence:* 5,816 results for the sum of 20 PFAS are coded "<SEUIL" (below threshold): 51 in 2024, 3,104 in 2025 and 2,661 in 2026. They fail the numeric pattern and disappear without a message. With these counted as zero, points rise from 4,709 to 6,324, first exceedances from 88 to 90, and unconfirmed from 59% to 60%. In the 2024 file no single compound was affected; I did not check single compounds in other years.

*Fix:* Map "<SEUIL" to a non-detect, print counts of any other unparsed values, and update 88 and 59%.

**5. The direction test assumes independent consecutive changes. MINOR**

*Location:* Results, "clearly less in 7%, both more often than chance allows (p = 0.0005 for the spread…)".

*Evidence:* Consecutive differences share a sample. Lag-1 autocorrelation is about −0.23 (nitrate) and −0.29 (PFOS). The free permutation in `mechanism()` ignores this. With circular shifts the spread stays significant (p = 0.002, 500 draws). The PFOS negative share alone does not (3.8%, p = 0.16); the PFOA one does (p = 0.002).

*Fix:* Use circular shifts within wells. Claim significance for the spread only, not for each direction.

**6. All five-state points are coded as "not groundwater". MINOR**

*Location:* `states.py` sets `typ='mixed'`, so `table()` gives `gw = 0` everywhere, while 74% of national points are groundwater. Methods mention source water being left out only for France.

*Evidence:* Dropping `gw` changes pooled model misses from 4.1% to 4.5% (PFOS) and leaves 4.4% (PFOA), using three seeds and one pooled model that excludes all five states. The conclusion does not change.

*Fix:* State it in Methods, or drop the predictor for the states.

**7. The reporting-limit robustness test is partial. MINOR**

*Location:* Methods, "raised the reporting limit at prediction time".

*Evidence:* `_rob()` in `suite.py` censors only the index sample. Sibling results and location rates keep the 4 ng/L limit, so the loss is probably understated.

*Fix:* Say so, or censor sibling results too.

**8. "Each of the next four quarters" can include results less than 30 days after the first. MINOR**

*Location:* Table 1; `estimate()` in `external.py`, `l.between(1, 4)`.

*Evidence:* This affects 11 of 776 wells for PFOS.

*Fix:* Apply the 30-day rule or note the exception.

**9. README run time. MINOR**

"About 23 minutes" does not match the logged stage times, which sum to about 54 minutes. Correct it.

## 4. Checked and sound

**Runs** (in the clone, at most three workers):
- Tests: 36 passed.
- I reran 22 of 26 stages in full mode: e1, e2, e4, e6, e8, e9, e11–e14 and x1–x12. Every value equals the saved result (maximum difference 0).
- All CSV tables regenerate identically, and so do all PNG figures.
- Six independent checks run from raw files (US, states, batches, trigger, France, treatment) agree with the paper.

**Numbers traced.** `build.values()` reproduces all stored text values from result files; the only one it does not return, `min_sys`, is filled later in `main()`. Checked individually:
- 26,098 points and 10,228 systems; 1,678 and 1,596 first exceedances; 1,625 and 1,532 later ones.
- 22% and 25% not confirmed; 20% and 22% missed.
- National misses of 16.3, 13.6 and 9.9% (Table 2); 36% and 27% with no later reportable result.
- California differences −2.4 and −5.9; federal trigger misses 3.3 and 2.9%; next four quarters 9 and 10%.
- French misses 13.1 and 8.2%, against 22.0 and 14.3%.
- Nitrate correlations 0.29 and 0.27; 88% of variance; 1,614 wells.
- Typed by hand: 1,991,977 rows, 10,313 systems and 150 split events are correct. "731 entry points" came out as 722 to 731, depending on which compounds are used; define it.

**Code.** Units, date parsing, California name filters, index and later-sample ordering, dated location rates, grouped folds, risk-control threshold, Holm adjustment and bootstrap p values match the Methods.

**Not checked:**
- Stages e3, e5, e7 (long) and e10 (timing) were not rerun.
- `independent_check_models.py` was not run.
- The raw five-state export is not in the raw folder, so that table was tested only from the processed file.
- The three journal papers could not be opened.

## 5. Recommendation
**Major revision**, limited in scope: the numbers reproduce exactly and the follow-up findings stand, but the abstract's evidence that the water changes rests on a minority of wells and on an undisclosed method difference.

My check scripts are in `/tmp/claude-0/s/451418284574/scratchpad/r4/my/` (`b.py` and `c.py` for problems 1, 2, 5 and 8; `d.py` for 6; `g.py` for 3; `k.py` for 4). I ran everything in the clone and wrote nothing to the original folder.
