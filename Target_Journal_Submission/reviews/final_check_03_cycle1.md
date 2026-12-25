<!-- Final check, cycle 1, statistics, 25 December 2026. AI-assisted internal review material, not peer review. -->

# Statistics, splits, leakage and baselines: final check (internal, AI-assisted)

**Verdict: nothing fatal. One error must be fixed before the authors see the paper: a result is attributed to the wrong set of wells (item 1). It takes a wording fix, not a new analysis. No other major problem found.**

## 1. The paper's claim

First and later PFAS samples agree at 97% of US sites, mainly because most have no exceedance, but 22–25% of first exceedances are not confirmed and 20–22% of later ones are missed. Where laboratories stop at 4 ng/L, following up any detected PFAS beats equal random effort. Where they report lower, the federal trigger misses fewer in California, and a machine-learning gain was not confirmed elsewhere.

## 2. Comparison with accepted papers

I read passages of the saved copies, not the full papers.

- **Paper 6, "Electrostatic fog harvesting, cross-study prediction"** ([link](https://www.nature.com/articles/s41545-026-00680-6)). It separates within-device from leave-one-study-out validation and reports poor transfer. Our three outside programmes, with whole-system resampling and matched national models, are at least as strict. Reporting failed transfer has precedent.
- **Paper 19, "Phosphate soft sensing and data leakage"** ([link](https://www.nature.com/articles/s41545-026-00647-7)). Random instead of chronological splitting raised test R² from 0.688 to 0.834. Our grouped folds, dated location rates and chronological test (Supplementary Table 23) address this. The later period shows no loss of average precision.
- **Paper 2, "ML and drinking water quality in Ethiopia"** ([link](https://www.nature.com/articles/s41545-023-00272-8)). It gives intervals for accuracy and AUC. The profile records one stratified split and no truth for the other survey waves. Our interval and correction practice goes further.
- **Paper 4, "Cross-basin prediction with deep representation learning"** ([link](https://www.nature.com/articles/s41545-025-00466-2)). It uses the first 80% of the data for training and the last 20% for testing. The profile records no intervals.

On method, the paper is above the journal's usual level. What remains is reporting accuracy.

## 3. Problems

### 1. MAJOR: wrong population for the "still at least 2 ng/L" result

**Location**
- Results: "In 74% (95% CI 64 to 84%; PFOS) and 78% (69 to 85%; PFOA) of the unconfirmed four-quarter wells the later mean, as reported, was still at least 2 ng/L".
- Discussion: "Most contradicted wells there stayed at levels that call for quarterly sampling". "There" refers to the four-quarter wells.
- Supplementary Table 29, two protocol 11 rows: "California, next four quarters, not confirmed…" and "The same, not confirmed with values as reported".

**Evidence**
- `results/x_within.json`, block `fall`, gives n = 97 (PFOS) and 128 (PFOA). `results/x_agreement.json` shows these are the unconfirmed wells among **all** 6,252 California wells, over up to 36 months.
- The four-quarter set has only 36 and 34 unconfirmed wells (same file).
- In `code/experiments/within.py`, `fall()` uses the all-later-samples outcome (`P['C'][a][1]`) and never selects four-quarter wells. `code/independent_check_within.py` does the same, so it could not reveal the mislabelling.
- The "as reported" row (68%, 68%) rests on 77 and 88 wells, also from all wells.
- Neither the paper nor the supplement gives these denominators.

**Why it matters:** the percentages, intervals and Discussion sentence describe a group that was not analysed. The main conclusions do not change.

**Exact fix**
- Results: "Of the California wells whose first exceedance was not confirmed by all later samples (97 for PFOS, 128 for PFOA; values below 4 ng/L as zero), 74% (95% CI 64 to 84%) and 78% (69 to 85%) still had a later mean, as reported, of at least 2 ng/L, the level that calls for quarterly sampling (exploratory)."
- Discussion: "Most contradicted wells in California, over all later samples, stayed at levels that call for quarterly sampling, …"
- Table 29: replace "California, next four quarters" with "California wells, all later samples", and add n = 97 and 128, and 77 and 88.
- Add a build test that ties the stated n to the text.

### 2. MODERATE: "came closest to the federal average" conflicts with the paper's own table

**Location:** Results, "California wells sampled in each of the next four quarters… came closest to the federal average".

**Evidence**
- Methods says the federal average starts with the triggering sample. Supplementary Table 3 gives that version "as the rule would form it".
- There, 7.4% (PFOS) and 11.6% (PFOA) of first exceedances are not confirmed, and 2.8% and 3.4% of later ones are missed, in about 1,714 wells.
- The main text gives only 13% and 16%, and 3% and 7%, and does not say that the closer version is lower.

**Exact fix:** write "came closest to the federal average among outcomes independent of the first sample", and add "With the first sample included, as the rule does, 7% and 12% were not confirmed (Supplementary Table 3)."

### 3. MODERATE: "more than half" and "most of this gain" given without their uncertainty

**Location**
- Results: "More than half of the gain came from finding affected systems".
- Discussion: "Most of this gain came from finding affected systems".

**Evidence** (`share_within` in `x_within.json`)

| Data, either compound | Share of gain within systems (95% CI) |
|---|---|
| National | 42% (33 to 51) |
| California | 47% (32 to 62) |
| Five states | 32% (−7 to 62) |
| France | 32% (18 to 46) |

The between-system share is therefore 58% (49 to 67) nationally. Its interval reaches half everywhere except France.

**Exact fix**
- Results: "An estimated 58% (95% CI 49 to 67%) of the national gain came from finding affected systems".
- Discussion: "An estimated half or more of this gain…"

### 4. MODERATE: the five-state caveat is understated

**Location**
- Results: "for single compounds in the five states, intervals reached zero in two sensitivity analyses".
- Discussion: "missed fewer exceedances than equal random follow-up in all four data sets".

**Evidence:** Supplementary Table 7, unrounded in `x_within.json` and `x_coverage.json`. Intervals reach zero in all three five-state checks:
- Values below 4 ng/L as zero: PFOS −1.33 to 0.04, PFOA −0.93 to 0.04.
- Eight PFAS measured: both compounds.
- Nine PFAS measured: PFOS.

The first check is the paper's own Table 1 definition. France PFOA only just excludes zero under it (−4.02 to −0.01).

**Exact fix**
- Results: "…intervals reached zero in all three sensitivity analyses, including the one with values below 4 ng/L as zero".
- Discussion: add "though not clearly for single compounds in the five states".

### 5. MODERATE: planned tests and planned descriptions are not labelled where they appear

**Evidence**
- The comparison of the trigger with the any-PFAS rule (4.1 and 2.2 points) supports the abstract and the closing advice. Protocol 5 lists it as descriptive; its only test was other PFAS added to the trigger. The main text does not say this.
- The model results in California and France, and the test of the table for use by hand, were planned tests. Several failed, but the text calls none of them planned.

**Exact fix**
- After the 4.1 and 2.2 points, add "(planned as a description, not a test)".
- Write "In planned tests in California and France, …" before the model results. Give adjusted p for model minus rule: 0.96 and 0.96 in California, 0.62 and 0.49 in France. Add 0.13 for French PFOA average precision.
- Write "In a planned test, the table for use by hand…", with adjusted p = 0.82 (California) and 0.68 (France) for PFOA.

### Minor

6. **Abstract, "A machine-learning gain did not transfer".** French PFOA was −1.9 (−5.0 to 0.6), and the Results say a gain of the national size "remains possible". Use "was not confirmed elsewhere", as the Discussion does. Also change the Results sentence and the cover letter.
7. **Supplementary Table 24 note** gives French PFOS miss rates only for the 10% and 20% targets. The 5% target also failed: the mean of the five calibrations in `x_france_risk.csv` is 5.8%. Add it.
8. **Methods, "Every planned test… is listed in Supplementary Table 28".** The other comparisons with the proposed model, including the 12 ng/L outcome, are only in Table 17. Add "and Supplementary Table 17".
9. **"A second sample reduced one error and raised the other"**: say that the comparison is with the mean of the last two of four samples, as Supplementary Table 2 does.
10. **Laboratory costs**: the "best case" caveat (one sample per visit) is only in the supplement. Add "at best" in the Results.

## 4. Sound, and not checked

**Checked and sound**
- **Table 1:** sites, agreement, not confirmed and missed match `x_agreement.json`, and the intervals I compared match Supplementary Table 3. The figures 92%, 93%, 94%, 35% and 38% are right.
- **Definitions:** the abstract and Table 1 use zero below 4 ng/L. Table 2 uses results as reported and says so. The trigger's advantage in California holds under both (3.6 and 1.5 points with zeros; both intervals exclude zero).
- **Table 2:** the national and California rows match the result files I opened. Visits, costs, people served and the 814 systems match too.
- **Baselines:** the planned random baseline is openly called weaker, and the stronger one is reported. Model and baseline had the same training data, with settings fixed in advance.
- **Failed planned tests:** all are in the main text (proposed model, model against rule, French PFOA precision, hand table for PFOA, nitrate prompt, other PFAS added to the trigger). Only the labels are missing.
- **Leakage:** none found in `features.py`, `models.py` or `external.py`. Folds keep systems whole. Location rates use training rows only, are dated and exclude the site's own system. Results at other sites are dated. The scheduled, not actual, number of samples is used. California, and each state tested, is left out of training.
- **Tests:** resampling is by whole system. The p value formula, its 0.001 floor and the Holm families match the code.
- **Risk control:** the threshold formula is implemented as written. Exchangeability is stated, and its failure across places is reported.

**Not checked**
- I could not run code, so I did not recompute bootstraps or the left-out-state averages (the 36%).
- I did not verify commit times against file history, compare the figures with the source data, or open the PDF.
- Protocols 6 to 10 were checked only through Supplementary Table 26.

## 5. Recommendation

**Minor revision.** The design and evidence are sound for this journal, but item 1 must be corrected before release, and items 2 to 5 need short wording changes from results already saved.
