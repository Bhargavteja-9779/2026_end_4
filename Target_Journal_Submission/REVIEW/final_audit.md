# Final audit

Date: 24 December 2026 (replaces the audit of 22 December). The audit and the eighteen reviews were done by the same AI system that produced the work. They do not replace reading by the authors or by an independent colleague.

## 1. Claims and evidence

| Claim | Evidence file | Strength |
|---|---|---|
| 22% (PFOS) and 25% (PFOA) of first exceedances are not confirmed; 20% and 22% of later exceedances are missed | `results/e1_summary.json` | Strong for these data. The outcome is itself measured from few samples |
| Treatment does not explain the disagreement: 21% and 23% not confirmed where none was ever reported | `x_treatment.json`, Supplementary Table 19 | Strong; recalculated independently. Relies on what utilities report |
| Surface water: 35% and 34% not confirmed; groundwater: 17% and 22% | `e13_source_water.json`, Supplementary Table 8 | Strong as description. Adjusted gap clear for PFOS only |
| Co-occurring PFAS, siblings and location improve prediction over the index result | `e2_statistics.json`, `e3_ablation.json` | Strong |
| The proposed CRE-informed boosting brings no gain | `e2_statistics.json` | Strong negative result; slightly worse than plain boosting for PFOS |
| Any-PFAS follow-up halves misses and beats equal random effort | `e11_matched_workload.json`, `e12_rule_checks.json` | Strong in size and in all subgroups, exploratory nationally, **confirmed** in California under a protocol fixed in advance |
| The rule also beats random follow-up in 6,252 California wells and in five other states pooled | `x_confirmatory.json`, `x_states.json` | Strong in California; modest in size in the five states (2.3 and 1.1 points) and clear on its own only in Massachusetts |
| The rule beats random follow-up at 6,005 French sampling points (8.9 and 6.0 points) | `x_france.json` | Strong; fixed in advance; holds with weighting and at French reporting limits |
| Federal trigger levels (2 ng/L) miss fewer exceedances than the any-PFAS rule where laboratories report that low | `x_trigger.json`, Table 2 | Strong in California and the five states (there at a higher workload); not clear in France. **Limits the use of our rule** to results that stop at about 4 ng/L |
| Other PFAS add to the federal trigger | `x_trigger.json` | **Not confirmed** (adjusted p 0.06 to 0.76) |
| The US model ranks French points better than the first result | `x_france.json` | PFOS yes; **PFOA not confirmed** (p = 0.14) |
| The model's gain over the rule does not transfer | same files | Strong in California, where intervals exclude gains above about one point; in France a gain for PFOA of up to five points cannot be excluded |
| Table 3 ranks points better than the first result alone in independent data | `x_practice.json` | PFOS yes, in both places; **PFOA no**. Predicts about a third too many PFOA exceedances in France |
| Local calibration restores average risk control in France | `x_practice.json` | Holds on average; single draws of 20 units range widely and the workload is high |
| Nitrate shows when to test again | `x_practice.json` | **Not confirmed** (adjusted p = 0.10); the earlier suggestion was withdrawn |
| Changes in PFAS go with changes in nitrate and conductivity | `x_mechanism.json` | Fixed in advance and clear, but moderate in size (0.19 to 0.29). It points to changing water and does not prove a cause |
| Between-date change exceeds same-day variation by about three times | `x_estimates.json` | Strong for California wells near or above the limit; laboratory drift cannot be excluded |
| Averaging more recent samples does not improve decisions in regularly monitored wells | `x_estimates.json`, `x_extra.json` | Moderate; the national data show a small gain, clear for PFOS only |
| Systems where all later exceedances were missed serve 9.2 million people | `x_population.json` | Descriptive; whole-system populations |
| Boosting misses about three points fewer at equal effort | `e11_matched_workload.json` | Moderate nationally; **not confirmed** on independent data |
| Miss rates can be set for new systems | `e4_risk_control.csv` | Strong on average, not for each system. Transfers to California; **fails for PFOS in France** (17.4% at a 10% target) |
| Control is close to target in a later period | `e6_temporal.csv` | Moderate; single splits range from 5 to 12% at a 10% target |
| Control fails on average over unseen states | `e5_state_risk.csv` | Strong |
| An any-sample trigger at 12 ng/L rises 1.8 to 1.9 times from one to four samples | `e8_trigger.json` | Strong; direction true by definition |

## 2. Citations

- 60 references, all cited. 45 were built from Crossref records. The other 15 are official documents, registry deposits, preprints or proceedings without a Crossref record, entered by hand.
- Confirmed in this audit: Federal Register 89, 32532-32757 (Federal Register API); Holm 1979, volume 6, pages 65-70 (OpenAlex); authors of the three 2026 deposits (DataCite).
- Statements about the nearest studies were compared with abstracts or registry records. The statement about Hall et al. was checked in the full text.
- All references with a DOI registered at Crossref were checked for retractions on 23 December 2026: none. One (TRIPOD+AI) has a published correction. Each statement was compared with the abstract, or with the full text for the two npj Clean Water reviews; one citation that did not support its sentence was replaced and two were reworded. Abstracts were not available for some methods references.

## 3. Consistency

- Results numbers in the manuscript are filled from result files when it is built; a test fails if a decimal result is typed by hand. Build checks enforce the wording of several claims (for example "above the target in 5 of 6 cases").
- Automatic checks cover the abstract (limit 150 words), title length, number of references and figure citations.
- Every page of the manuscript, supplement and cover letter was viewed after rendering.

## 4. Reproducibility

- National stages e1 to e13: run from start to finish in a fresh clone on 22 December 2026; every result, table and PNG figure matched exactly. **On 23 December an independent recalculation found an error in the national sample table** (see section 4a). All stages were then repeated in the working copy. They were then run a second time from start to finish in a fresh clone, all stages e1 to e13 and x1 to x7: every result, table and PNG figure matched exactly. Only run times, file timestamps and PDF dates differed.
- External stages x1 to x4: run in a second fresh clone on 23 December 2026 from the processed tables in the repository. Every result file, table and PNG figure matched exactly; only run times and PDF timestamps differed. Supplementary Tables 9 to 11 were rearranged afterwards from the same result files.
- The California point table was rebuilt from the state's raw files and matched. The five-state table can be rebuilt only after exporting the file by hand from EPA's website.
- Stages x5 and x6: run in a third fresh clone on 23 December 2026 together with x1 to x4, all from the processed tables in the repository. Every result file, table and PNG figure matched exactly; only run times and PDF timestamps differed. The French table was built once from the raw files, whose checksums the script prints; it has not been rebuilt on another day, and the ministry replaces the current year's file every month.
- Stage x7: run in a fourth fresh clone on 23 December 2026 with x5 and x6; every result file, table and PNG figure matched exactly.
- 25 tests pass, including checks that later samples cannot influence the external predictors and that training excludes California.
- Not tested: a new installation from `requirements.txt` on another computer.

## 4a. Error found and corrected

`code/independent_check_us.py` and `code/independent_check_france.py` recalculate the main counts from the raw files with the standard library only. France agreed. The United States did not: in 150 sampling events some PFAS had been collected on another date, 37 to 1,084 days apart, and the table gave the whole event its earliest date, so some later results entered the first sample. This contradicted the statement in the paper that only information available at the first sample was used. One facility with the identifier "NA" had also been dropped. After correction both calculations agree exactly (PFOS 26,098 points, 1,678 first and 1,625 later exceedances; PFOA 26,095, 1,596 and 1,532).

Effect: 105 of 342 numbers in the text changed, nearly all in the last digit. Two findings changed: the proposed model is now slightly worse than plain boosting for PFOS, and the gain from a second sample is no longer clear for PFOA. All confirmatory tests in California and France kept their outcome. The leakage test had compared rows instead of dates and could not see the error; it now compares dates.

## 4b. Second round of independent checks

`code/independent_check_states.py` recalculates California, the five states and the nitrate test from the original files. All values agree exactly with the paper. A stage x8 was added after the fresh-clone run: it only describes the data sets and gives the intervals in Fig. 1b.

## 5. Rejection risk

| # | Risk | Evidence | Severity | Mitigation | Fixed? |
|---|---|---|---|---|---|
| 1 | Scope: read as a US policy study | The rule and most data are from the US | Medium (was high) | Main result repeated in France, in distributed water, with a protocol fixed in advance; a cause is examined | Mostly |
| 2 | Novelty | Several 2026 works on the same data; one plans to ask how sure a flag is, and one (Yang et al., 18 December 2026) reports how often PFAS pairs recur in the next sample | Medium to high | All cited; claim narrowed; we know of none with tests in other programmes or a test of cause; see `supplementary/literature_matrix.md` | Partly |
| 3 | Technical contribution | The proposed model gave no gain | Medium | Contribution moved to the decision analysis | Reported, cannot be removed |
| 4 | Data set | Reporting limit equals the MCL; 74% have one later sample | Medium | Said in the abstract and at the start of the Results; result by number of later samples (Supplementary Table 20); California wells with four later quarters show less disagreement (9% and 10%), now in the main text | Stated, cannot be removed |
| 5 | Baselines | Risk of weak comparison | Low | Random forest, boosting, two logistic models, random-effects model and three rules, with the same data and folds | Yes |
| 6 | Statistics | Clustered data, several tests | Low | Cluster bootstrap, Holm correction, limits stated | Yes |
| 7 | External validity | Six states and France | Low | California and France under fixed protocols; five other states | Yes, for high-income countries |
| 8 | Exploratory main message | The any-PFAS comparison came after the first protocol | Low | Confirmed under the second (California) and third (France) protocols | Yes |
| 9 | Reproducibility | See section 4 | Low | Code, data, seeds, checksums, tests | Yes |
| 10 | Writing and format | Journal limits | Low | Checked automatically | Yes |
| 11 | Ethics and AI use | The publisher permits AI help with design, analysis and drafting only under human oversight; work whose responsibility "has been delegated to AI" is not permitted, even if disclosed. No person has checked this work yet | **High until done** | Disclosed in Methods and the letter; `manuscript/author_verification.md` lists what to check | **No, authors only** |
| 12 | Regulation changes | Two EPA proposals of May 2026 (deadline; removal of limits for four PFAS). A Federal Register search on 24 December 2026 showed no final rule. The second would cut the trigger levels we compare with; without them misses rise by at most 0.3 points, now in the paper | Medium | Check again on the day of submission | Authors |
| 13 | Time to acceptance | Publisher median 74 days (2025), above the 72-day limit; 65 days measured for 2026; 88 days for machine-learning titles | Medium | None possible; no measured journal had a median within 72 days | **No** |

## 6. For the authors before submitting

1. Fill in names, affiliations, corresponding author, funding, contributions and competing interests.
2. Work through `manuscript/author_verification.md`, change what you disagree with, then complete the bracketed sentence on language-model use. The publisher's policy requires this.
3. Archive the repository (for example on Zenodo) and add the URL and DOI.
4. The charge is US$4,090 / £2,990 / €3,290 plus tax; ask for any waiver when submitting. The journal is Q1 in SCImago; confirm JCR if your institution needs it. See `manuscript/submission_guide.md`.
5. Complete the reporting summary and editorial policy checklist when asked.
6. Check that the DOI in the data and code statements points to the archived version that includes all six protocols.
7. Search once more for new papers on UCMR 5 follow-up.

## 7. Determination

**READY FOR SUBMISSION only after the authors complete items 1 to 4 of section 6.** Item 2 is a condition set by the publisher: submitted without human review, the paper would breach its AI policy. No further experiment is needed to support the claims as they are worded.

This is not a prediction of acceptance. Rejection remains possible, most likely on novelty (risk 2) or scope (risk 1), and the 72-day limit is not met by the publisher's 2025 median (risk 13).
