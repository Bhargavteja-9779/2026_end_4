<!-- Round 5, datasets, generalization and robustness, 24 December 2026. AI-assisted internal review material, not peer review. -->

# Internal AI-assisted review: datasets, generalization and robustness

## 1. Claim
A first PFAS result above 4 ng/L is often contradicted later, and first results often miss later exceedances, in US national data and, to differing degrees, in Californian, five-state and French data. Following up any PFAS detection beats equal random effort where reporting limits are near 4 ng/L. With lower limits the 2 ng/L federal trigger misses fewer, other PFAS add "no confirmed benefit", and the model's gain does not transfer.

## 2. Comparison with accepted papers
- **No. 1, Inferring failure risk of on-site wastewater systems** ([link](https://www.nature.com/articles/s41545-024-00417-3)) infers to other states and names the lack of ground truth there as a limitation. Here outcomes exist in every external data set, which is stronger.
- **No. 2, ML and drinking water quality in Ethiopia** ([link](https://www.nature.com/articles/s41545-023-00272-8)) applies its model to other survey waves whose results "cannot be assessed against any 'truth'". This manuscript exceeds that.
- **No. 6, Electrostatic fog harvesting** ([link](https://www.nature.com/articles/s41545-026-00680-6)) separates within-curve, held-out-curve and cross-study prediction, so readers know which shift each test covers. Here several shifts are mixed (raw or treated water, analytes measured, concentration mix, resampling), and two are not disclosed (problems 1 and 3).

The external evidence exceeds the journal's norm. The problems below concern comparability.

## 3. Problems

**1. PFAS that were not measured are counted as not detected, and this is not stated.**
- **Location:** Results, "other PFAS are thus a substitute for a low reporting limit"; Abstract, "other PFAS added no confirmed benefit"; Methods, "all laboratory results for the same 13 PFAS".
- **Evidence:**
  - `code/experiments/external.py`, line 23, sets missing index values of the other PFAS to 0. The rules, the trigger test and Supplementary Table 8 all use this. I found no mention of it in the paper.
  - PFBA, PFPeA, PFPeS and 6:2 FTS are in EPA Method 533 but not in 537.1 ([EPA table, December 2019](https://www.epa.gov/sites/default/files/2019-12/documents/table_of_pfas_methods_533_and_537.1.pdf)). Early California samples and many five-state samples may therefore lack them.
  - `reader_counts.json`: California has 177,274 PFOS and PFOA records (88,637 per compound) but about 76,000 per compound for the other 11. If the gap lies in those four, each is missing from about 39% of samples. Index samples are the earliest, so their gap may be larger.
  - French coverage looks complete (380,704 records for 11 PFAS, against 34,588 for the sum of 20).
  - The gain from other PFAS is largest in France and smaller in California and the five states. This is the pattern unmeasured compounds would produce.
- **Severity:** major. The error pushes the trigger test towards "no benefit" in California.
- **Exact fix:**
  - Report the share of index samples in which each of the 13 PFAS was measured, by data set and year.
  - Repeat Table 2, Supplementary Table 6 and the trigger test (G1) on index samples with all 13 measured (11 in France). Label this exploratory and report it whatever it shows.
  - State the zero-filling in Methods.

**2. The trigger comparison is not corrected for who gets a second sample.**
- **Location:** Results, "the federal trigger missed 3.3%…"; Table 2 ("State and French shares are unweighted"); Abstract.
- **Evidence:**
  - `trigger.py` contains no weights. Weighting was applied only to tests C1 to C3.
  - Those weights use index results censored at UCMR 5 limits (`ipw` receives the censored table). They cannot reflect extra resampling after a 2 to 4 ng/L result, which is what separates the two rules.
  - Resampling is very uneven: in France 28% of points with nothing detected against 50% after PFOS; in California 62% against 85%.
  - Weighting mattered elsewhere: French misses rose from 13.1% to 22.1%, and the gain over random follow-up from 8.9 to 12.7 points.
  - French G1 for PFOS is borderline (−2.1, −3.9 to −0.4, adjusted p = 0.06), so weighting could move it either way. My inference is that California's PFOS advantage for the trigger (4.1 points) would survive, but PFOA (2.2, 0.8 to 3.6) is less certain.
- **Severity:** major.
- **Exact fix:** estimate weights from results as reported, including a 2 to 4 ng/L category. Give weighted trigger misses, the difference between rules, and G1 for California and France. Re-estimate the weights within the bootstrap.

**3. Exclusions and reporting limits are not described.**
- **Location:** Methods, "non-detects set to zero"; Table 2, "Reporting limit needed (ng/L)"; Supplementary Table 23, "usually 1 to 2 ng/L".
- **Evidence:**
  - The readers drop PFOS and PFOA non-detects with a limit above 4 ng/L: 1,034 records in California, 1,609 in the five states and 2,462 in France. The five states also lose 2,721 records without a single sampling point. These appear in `reader_counts.json` and partly in Protocols 2 and 3, but not in the paper.
  - Dropping only non-detects can move the index date and raise detection rates.
  - Non-detects with limits between 2 and 4 ng/L are kept as "below trigger", although such a result does not show that. This would inflate the trigger's misses.
- **Severity:** moderate.
- **Exact fix:** state the exclusions with counts. Give the share of index non-detects with a PFOS and PFOA limit of 2 ng/L or less, by data set. Repeat the trigger row on that subset.

**4. California's lower contradiction rate is largely a difference in concentrations, not steadier wells.**
- **Location:** Results, "probably reflects the wells more than the yearly average"; Discussion, "perhaps partly because groundwater changed less than surface water".
- **Evidence:**
  - I standardized California to the national index concentrations, using three bands from Supplementary Table 8 (4 to 6, >6 to 12, >12 ng/L; suppressed cells left out).

| Not confirmed (%) | National | California | California, national mix |
|---|---|---|---|
| PFOS | 23.5 | 11.4 | about 18 |
| PFOA | 25.9 | 17.5 | about 25 |

  - About half of the PFOS gap and most of the PFOA gap disappear. In California 437 of 898 first PFOS exceedances were above 12 ng/L, against 360 of 1,678 nationally.
  - National groundwater alone still gives 17.5% and 22.0% (Supplementary Table 4), so source type does not explain the gap.
  - The manuscript already standardizes groundwater against surface water, but not programme against programme.
  - France differs in kind: above 12 ng/L only 78% were confirmed for either compound (`x_france.json`), so concentration mix is not the main reason there.
- **Severity:** moderate. It changes an interpretation, not the main result.
- **Exact fix:** add concentration-standardized shares with intervals for all programmes. Replace the "groundwater changed less" explanation. In the Abstract, note that Californian first exceedances were higher.

**5. Raw and treated water in the five states could probably be separated.**
- **Location:** Discussion, "The records from the five states mix raw and treated water".
- **Evidence:**
  - EPA's dictionary for this file defines Sample Type as "Type of water sampled (finished water, purchased water, treated, untreated)" ([metadata, January 2026, p. 10](https://echo.epa.gov/system/files/PFAS_Analytic_Tools_Metadata_2026-01-15.pdf)).
  - `states.py` reads this field, uses it to drop field blanks, then overwrites it with "mixed". Results of different types from one point and day would be averaged.
  - EPA also warns (p. 9) that "the information in this file should not be compared across state boundaries". The paper pools the states and does not cite this.
- **Severity:** moderate.
- **Exact fix:** tabulate Sample Type by state. Where it is filled in, keep types apart and repeat the five-state rows for untreated and for finished water. If it is mostly empty, say so. Cite EPA's caution and lead with state-level results.

**6. A planned descriptive result that is less favourable to the null is missing.**
- **Location:** Results, "did not pass its planned test".
- **Evidence:**
  - Protocol 5 promises results "per compound and for either compound" and extra points per additional exceedance, "whatever the result".
  - `x_trigger.json` holds, for France and either compound, −2.1 points (−3.9 to −0.5), unadjusted p = 0.010, with 22 exceedances found in 1,087 extra points (about one in 49). California gives −0.3 (−0.8 to 0.1), 7 in 434.
  - I found neither in the text or supplement. The French rule-against-random result at French limits (−2.9 and −2.1 points), planned in Protocol 3, is also absent.
- **Severity:** moderate.
- **Exact fix:** add a supplementary table with these rows, marked descriptive. Keep the planned null result as it stands. Limit "no confirmed benefit" to California, and call France unresolved.

**7. "Three independent sources" is slightly too strong.**
- **Location:** Discussion, "Three independent sources of data".
- **Evidence:** Protocol 2 says that some California systems are also in the national data. The paper says only that training excluded California. The five states are also covered by UCMR 5.
- **Severity:** minor.
- **Exact fix:** write "separate monitoring programmes". Report the overlap in systems, and national shares without California.

## Which missing checks matter

**Could change a conclusion**
- Index samples with all PFAS measured (problem 1), for "other PFAS added no confirmed benefit".
- Weighted trigger comparison with uncensored weights (problem 2), for the same claim and for the size of the trigger's advantage.
- Concentration standardization (problem 4), which already changes the explanation of the Californian result.

**Useful, unlikely to reverse anything**
- Trigger rows restricted to limits of 2 ng/L or less.
- Five-state rows by sample type.
- National shares without California.

**Not needed:** more learners, more thresholds, or other substitution values for national non-detects. Zero follows the federal rule, and thresholds of 5 to 12 ng/L were tested.

## 4. Checked and not checked

**Sound**
- Table 2 and trigger figures match `x_trigger.json`; Table 1 matches the California, France and national result files where I compared them.
- Censoring is applied to index and later results alike in Table 1, and the native outcome in Table 2 is disclosed.
- California is excluded from training.
- French handling of traces is tested and harmless.
- The any-PFAS rule against random follow-up holds with weights in California and France.
- The non-transfer of the model is fairly stated, including the open French PFOA case.

**Not checked**
- The compressed data tables could not be opened with my tools. Missing-analyte shares for index samples, limits by sample and how completely Sample Type is filled in are therefore unknown; the 39% figure is an inference from record totals.
- I ran no code. The standardization was done by hand from rounded percentages and has no interval.
- Journal papers were searched in the saved copies, not read in full.

## 5. Recommendation
**Major revision:** the core disagreement rates and the any-PFAS rule at 4 ng/L are well supported, but the claim that other PFAS add nothing beyond the federal trigger rests on data where unmeasured compounds count as absent and resampling is uncorrected.
