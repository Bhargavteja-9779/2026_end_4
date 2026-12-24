<!-- Round 1, methodology and significance, 24 December 2026. AI-assisted internal review material, not peer review. -->

# Review 01: methodology and significance (internal, AI-assisted; not a journal review)

## 1. Claim
The first PFOS or PFOA result at a sampling point is often contradicted by later samples: in the US national data about 22–25% of first exceedances are not confirmed and 20–22% of later ones are missed. Where results stop near 4 ng/L, following up any PFAS detection beats equal-sized random follow-up, but 2 ng/L trigger levels do better where laboratories report lower, and a machine learning gain did not transfer.

## 2. Comparison with accepted papers
- **Profile #12, [Training caretakers to clean community wells](https://www.nature.com/articles/s41545-024-00401-x).** It reports one intervention, one outcome, and a cost per person and per DALY that includes overheads. Ours has five questions and a laboratory-only cost for an action whose place in the existing rule is not stated. It is weaker on decision relevance.
- **Profile #18, [Operational evidence standards for ML](https://www.nature.com/articles/s41545-026-00610-6).** It asks that advisory uses be compared with "the relevant conventional rule". Ours does this only in Table 2, with no national row. Our external testing is far stronger than the 18.2% norm it reports.
- **Profile #6, [Electrostatic fog harvesting](https://www.nature.com/articles/s41545-026-00680-6).** Limits of transfer are published as a central result there. Our failed model transfer is therefore publishable, but it is not a reason to keep the model at the centre of three figures.
- **Profile #1, [Failure risk of on-site wastewater systems](https://www.nature.com/articles/s41545-024-00417-3).** It says openly that it lacks ground truth elsewhere. Our independent data exceed that standard.

## 3. Problems

**1. The follow-up decision is not placed in the federal rule, and the omission favours the proposed rule. Major.**
- **Location:** Introduction, "It nevertheless accepts earlier results reported only down to the MCL as initial monitoring". Discussion, "The any-PFAS rule is for results that stop at about 4 ng/L… which the federal rule accepts as initial monitoring".
- **Evidence:** I checked [40 CFR 141.902](https://www.law.cornell.edu/cfr/text/40/141.902) through a fetch tool that returned short quotations and paraphrase.
  - Such data may count as initial monitoring. However, a system "is only eligible for triennial monitoring" if it "demonstrates that concentrations in all samples" were below the trigger levels.
  - A result of "<4 ng/L" does not show that. As I read it, these points go to quarterly sampling whatever the other PFAS show.
  - The two or four initial samples are required in any case, so there is no regulatory decision after sample one. In the national groundwater data, "follow-up" is mostly the second scheduled sample: Supplementary Table 20 shows that points with one later sample are 0% surface water.
- **Fix:**
  - Read the regulation and its preamble directly, then state the eligibility condition in the Introduction and Discussion.
  - Say exactly who can use the rule. Candidates are ordering or speeding up resampling before compliance monitoring starts, states or countries without a 2 ng/L trigger, and small systems choosing where to pay for a lower reporting limit.
  - Remove any suggestion that the rule fills a gap in the federal rule unless the text supports it.

**2. The headline rates compare two single samples, while the evidence closest to a compliance decision is much milder and buried. Major.**
- **Location:** Abstract, sentence 2; Results, first section.
- **Evidence:** 74% of national points have one later sample.
  - Where the outcome covers the next four quarters, California gives 9% and 10% unconfirmed and 7% and 11% missed (Supplementary Table 12).
  - With regular monitoring and the latest quarter as the decision, California gives 4.8% and 6.4% unconfirmed and 6.2% and 8.6% missed (Supplementary Table 13).
  - Conversely, national points with three later samples give 38% and 34% unconfirmed.
  - The range is therefore roughly 5–38%, but the abstract gives only 22% and 25%.
- **Fix:**
  - Put the California next-four-quarters figures in the abstract beside the national ones.
  - Use "was contradicted by the next sample(s)" at first mention.
  - Move the four-quarter result into the main text as a small table by outcome definition: one later sample, three later samples, next four quarters.
  - Keep the statement that the difference between data sets may reflect the wells.

**3. "Roughly halved the misses" is given in the abstract without its workload, and part of it is only more sampling. Major.**
- **Location:** Abstract, "following up any PFAS detection roughly halved the misses"; heading "A simple follow-up rule halves missed exceedances"; Discussion.
- **Evidence:** In Table 1, follow-up rises from 6.4% to 18.4% of points (PFOS) and from 6.1% to 18.4% (PFOA).
  - Random follow-up of the same size already cuts misses to 15.8% and 17.3%.
  - So 4.0 of the 10.0 points gained for PFOS, and 4.4 of 12.8 for PFOA, do not come from the other PFAS.
  - In California the attributable gain is 2.4 points for PFOS.
- **Fix:** In the abstract, write: "Following up any PFAS detection cut misses from 20–22% to 9–10% but tripled the points followed up; random follow-up of the same size reached 16–17%." Change the heading to one that does not claim halving without the workload.

**4. The 72% and 71% figures are largely an artefact of the reporting limit. Major (easy to fix).**
- **Location:** Results, "Proximity to the limit was not the whole explanation. In 72% of unconfirmed PFOS cases… no later sample contained a reportable amount."
- **Evidence:** The reporting limit is 4.0 and the decision value is 4.05. With one later sample, "not confirmed" can only mean below 4.0, or within 4.00–4.05. A fall from 4.2 to 3.9 therefore counts as "no reportable amount".
  - Of 375 unconfirmed PFOS cases, 222 have one later sample (Supplementary Table 6). The 72% is 270 cases (results/e9_errors.json).
  - If nearly all of the 222 are non-detects, only about 48 of the other 153 cases (31%) carry information. For PFOA it is about 19 of 136 (14%).
- **Fix:**
  - Delete the sentence as evidence against proximity, or report the share only for points with two or more later samples, computed directly.
  - Use the band above 12 ng/L instead: 7% (PFOS) and 13% (PFOA) were not confirmed.
  - The "factor of 1.15" uses only pairs where both results were reportable. Say that this selection understates change.

**5. The national benefit is not compared with the obvious simpler rule. Moderate.**
- **Location:** Table 1; Table 2 (no national row).
- **Evidence:** The random comparison starts from detection of the target compound alone, so detecting the other regulated compound counts as a benefit of "any PFAS". In results/e12_rule_checks.json, adding only PFOS detections cuts PFOA misses from 19.8% to 14.7% while follow-up rises from 6.3% to 9.0%. Table 2 has the row "PFOA or PFOS detected" for three data sets but not for the national one.
- **Fix:** Add "PFOA or PFOS detected" to Table 1. Report the any-PFAS gain over it and over random additions to it. Label the analysis exploratory.

**6. The cause is stated more firmly than the same-day data allow. Moderate.**
- **Location:** Results, "as expected if the shared changes are in the water and not in the analysis"; "Measurement repeatability therefore accounts for a small part"; Discussion, "analytical error is an unlikely explanation" and "Re-analysing a stored sample is unlikely to settle a doubtful decision".
- **Evidence:** Same-day pairs probably share a batch, as the paper itself says near the end.
  - Calibration or extraction differences between batches would raise the 45-day value and could move PFOS and PFOA together over time but not within a day. The 0.64 against 0.05 contrast therefore does not separate water from analysis.
  - Nitrate is the better evidence, but its rank correlation is 0.29 and the signed correlation is 0.03 (−0.06 to 0.11).
  - No stored sample was re-analysed.
- **Fix:**
  - Replace the first phrase with "consistent with changes in the water, although differences between laboratory batches could contribute".
  - Say "within-day repeatability", not "measurement repeatability".
  - Move the batch caveat next to the result.
  - Reduce the re-analysis statement to "may not settle", or delete it.

**7. The main message is spread over five questions, and the strongest result is demoted. Moderate.**
- **Location:** Whole Results; abstract order.
- **Evidence:** The profile measures Results at about 5,900 words against a typical 1,500–3,800. "Repeat samples near a limit disagree" is expected from regression to the mean, as the paper says. The less expected finding is that other PFAS mainly substitute for a low reporting limit (Table 2). It appears after three sections on models. The proposed model gave no gain, and boosting did not transfer.
- **Fix:**
  - Lead with disagreement, then reporting limit against follow-up rule (Table 2), then external tests.
  - Reduce the model comparison, ablation, SHAP and risk control to one section with one figure. Move the rest to the Supplement, keeping every negative result stated in the main text.

**8. The cost per exceedance "found" is a best case. Moderate.**
- **Location:** Results, "about $4,300 per exceedance found instead of $17,800"; Discussion, "about a quarter of the laboratory cost".
- **Evidence:** An exceedance counts as found because later scheduled samples exceeded the limit. For most points one visit is the outcome itself. By the paper's own rates, a single follow-up sample is often contradicted, and confirming an average needs several samples. The 2,533 added visits more than double the 2,273.
- **Fix:** Call it "laboratory cost per entry point flagged that later exceeded, assuming one sample". Add a line for four quarterly samples ($1,236 per point, about four times higher for both strategies). State that the ratio, not the level, is the finding.

**9. The trigger result is mostly true by definition. Minor.**
- **Location:** "Single-result triggers depend on sampling frequency", Fig. 8.
- **Evidence:** The paper concedes that the direction follows from the definition. The ratios of 1.8–1.9 come from entry points that are mostly surface water; California wells give 1.16 and 1.33.
- **Fix:** Shorten to one paragraph, give both ranges together, and consider moving Fig. 8 to the Supplement.

## 4. Checks
**Sound:**
- The index sample is kept out of the outcome.
- Whole-system resampling is appropriate.
- Table 1, Table 2, visit and population figures match the result files I opened (e1, e9, e12, x_trigger, x_population).
- The federal trigger comparison and the failed tests are reported openly.
- Limits on whole-system populations and on weighting are stated.

**Not checked:**
- I ran no code and did not recompute from raw data. The 31% and 14% in problem 4 are my arithmetic from published counts and assume that all single later results were non-detects.
- EPA's two monitoring documents could not be read (one returned 403, one was an unreadable PDF), and only part of the 2024 Federal Register preamble was searched.
- Of the figures, I viewed only Fig. 4.

## 5. Recommendation
**Major revision.** The data and external tests are strong for this journal, but the use of the follow-up rule under existing regulation, the headline error rate and the size of the benefit must be restated before the main message is fairly supported.

---
Process note for the coordinator: before reading my role file's tool limits I ran one read-only shell command (directory listing and word count). Nothing was changed.
