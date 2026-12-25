# Final audit

Date: 25 December 2026. Replaces the audit of 24 December (still in the version history). This audit, the ten review rounds and the final checks were made by the same AI system that did the work. They are not peer review, no reviewer of the journal took part, and they do not replace reading by the authors.

## Verdict

**Ready for author review. Not ready to submit.** No fatal or major problem is known that text, code or analysis could still fix. Four things stand between this version and submission, and only the authors can do them: check the work and take responsibility for it, deposit data and code, complete the declarations, and check the status of the EPA proposals on the day of submission. Without the first, the paper would breach the publisher's AI policy.

This is not a prediction of acceptance. The internal associate-editor role expects "major revision" at the journal, "with a real chance of rejection for limited conceptual advance".

## 1. What the review process changed

| Round | Role | Main change |
|---|---|---|
| 1 | Methodology | The paper says that the any-PFAS rule fills no gap in the federal rule; workload is given beside every gain; Table 1 shows how rates depend on the outcome |
| 2 | Novelty | Closest precedent (arsenic wells, 2021) and an overlapping data deposit of December 2026 are named; the novelty claim is narrower |
| 3 | Statistics | National models with the same restricted predictors added, so that the transfer test compares like with like |
| 4 | Code | **Two errors corrected:** the number of later samples had been a predictor and location rates had used later data (leakage); same-day pairs had been matched by file order. All national analyses were repeated with the same seeds |
| 5 | Data sets | Unmeasured PFAS, weighting and reporting limits examined; claims for the five states weakened |
| 6 | Cost | Costs given as a range with their price basis; workload of recalibration stated |
| 7 | Writing | Results and Discussion shortened; terms, tables and figures made consistent |
| 8 | Alternative explanations | An estimated 58% of the national gain lies between systems, not within them; outcome closer to the federal average added |
| 9 | Citations and policy | Reference details corrected; AI statement covers every use; source files listed with checksums |
| 10 | Associate editor | Overall agreement (97%) now stated first; terms unified; clearer order of findings |
| Final check | 3, 4 and 10 | See below |

**Final check, cycle 1.** Reviewer 3 (statistics): minor revision, one major error. Reviewer 4 (code): minor revision, no fatal or major problem. Reviewer 10 (editor): nothing fatal or major that text can fix.

- **Major error, corrected:** the 74% and 78% of contradicted California wells that still averaged at least 2 ng/L had been attributed to the wells sampled over four quarters. They describe all contradicted California wells (97 and 128). The code was right, the text was wrong. A test now ties the wording to the result file.
- **Also corrected:** weak results in five states and in France are stated exactly; planned tests are labelled, with their failures; "16% of pairs" is explained as an average over wells (9% of all pairs); 472 sampling events dated after EPA's stated end of sampling are disclosed, and leaving them out changes the main shares by at most 0.2 percentage points.
- A second cycle was not run: no fatal or major problem remained, and the corrections changed wording and labels, not results. **The reviewers have not read the corrected version.** The coordinating session read the changed main text and reran the checks in section 3.

Reports and replies: `reviews/review_01` to `10`, `response_01` to `10`, `final_check_03`, `04` and `10_cycle1`, `response_final_cycle1`. Earlier manuscript versions: `reviews/backups/`.

## 2. Claims and evidence

| Claim | Evidence (`results/`) | Strength |
|---|---|---|
| First and later samples give the same decision at 97% of national sites | `x_agreement.json` | Strong, but mostly because 92 to 93% of sites have no exceedance |
| 22% (PFOS) and 25% (PFOA) of first exceedances not confirmed; 20% and 22% of later ones missed | `e1_summary.json` | Strong as description. 74% of sites have one later sample, so this is often two samples disagreeing |
| California wells over four quarters: 13% and 16%; 3% and 7% | `x_agreement.json`, `x_within.json` | Moderate: 36 and 34 unconfirmed wells; exploratory |
| Any-PFAS rule beats equal random effort | `x_baseline.json`, `x_confirmatory.json`, `x_france.json`, `x_states.json` | National comparison exploratory. Planned tests passed in California and France (adjusted p = 0.002). Five states: clear only in Massachusetts and not robust |
| 58% (49 to 67%) of the national gain lies between systems | `x_within.json` | Moderate; exploratory |
| Federal 2 ng/L trigger misses fewer than the any-PFAS rule in California | `x_trigger.json` | Clear in California; more follow-up in the five states; unclear in France |
| Other PFAS add to the federal trigger | `x_trigger.json`, `x_coverage.json` | **Planned test not passed** (adjusted p 0.06 to 0.76) |
| Machine-learning gain holds elsewhere | `x_confirmatory.json`, `x_france.json` | **Not confirmed** (adjusted p 0.49 to 0.96); a gain for PFOA in France is still possible |
| The proposed model improves on existing ones | `e2_statistics.json` | **No** (adjusted p 0.43 and 0.73) |
| Table for use by hand beats the first result alone | `x_practice.json` | PFOS yes; **PFOA not confirmed** |
| A change in nitrate prompts another test | `x_practice.json` | **Not confirmed** (adjusted p = 0.10) |
| PFAS change together with nitrate and conductivity | `x_mechanism.json` | Planned and clear, but modest (0.19 to 0.29); no direct evidence of cause |
| Risk control holds in new places | `e5_state_risk.csv`, `x_france_risk.csv`, `x_risk_transport.csv` | **Fails** for PFOS in France and on average over left-out states |

All negative results in this table are in the main text.

## 3. Checks

- **Full rerun:** reviewer 4 ran the whole pipeline from a fresh copy of the version before the final corrections, with outputs emptied first. All 31 tables were byte-identical, and all result files agreed except run times. The final corrections then added one stage (sampling dates) and changed labels, legends and figure markers; the pipeline was not rerun in full after them.
- **Tests:** 68 of 68 pass on the final version.
- **Separate recalculation:** the national and within-system programs were rerun on the final version and agree. All nine programs agreed on the version before. The same language model wrote both sets of code, so this finds coding errors but is not a human check.
- **Numbers:** result numbers enter the text from saved files when it is built.
- **Layout:** the Word file was opened, converted and compared with the PDF: all 25 pages are identical. All pages of the manuscript, supplement (32 pages) and cover letter (1 page) were viewed. Some supplementary tables have narrow columns with wrapped intervals; they are readable. Microsoft Word itself was not available, so open the file once in Word.
- **Format:** title 11 words, abstract 150, Discussion 1,000, 57 references, 4 figures, 2 tables.
- **References:** about half of the reference details lack a second, fully separate source. Retractions were checked on 23 December 2026 for the references then in the list.

## 4. Unresolved: only the authors can act

1. **Responsibility.** Work through `manuscript/author_verification.md`, rerun the checks, read references 11, 14 to 19, 26 to 33, 40 and 41, change what you disagree with, then write a true statement of who checked what, with model versions and dates. The record so far shows only that an author read some outputs and chose some wording.
2. **Raw files.** About 3 GB of source files are only in temporary storage. Download and keep them now; California and France replace theirs. The list with checksums is `code/data/input_files.csv`.
3. **Deposit.** Choose a repository and licence, add the links. The order of protocols and results rests on the commit history, so deposit that too. Commit messages contain links to AI sessions: read the history before making it public.
4. **Declarations.** Names, affiliations, ORCID, funding, contributions, competing interests, originality. Request any fee waiver when submitting; it cannot be asked for later.
5. **Day of submission.** Check whether both EPA proposals of May 2026 are still proposals, and search again for overlapping work on UCMR 5. One page could not be opened and should be looked at: https://escholarship.org/uc/item/4379v4dm (from the search results it is probably reference 26, which is cited, but this is not confirmed).

## 5. Rejection risks that no revision can remove

1. **Modest advance.** Disagreement near a limit is expected, a similar study exists for arsenic, and a public deposit overlaps with part of the first finding.
2. **Narrow use.** The rule changes the order of sampling, not the federal requirements, and matters mainly where results stop at about 4 ng/L.
3. **Weak outcome.** One later sample at 74% of national sites.
4. **No direct evidence of cause.**
5. **Process.** Eleven unregistered protocols in four days, the last six without planned tests, and nearly all work done by a language model. Some editors may decline for this reason alone.
6. **Time.** The publisher's median from submission to acceptance is 74 days (our own measure: 65), so the wish for at most 72 days may not be met.
