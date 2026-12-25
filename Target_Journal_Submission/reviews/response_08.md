<!-- Response to review 08, 25 December 2026. AI-assisted internal review material, not peer review. -->

# Round 8: response to review_08.md

All eight points were valid. I accepted seven and partly accepted one. New analyses are exploratory and defined in protocol 11, committed alone (d5ca2ad) before anything was computed. Nothing else is committed or pushed. New numbers are in `results/x_within.json` unless noted.

**1. The any-PFAS gain may lie between utilities. Accepted.**
Most of the gain is between systems, but part remains within them.

| Data | Whole gain, either compound (points) | Within systems (95% CI) |
|---|---|---|
| National | 5.0 | 2.1 (1.5 to 2.7) |
| California | 3.5 | 1.6 (1.0 to 2.5) |
| France | 7.9 | 2.5 (1.2 to 4.0) |
| Five states | 0.9 | 0.3 (−0.0 to 0.6) |

- France, PFOA alone: 1.0 (−0.6 to 2.8), not shown. In the five states no interval excludes zero.
- Only 814 of 10,228 national systems had both flagged and unflagged sites. There the rule needs 13 visits per exceedance found, against 24 at random.
- The abstract, Results, Discussion, closing practices and Supplementary Table 6 now say this. The advice is mainly for programmes choosing among systems. It extends to a utility with other PFAS at only some of its sites, and the text says the five states showed no clear gain.
- Not done: a rule using PFOA or PFOS at sibling sites alone.

**2. The California headline is not the federal average. Partly accepted.**
- Table 1, the abstract and the Discussion now count values below 4 ng/L as zero. Not confirmed: 13% and 16% (PFOS, PFOA). Missed: 3% and 7%. As reported: 9% and 10%; 6% and 11% (Supplementary Table 2).
- "About half as large or smaller" no longer held. It now reads "about 40% lower" for not confirmed and "under a third" for missed.
- Methods states the zero rule: 141.903(f)(1)(iv), only for the running annual average. Sampling frequency uses reported values.
- Kept: Table 2 and planned test G1 use values as reported, because protocol 5 fixed that. The version with zeros is in Supplementary Tables 6 and 10.
- With zeros, the trigger still beats the any-PFAS rule in California (3.6 and 1.5 points) and the five states (1.9 and 3.7).
- Two results weaken, and the text says so. France, either compound, no longer excludes zero. Nor do single compounds in the five states against random follow-up.

**3. Season and trend unreported. Accepted.**
- Now in Results: season below 0.1%, trends about a quarter, 6% by chance (`results/x_mechanism.json`). Results notes that opposite seasons would cancel, and the Modesto example is qualified.
- Declared in Methods ("Departures from the protocols") and in a new "Reported late" column of Supplementary Table 25.
- My check of protocols 1 to 10 found missing results in every one. All are in the new Supplementary Table 28:
  - P1: error analysis
  - P2, P3: share sampled again; P3 also trend, season and misses at the French limit
  - P4: reversed decisions among top-ranked pairs
  - P5: two triggers alone; either compound
  - P6: unconfirmed sites with changed treatment
  - P7: single-later-sample shares; median change
  - P8: variance differences; 45-day correlation; restricted national models
  - P9: large-change difference; before/after values
  - P10: detection limits; Michigan raw/treated; overlap with UCMR 5; national rows without the six states

**4. "Contradicted" may mean 3.9 ng/L. Accepted.**
- In 74% (64 to 84) and 78% (69 to 85) of unconfirmed California wells, the later mean stayed at or above 2 ng/L. The Discussion says reversals there affect compliance more than the need to sample.
- Nationally, 72% and 71% of unconfirmed sites had no later reportable result (`e9_errors.json`). First results of 4 to 6 ng/L made up 71% and 69% of those not confirmed (`e1_disagreement.csv`).

**5. The two rates are expected to be similar. Accepted, after checking.**
- One later sample: 222 contradicted against 263 missed (difference 41, −3 to 87) for PFOS; 261 against 265 (4, −47 to 52) for PFOA. Results and Discussion say similarity is expected.
- Falls from above 12 to below 4 ng/L (20 of 294; 22 of 162) are described as too large for ordinary variation, with possible causes named.

**6. Averaging stated too broadly. Accepted.**
- The claim is limited to California wells.
- Near the limit, one quarter differed in 18% and 19% of wells, four quarters in 19% and 19% (`x_estimates.json`).
- Nationally, a second sample cut the share not confirmed (35 to 23%; 33 to 25%) but raised misses (21 to 26%; 25 to 32%; `x_extra.json`).
- The Discussion clause is replaced as the reviewer suggested.

**7. California first samples are not first looks. Accepted.**
One sentence in the limits paragraph, with new reference 47. I read the State Water Board page itself.

**8. Time gap not stated. Accepted.**
- Median gap is 182 to 184 days for both sources. The spread differs: 77% of groundwater but 29% of surface water samples fell within 150 to 213 days (PFOS).
- At equal time and concentration the difference is 5.6 (0.4 to 11.1) for PFOS and 4.8 (−2.0 to 11.2) for PFOA (Supplementary Table 4). The text calls the rest unexplained.

## Length and cuts
Start to end: Results 3,497 to 3,497 words, Discussion 1,063 to 1,062, abstract 150. Methods grew from 3,092 to 3,246.

**Moved to supplement captions:** joint PFOS–PFOA variation; the concentration above which most wells exceeded later.

**Cut from the main text, still in supplementary tables:** p-values for the model and the hand table against the first result; intervals of G1; range for local calibration.

**Cut from the text:**
- workload when calibrating on states
- the remark that pooled miss rates stayed below target
- the note that New Jersey's advantage was small
- "partly a value judgement" on the 12 ng/L trigger
- the Discussion remark that two disagreeing samples do not show which was closer to the annual mean (Results keeps a similar one)
- the Discussion remark that the model usually still ranked sites better
- the reference to Gao et al. (2026), to stay at 60

**Author-approved wording:** "A plausible cause" and the paragraph on removing trigger levels are unchanged. The statement on one later sample stays, with the symmetry clause added.

## Files changed
All under `/home/user/2026_end_4/Target_Journal_Submission/`.
- **New:** `supplementary/PROTOCOL_11_within_systems_and_federal_average.md`, `code/experiments/within.py`, `code/independent_check_within.py`, `results/x_within.json`, `results/experiment_logs/x14.json`, `tables/Table_S28.csv`
- **Code:** `code/experiments/suite.py`, `code/src/figures.py`, `code/tests/test_manuscript.py`, `code/README.md`
- **Results and tables:** `results/statistics.json`, `results/correction_before.json` (one old value added from commit c454139), Tables 1, S2, S4, S6, S10, S25
- **Manuscript:** `manuscript.md`, `build.py`, `cover_letter.md`, `submission_guide.md`, `author_verification.md`, and the built files. In `author_verification.md` I corrected reference numbers and added rows 5h, 17a and 17b with authors' cells blank. No figure changed.

## Experiments and tests
- **Experiment:** x14, full mode, about 19 s.
- **Independent check:** `independent_check_within.py`, without project code, reproduces the national and California point estimates it covers. It does not cover France, the five states or intervals. The US, states, trigger and coverage checks ran without error.
- **Tests:** 56 passed. Four are new. In existing tests I updated counts and three phrases that had been reworded or moved; no fact checked was dropped.
- **Build:** all PDFs were made. I viewed eight pages, at low resolution.

## Not resolved
- A within-system gain is not shown in the five states or for PFOA in France. A French management unit may hold several utilities.
- The PFOS difference between surface water and groundwater, and the falls from above 12 ng/L, are unexplained.
- The size of national falls below 4 ng/L cannot be known from UCMR 5.
- References 23 to 46 shifted by one, so earlier responses use old numbers.
