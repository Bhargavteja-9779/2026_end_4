<!-- Response to the final check, cycle 1 (reviewers 3, 4 and 10), 25 December 2026. AI-assisted internal review, not peer review. -->

# Response to the final check, cycle 1

Paths are relative to `Target_Journal_Submission/`. One small check was added (sampling dates, stage x16, `results/x_dates.json`). It tests no hypothesis, so it has no protocol, and Methods says it was added last. Every other change restates saved results. All numbers reach the text through placeholders. Supplementary is shortened to "Supp."

## Reviewer 3 (statistics)

**1. Wrong set of wells for "still at least 2 ng/L". Accepted.** The code follows protocol 11; the text was wrong. Results now says "all California wells whose first exceedance was not confirmed over all later samples (97 for PFOS, 128 for PFOA)": 74% (64 to 84%) and 78% (69 to 85%), exploratory. The Discussion and both protocol 11 rows of Supp. Table 29 are corrected; the rows give n (97 and 128; 77 and 88). A build assert and a new test tie wording and n to `results/x_within.json` and `x_agreement.json`.

**2. "Closest to the federal average". Accepted.** It now reads "Among outcomes independent of the first sample". With the first sample included, 7% and 12% were not confirmed (`x_within.json`, Supp. Table 3).

**3. "More than half" of the gain. Accepted.** Results: "An estimated 58% (95% CI 49 to 67%) of the national gain came from finding affected systems". The Discussion gives 58%.

**4. Five states. Accepted, more precisely.** Intervals reached zero in all three sensitivity analyses for PFOS and in two for PFOA. With nine PFAS measured, the interval for PFOA excludes zero (−2.6 to −0.2). The text says so, names the analysis with values below 4 ng/L as zero, and gives France PFOA there as −4.02 to −0.01. The Discussion adds "though not clearly for single compounds in the five states"; the abstract adds "less clearly, five states".

**5. Labels of planned tests. Accepted.** The trigger comparison is "planned as a description, not a test" (checked in protocol 5). Planned tests are called planned, with adjusted p: proposed method 0.43 and 0.73; model minus rule 0.96 for both compounds in California, 0.62 and 0.49 in France; French PFOA average precision 0.13; table for use by hand, PFOA, 0.82 and 0.68. Every failed test stays in the main text.

**6. "Did not transfer". Accepted.** "Was not confirmed elsewhere" in the abstract and Results; "was not confirmed in other programmes" in the cover letter.

**7. Supp. Table 24. Accepted.** France, PFOS: 5.8, 17.4 and 31.0%, above every target. Results now says "at all three targets".

**8. Methods pointer. Accepted.** Supp. Table 17 is named.

**9. Mean of the last two of four samples. Accepted.** Stated in Results.

**10. "At best". Accepted.** Added to the laboratory fees.

## Reviewer 4 (code)

**1. Wrong set of wells. Accepted.** See reviewer 3, item 1. The four-quarter values you computed (86 and 88%) are not used: they would be a new result. `independent_check_within.py` gives 72 of 97 and 100 of 128; its label now says "all later samples".

**2. "16% of pairs". Accepted.** Now "(averaged over wells; 9% of all pairs)". The header and legend of Supp. Table 15 say the same.

**3. Left-out states. Accepted.** The legend of Supp. Fig. 5 says that each state counts equally and gives the pooled values: 3.3, 7.4 and 17.3% (PFOS), 3.0, 6.6 and 16.4% (PFOA), below each target. The negative finding stays in the text.

**4. README and repository. Accepted.**
- `JOBS` is used in `experiments/matched.py`, `src/france.py`, `independent_check_models.py` and `independent_check_france.py`. Stage e14 was rerun with `JOBS=3`: the result file is byte-identical.
- `results/quick` is deleted and ignored by git.
- The README names the two files that no code rebuilds and describes their source. The population file was compared with EPA's file: identical for all 10,307 systems.
- `test_run_time` is skipped when the logs come from other hardware or settings. The README says about 20 seconds for the tests.

**5. Weak pointers. Accepted.** The legend of Supp. Table 8 has the four dollar values. The legend of Supp. Fig. 1 has the totals of systems and people.

## Reviewer 10 (editor)

**1. Sensitivity results. Accepted, one correction.** For PFOA in France the interval does not reach zero: it ends at −0.01. The table had rounded this to 0.0. Supp. Table 7 now shows two decimals for values that close to zero.

**2. Cost sentence. Accepted.** "Laboratory fees per later exceedance found are at best $4,300 to $8,200".

**3. Abstract. Accepted.** "This rule beat random visits in California, France and, less clearly, five states." 150 words.

**4. "Provisional". Accepted.** The Discussion now separates the two cases. Of first results just above the limit (up to 6 ng/L), 38 to 40% were not confirmed. After a non-detect, 4 to 9% exceeded later with other PFAS, against under 1% without. The abstract follows: "First results near the limit are provisional; other PFAS suggest retesting non-detects sooner."

**5. Sampling dates. Accepted.** EPA's page was opened: "sample collection from January 2023 through December 2025". In the file, 472 of 66,445 sampling events (413 sites) are later. We kept them and say so. Without them:

| | PFOS | PFOA |
|---|---|---|
| Sites | 25,840 | 25,837 |
| Not confirmed (%) | 22.2 | 24.9 |
| Missed (%) | 19.9 | 21.9 |
| Same decision (%) | 97.3 | 97.2 |

The largest change is 0.2 percentage points. `independent_check_us.py` gives the same values from the raw file.

**6. Median well. Accepted.** "8 to 9% over weeks, against 6 to 8% within a day with two analysis dates and 3 to 5% with one".

**7. Unfavourable model result. Accepted.** Added to Results: 2.7 percentage points (0.7 to 5.1), exploratory.

**8. Density. Accepted in part.** The 12 ng/L paragraph is one sentence; its intervals are in the legend of Supp. Fig. 2. The recalibration sentence is shorter; its 9.4% is in the legend of Supp. Table 24. It is not only a pointer, because the higher follow-up (22 to 51% of sites) is a cost readers need.

**9. Minor points. Accepted.** Circles and squares in Figs 2c, 3 and 4, and in Supp. Fig. 5. Fig. 4 moved up to the paragraph that first cites it, which removed the gap on page 9; the PDF has 25 pages. The cover letter says "one further later exceedance".

**10 to 13. Not resolved; only the authors can act.** Human checks, deposit and licences, declarations, and the status of both EPA proposals on the day of submission.

## Cut from the main text to make room

- Range of agreement in the other data sets (Table 1).
- "Nearly always after a first non-detect", added in round 10 (Supp. Table 4).
- Topic sentence and explanation of the two-sample result.
- Intervals for the any-PFAS miss rates (Table 2), the national model gain (Fig. 3b, Supp. Table 19) and the proposed method (Supp. Tables 17 and 28).
- Visits within systems, 13 against 24 (legend of Supp. Table 7).
- The four separate ranges of the robustness checks are now one (20 to 43%).
- In the Discussion: rates in the five states (Table 1), and one repeated citation.

## Tests

68 tests passed. Three are new (wells and their numbers, sampling dates, labels). Nine were updated for wording or layout; no check was dropped without a replacement for the new wording.
