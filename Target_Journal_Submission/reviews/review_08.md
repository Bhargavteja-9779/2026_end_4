<!-- Round 8, alternative explanations, 25 December 2026. AI-assisted internal review material, not peer review. -->

# Internal AI-assisted review: rival explanations

## 1. Claim
First PFAS results above or below 4 ng/L are often reversed by later samples. Where reporting stops near 4 ng/L, any PFAS detection finds missed exceedances better than equal random effort; where laboratories report lower, the federal 2 ng/L trigger does better, and boosting's national advantage did not transfer.

## 2. Comparison with accepted papers
Read as searched passages of the saved copies, not in full.
- **No. 10, PFAS and other contaminants in Barcelona water:** resampled the same 42 locations and attributed differences "may be due to" season, citing river studies. This paper goes further, but has seasonal results it does not report (problem 3).
- **No. 6, Electrostatic fog harvesting, cross-study prediction:** separates within-device, held-out-curve and cross-study prediction, so each claim matches its level. Here, a comparison between utilities supports advice for use within one (problem 1).
- **No. 12, Training caretakers to clean wells:** randomisation removes regression to the mean and shared causes. This paper cannot do that; its causal wording is mostly careful.
- **No. 2, ML and drinking water quality in Ethiopia:** says its predictions cannot be assessed against any "truth". This paper makes the matching admission.

## 3. Rivals by finding

| Finding | Strongest rival | Status | Matters for advice? |
|---|---|---|---|
| 22–25% contradicted | Noise near the limit; later values unseen below 4 ng/L | Partly admitted | Yes (4, 5) |
| California 9–10% | Different outcome definition | **Missed** | Yes (2) |
| Any-PFAS beats random | Flags affected utilities, not sites within one | **Missed** | **Yes (1)** |
| Trigger beats any-PFAS | Outcome counts values below 4 ng/L | Missed, but ranking survives | No (2) |
| Changes track nitrate | Wrong tap; slow laboratory drift | Admitted | No |
| Shifting well mixture | Slow trend, not season | **Result unreported** | Slightly (3) |
| Averaging does not help | Few wells near the limit; zeros pull means down | Partly missed | Yes (6) |
| Boosting did not transfer | Low power, missing predictors | Handled | No |
| 12 ng/L trigger | Arithmetic of a maximum | Handled | No |

## Problems

### (a) Rivals that could change a conclusion

**1. The any-PFAS gain may lie between utilities, not within them.**
- **Location:** Discussion, "The rule can help a utility with such results… to choose where to sample first or sooner"; closing practices; Results, "one for every 14 visits… against one for every 58 chosen at random".
- **Evidence:**
  - Random sites are drawn from the whole country (`rules()` in `code/experiments/baseline.py`; `e12` in `suite.py`). A utility chooses among its own sites.
  - PFAS cluster by system. If a detection mainly marks an affected utility, the rule helps a state or national programme but not a utility.
  - Other sites of the system carry information too. Adding them to the any-PFAS rule cuts PFOS misses from 9.8% to 5.8% for 7.7 points more follow-up (Supplementary Table 18). No rule using PFOA or PFOS at sibling sites alone was tested.
  - I found no within-system comparison in the text, supplement, protocols or code I read.
- **Severity:** major.
- **Fix:** one exploratory analysis, labelled as such.
  - In each system, take the sites without a PFOA or PFOS detection: N sites, F flagged by other PFAS, E later exceeding.
  - Sum F×E/N over systems. This is the expected number found by equal random effort *within the same systems*. Compare it with the number actually found, using the existing system bootstrap.
  - Report how many systems have both flagged and unflagged sites.
  - If the interval includes zero, limit the advice to programmes choosing among systems. Report either result in one sentence and one supplementary row.

**2. The California headline uses a different outcome, not the federal average.**
- **Location:** Results, "The closest match to a compliance average was the California wells sampled in each of the next four quarters"; Abstract, "In California wells, with higher first exceedances, 9–10% were contradicted"; Discussion, "higher first concentrations explain a large part".
- **Evidence:**
  - [40 CFR 141.903(f)(1)(iv)](https://www.law.cornell.edu/cfr/text/40/141.903) uses zero for results below the practical quantitation level, which is 4.0 ng/L for PFOA and PFOS.
  - The national outcome does this. The four-quarter row does not: `external.py` line 99 uses uncensored values, so 3.5 ng/L counts as 3.5.
  - In all California wells, the choice moves the share not confirmed from 8.6% to 10.8% (PFOS) and from 11.7% to 17.0% (PFOA) (Supplementary Table 2).
  - For PFOA, the national-to-California gap is 24.9% to 11.7% as reported. About 5 of those 13 points come from the definition. At equal definition and concentrations the difference is −1.6 (−5.9 to 2.8), so there is no clear gap.
  - Table 1's caption discloses "as reported", but not the consequence.
- **Severity:** major, because it affects abstract numbers. Easily fixed.
- **Fix:**
  - Recompute the four-quarter row with values below 4 ng/L set to zero. Use it in Table 1 and the Abstract, and move the present row to the supplement.
  - Name the definition beside concentration as a cause of the lower share.
  - Table 2 has the same outcome mismatch, but its ranking holds. Exceedances under the federal definition are a subset of those as reported, so the trigger can miss no more than its present counts:

| Data | Compound | Trigger misses at most | Any-PFAS rule misses | Difference at least (points) |
|---|---|---|---|---|
| California | PFOS | 31 of 894 | 54 | 2.6 |
| California | PFOA | 23 of 714 | 33 | 1.4 |
| Five states | PFOS | 23 of 786 | about 35 | 1.5 |
| Five states | PFOA | 27 of 1,123 | about 65 | 3.4 |

  - Add one sentence saying so, after recomputing exactly.

### (b) Rivals that need a sentence

**3. A planned result on season and trend is not reported.**
- **Location:** Discussion, "summer pumping drew shallow water with more nitrate and uranium".
- **Evidence:**
  - Protocol 3 lists the variance explained by trend and season, and says "All results will be reported".
  - `x_mechanism.json` gives a season share of 0.05% (PFOS) and 0.01% (PFOA). The trend share is 27% and 25%, against about 6% by chance.
  - Neither appears in the text or supplement. The first weakens the seasonal example.
- **Severity:** moderate.
- **Fix:** add: "A season common to all wells explained less than 0.1% of the variation within wells, and linear trends about a quarter (6% expected by chance), so any shift in the mixture is not a shared seasonal one." Note that seasons of opposite sign in different wells would cancel. Declare the omission in the protocol table.

**4. "Contradicted" may mean 3.9 ng/L.**
- **Location:** Abstract, "were contradicted later"; Results, "not confirmed".
- **Evidence:**
  - In 72% (PFOS) and 71% (PFOA) of unconfirmed national sites, every later result was below the reporting limit (`e9_errors.json`), so the size of the fall is unknown. The supplement gives this only for sites with two or more later samples (36% and 27%).
  - About 70% of unconfirmed first results were between 4 and 6 ng/L (267 of 375; 275 of 397).
- **Severity:** moderate. A well falling to 3 ng/L still meets the 2 ng/L trigger.
- **Fix:** give both numbers. Add one count from California as reported: the share of unconfirmed wells whose later mean stayed at or above 2 ng/L. If most did, say that reversal affects the limit but not the need for quarterly sampling.

**5. With one later sample, "not confirmed" and "missed" are nearly the same quantity.**
- **Location:** Discussion, "and a similar share of later ones was missed".
- **Evidence:** if two single samples are interchangeable, both rates must be about equal. Observed: 222 against 263 (PFOS) and 261 against 265 (PFOA). The symmetry is expected, not a second finding.
- **Severity:** moderate.
- **Fix:** one sentence saying so. Add that falls from above 12 to 4 ng/L or below (7% and 13%) are at least threefold, too large for the ordinary variation measured in Supplementary Table 13. Unreported treatment, a source change or a sample mix-up remain possible.

**6. The averaging result is stated too broadly.**
- **Location:** "Averaging more recent samples did not help"; "a second sample made decisions differ slightly less often but missed more exceedances"; Discussion, "so continued sampling matters more than a long average".
- **Evidence:**
  - Nationally, a second sample cut the share not confirmed from 35.0% to 23.5% (PFOS) and from 32.7% to 25.3% (PFOA) (Supplementary Table 15). The text omits this.
  - Only 316 of 1,614 wells had a later PFOS mean of 2–8 ng/L. There, 17.7% of decisions differed with one quarter and 19.3% with four (`x_estimates.json`), which supports the claim better than the 4% shown.
  - Averaging four quarters also uses older samples, and stopping sampling was never compared.
- **Severity:** moderate.
- **Fix:** limit the first sentence to California wells, report the national fall, and give the near-limit figures. Replace the Discussion clause with "so a longer average did not make up for its older samples".

**7. California "first" samples are not first looks.**
- **Location:** Methods, "The first sample was the first with both PFOS and PFOA".
- **Evidence:** the files start in 2019. State orders that year targeted sites near airports and landfills for [four consecutive quarters](https://www.waterboards.ca.gov/pfas/drinking_water.html). Wells already known to be high regress less, which could lower the share contradicted beyond the concentration adjustment. The paper does not mention this.
- **Severity:** minor.
- **Fix:** one clause in the limitations.

**8. The national time gap is not stated.**
- **Location:** surface water against groundwater, "the difference shrank to 7.2 percentage points".
- **Evidence:** number of samples and concentration are equalised, but not time between samples or season. No table gives the gap.
- **Severity:** minor.
- **Fix:** give median days to the later sample by source, from `ucmr5_events.csv.gz`, and call the remaining difference unexplained.

### (c) Rivals already handled
- **Treatment:** 21% and 23% not confirmed where none was reported.
- **Sample order and limit chosen:** pattern holds for each.
- **Selection of resampled points:** weighted, and the direction of the bias is stated.
- **Unmeasured PFAS:** tested on complete panels.
- **Nitrate:** time, mean PFAS and differences between wells are removed; wrong tap and drift are admitted.
- **Laboratory change:** same-laboratory pairs; the confounding of date with method is admitted.
- **Transfer of boosting:** restricted national models still gained. The California intervals exclude gains of that size, and the PFOA exception in France is stated.
- **12 ng/L trigger:** the size, not the direction, is the finding, and the wording fits.

## 4. Checked, and not checked
**Checked:** main text and supplement; result files for disagreement, errors, rule checks, trigger, California estimates and mechanism, and part of the baseline and confirmatory files; code for outcomes, baselines, the trigger and mechanism; protocols 3 and 5. Quoted percentages agree with these files.

**Not checked:** I could not run code, so problems 1, 2, 4 and 8 name calculations without results. The bounds in problem 2 are my arithmetic from published counts; the five-state any-PFAS counts come from rounded percentages. I read the federal rule through Cornell's copy, not eCFR. I did not inspect figures as images.

## 5. Recommendation
**Major revision**, though a short one: the utility advice rests on a comparison between utilities, and the California figures in the abstract use an outcome that differs from the federal average they are said to approximate. Both can be settled with data already in the repository.
