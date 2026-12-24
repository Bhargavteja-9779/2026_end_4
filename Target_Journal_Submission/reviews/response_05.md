<!-- Response to review 05, 24 December 2026. AI-assisted internal review material, not peer review. -->

# Response to internal review 5

I committed protocol 10 (exploratory) alone as `8a454bd`, before any calculation. It fixes how each possible outcome changes the wording. The planned test G1 keeps its result. New numbers are in `results/x_coverage.json` unless stated.

**1. Unmeasured PFAS counted as not detected: accepted. The suspected bias in the trigger test was not found.**
- **Coverage:** four or more of the 13 PFAS were missing from 36% of California first samples and 97% in the five states. Half of New Jersey's first samples had only PFOS, PFOA and PFNA. France is complete for its 11 PFAS (new Supplementary Table 9).
- **G1 in the 3,968 California wells with all 13 measured:**
  - PFOS −0.50 points (−1.57 to 0.34)
  - PFOA −1.00 (−2.29 to 0.09)
  - either compound −0.96 (−2.06 to −0.01)
- **Cause:** ignoring the four PFAS most often missing (PFBA, PFPeA, PFPeS, 6:2 FTS) in the same wells gave −1.02 for either compound. The choice of wells explains the change, not the missing PFAS.
- **Trigger against the any-PFAS rule:** among these wells the PFOA interval reaches zero (2.4, 0.0 to 5.0).
- **Five states:** with eight PFAS measured, the any-PFAS gain over random points includes zero for PFOS and for PFOA alone (Supplementary Table 6).
- **Model against rule in the complete wells:** the model missed more exceedances (PFOS +2.7, 0.7 to 5.1; PFOA +1.6, 0.0 to 3.6). Missing PFAS therefore do not explain why its gain failed to transfer.
- **Text:** zero-filling is now stated in Results, Methods and the Table 2 caption.

**2. Trigger comparison not weighted: accepted.** Weights use results as reported, with a 2 to 4 ng/L category, and are re-estimated in each bootstrap sample (new Supplementary Table 10).

| Weighted | Trigger misses, PFOS / PFOA | Any PFAS minus trigger, PFOS / PFOA | G1, either compound |
|---|---|---|---|
| California | 4.6% / 3.8% | 4.3 (2.6 to 6.1) / 2.3 (0.8 to 3.8) | −0.37 (−0.98 to 0.11) |
| France | 19.3% / 14.3% | 0.3 (−5.1 to 4.6) / 1.9 (−0.8 to 5.2) | −2.7 (−6.6 to 0.3) |

**Claim changed (points 1, 2 and 6).** "No confirmed benefit" is now "unresolved" for both California and France, in the abstract, Results, Discussion and cover letter. The reviewer proposed keeping it for California. The rule fixed beforehand did not allow that, because one Californian interval excludes zero, though only just, and not once weighted.

**3. Exclusions and limits: accepted.**
- Counts of records left out are in Methods. They moved the first sample at 256, 76 and 9 points (California, five states, France), with little effect.
- 85 to 100% of first non-detects had a limit of 2 ng/L or less (Supplementary Table 25).
- Exceedances missed by the trigger after a non-detect with a limit above 2 ng/L or not given: 8 of 40 in California, 7 of 56 in France, 13 of 39 in the five states. The last is in the main text.
- Leaving those points out can only lower the misses, and the table says so.

**4. Concentrations explain much of California's lower rate: accepted.**
- At national concentrations, California's unconfirmed shares are 17.7% (PFOS) and 23.3% (PFOA).
- The remaining difference from the national share is −4.6 points (−8.6 to −0.6) for PFOS and −1.6 (−5.9 to 2.8) for PFOA.
- France stays higher than the national share, by 17.7 and 18.5 points. One French concentration band holds only 8 points.
- The groundwater explanation is gone, and the abstract notes the higher first exceedances. Details are in Supplementary Table 2.

**5. Raw and treated water: partly accepted.**
- Sample Type is empty in Massachusetts and New Jersey, and holds only codes such as RT and SP in Vermont and Illinois. Only Michigan labels raw and treated water.
- Michigan has 244 raw and 141 treated points, with 5 to 29 later exceedances per compound and type, too few for a comparison. Keeping the types apart changes the pooled five-state results little.
- EPA's caution is cited from its January 2026 metadata, whose relevant passages I read in the saved copy. It is added to the existing reference, so the count stays at 60. Single states now come before the pooled result.

**6. Missing planned descriptive results: accepted.**
- For either compound in France: −2.1 points (−3.9 to −0.5), 22 exceedances in 1,087 extra points. In California: −0.3, 7 in 434.
- France at its own limits against random points: −2.9 and −2.1 points (`x_france.json`; Supplementary Tables 11 and 12).

**7. "Independent sources": accepted.**
- It now reads "separate monitoring programmes"; the section title and cover letter are changed to match.
- 57% of California wells and 43% of five-state points belong to systems also in UCMR 5.
- Without California, no national share moves by a full point. Without all six states, PFOA not confirmed rises from 24.9% to 26.9% (Supplementary Table 2).

## Author-approved wording
"A plausible cause is", "(usually one)", the early one-later-sample statement and the paragraph on trigger removal are unchanged. The sentence before "A plausible cause" lost "hint at where the disagreement comes from".

## Files changed
- **New:**
  - `code/experiments/coverage.py`, `code/src/limits.py`, `code/independent_check_coverage.py`
  - three `*_limits.csv.gz` files and `michigan_types.csv.gz` in `code/data/processed/`
  - `results/x_coverage.json`, `results/experiment_logs/x13.json`
  - `tables/Table_S9.csv` and `Table_S10.csv` (new content)
- **Changed:**
  - `code/`: the three external readers, `figures.py`, `suite.py`, `tests/test_manuscript.py`, `README.md`
  - `manuscript/`: `manuscript.md`, `build.py`, `cover_letter.md`, `submission_guide.md`, `author_verification.md` (new row 5g, one section title, one table number)
  - `results/statistics.json`, Supplementary Tables 2, 6, 11, 12 and 25, and the built documents
- **Renumbered:** old Supplementary Tables 9 to 24 are now 11 to 26. I used `git mv`, so these renames are staged.

All paths are under `/home/user/2026_end_4/Target_Journal_Submission/`.

## Runs and tests
- Stage `x13` ran in full (2,000 bootstrap samples). The state, California and French readers were rerun; their point tables came out identical.
- The new independent check reproduces the unweighted estimates I compared. Its simpler weighting gives close trigger misses: 4.8% and 4.0% in California, 18.9% and 15.0% in France. `independent_check_trigger.py` also agrees.
- All 46 tests pass and the PDFs were built. Two phrase checks for the trigger claim now test the new wording.

## Not resolved
- **Length:** the main text still grew, although I cut other passages. Results went from 3,181 to 3,250 words, Methods from 3,105 to 3,296, and Discussion from 1,179 to 1,195. The Introduction fell from 961 to 937.
- **Removed from the text to make room:** the PFBS ratio, the median fold change, the trend and season shares, the result for other California points (still in Supplementary Table 12), and the share of missed points with no PFAS detected.
- **Gain from other PFAS:** few exceedances were found in the extra points (7 in California, 22 in France), so the present data cannot settle it.
- **Limits not recorded:** Michigan gives none; New Jersey and France give none for detected results.
- **State export:** it still exists only at `/tmp/claude-0/s/451418284574/scratchpad/st/epa/states.csv.gz` and needs a permanent place.
- **Checks not rerun:** the national, French, five-state, treatment, batch and model scripts. The data they check did not change.
- **Layout:** I looked at some Supplementary Information pages and one manuscript page, not every page.

## Added by the coordinator after checking

The EPA export for the five states is now stored in `code/data/source/epa_states_export.csv.gz`, and the README names it. `independent_check_states.py` was run on it and agrees with the paper.
