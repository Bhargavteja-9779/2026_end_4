<!-- Round 7, writing, structure, figures and tables, 24 December 2026. AI-assisted internal review material, not peer review. -->

**Internal AI-assisted review, round 7: writing, structure, figures and tables**

## 1. The paper's claim
A first PFAS sample often disagrees with later ones. Nationally, 22–25% of first exceedances are contradicted and 20–22% of later ones are missed. Follow-up based on any detected PFAS beats random follow-up where laboratories report only to 4 ng/L. Lower reporting limits do better in California, and a machine-learning gain does not transfer.

## 2. Comparison with accepted papers
- **Paper 12**, [Training caretakers to clean wells](https://www.nature.com/articles/s41545-024-00401-x). It gives each main result as one contrast (2% against 14%), with p values and intervals left to Fig. 3. Ours often puts two compounds, two data sets and four intervals in one sentence.
- **Paper 1**, [On-site wastewater systems](https://www.nature.com/articles/s41545-024-00417-3). Its abstract has about four numbers and one conclusion. Ours has about 15 numbers and seven findings.
- **Paper 6**, [Electrostatic fog harvesting](https://www.nature.com/articles/s41545-026-00680-6). It is long and heavily qualified, and still published failed transfer as a main result. Its introduction poses three questions; ours poses five. Our negative results are publishable; the problem is presentation.

**The profile is out of date.** It lists 8 figures, 3 tables and 5,900 words of Results. The current text has 4 figures, 2 tables and about 4,250 words with captions and tables. The Discussion has 1,200–1,250 words. I bracketed these totals by pattern matching; counts by paragraph are ±10%.

## 3. Problems

**1. Crowded paragraphs hide the findings. Major.**
- Location: "The federal trigger levels are a stronger competitor" (~215 words); "Following up every other PFAS detection" (~190); "In California wells with a mean of at least" (~207); "At the workload of the any-PFAS rule" (~298); "Conformal risk control" (~232).
- Evidence: the model paragraph has about 45 numbers and covers five data sets.
- Fix: use the cut plan and replacement texts below.

**2. The same rule has two sets of results, with no explanation beside them. Major.**
- Location: Table 2 against "it missed 6.0% of later PFOS exceedances".
- Evidence: in California the any-PFAS rule misses 7.4/5.1% in Table 2 but 6.0/4.6% in the next section. In France the figures are 13.3/9.4% and 13.1/8.2%. Random follow-up also changes (California PFOA 8.5% and 10.6%). The cause is a different outcome (as reported or censored) and a different baseline. Readers will suspect an error.
- Fix: open the third section with: "These planned tests differ from Table 2 in two ways: later results were also censored at UCMR 5 limits, and the random baseline started from detections of the compound in question only. Percentages therefore differ slightly."

**3. The Discussion drops a qualifier on the trigger levels. Moderate.**
- Location: "missed fewer exceedances in California and the five states".
- Evidence: in Table 2 the five-state trigger follows up 42% of points against 34% for the rule. The French difference was unclear. The Discussion mentions neither.
- Fix: "missed fewer exceedances in California at similar workload, and in the five states with more follow-up; in France the difference was unclear." Rename the heading "…and low limits help more" to "Other PFAS help when reporting limits are high; lower limits help more in California".

**4. Two different series are joined as one trend. Moderate.**
- Location: Discussion, "varied by 8.4% over weeks and 26% over more than four years"; also Results.
- Evidence: 8.4% comes from pairs within one laboratory (Supplementary Table 13). 26% comes from the Fig. 4a series of daily means, whose first point (≤1.5 months) is about 0.10, not 0.084.
- Fix: use the Fig. 4a value for both ends (about 10% to 26%), or state the two bases. Show Fig. 4a in %, as in the text.

**5. The abstract is telegraphic. Moderate.**
- Evidence: "with higher first exceedances, shares were 9–10% and 6–11%" cannot be decoded without the text. "Entry points" and "federal trigger levels" are not explained.
- Fix (150 words by hand count; nitrate stays in Results):

> Utilities judge per- and polyfluoroalkyl substances (PFAS) in drinking water from few samples. We compared first and later results at 26,098 US supply points and in monitoring data from California, five other states and France. Nationally, 22–25% of first PFOS or PFOA results above the 4 ng/L limit were contradicted later, usually by one sample, and 20–22% of later exceedances had been missed. In California wells sampled over four quarters, the shares were 9–10% and 6–11%. Where laboratories report only to 4 ng/L, following up any detected PFAS doubled the workload and missed 9–10% of later exceedances, against 13–14% for equal-sized random follow-up. Planned tests in California and France favoured this rule over a weaker baseline. Where California laboratories reported lower, a 2 ng/L trigger missed fewer; whether other PFAS add to it is unresolved. A national machine-learning advantage did not transfer. First results are provisional; low reporting limits matter.

The title (11 words) is clear and within the rules, but covers only missed exceedances. "One PFAS sample is an uncertain guide to later drinking water results" covers both errors.

**6. Terms collide. Moderate.**
- Evidence: "points" means entry points, sampling points, random additions and percentage points, sometimes in one sentence ("−2.1 points in France… per 49 extra points"). "Index sample" and "first sample" alternate.
- Fix: use "sites" for all sampling locations, "percentage points" for differences, and only "first sample".

**7. Figures. Moderate.**
- **Fig. 2a, b:** the symbol "Any PFAS, or detecting sibling" is not explained in the caption or Results. Delete it, or define it. Blue and orange mean models here but PFOS and PFOA everywhere else; draw the models in black and grey.
- **Fig. 4c:** the axis says "Wrong decisions", but the text says disagreement does not show which result was wrong. Use "Decisions that differed (%)". The x axis should say "sampled quarters".
- **Fig. 4 title:** "Why decisions change" claims more than the evidence. Use "Variation over time and what changes with it".
- **Fig. 4a:** replace "Day 0, A/B" with "same day, one analysis date" and "same day, two dates".
- **Fig. 3c:** points sit beside the 5, 10 and 20% targets without a note, and the panel serves a side analysis. Move it to Supplementary Fig. 4.
- **Print size:** grey labels in Fig. 3b and slanted labels in Figs 2c and 4a are roughly 4–5 pt as placed (my estimate). Set at least 6 pt.
- **Supplementary Fig. 3:** "-co-PFAS" and "-survey" are code names. Write "without other PFAS" and "without questionnaire".

**8. The opening is hard for readers outside the US. Moderate.**
- Location: first paragraph from "Initial monitoring takes two samples…"; fourth paragraph.
- Evidence: six rule details come before the problem. The European limit (100 ng/L for 20 PFAS) first appears deep in Results.
- Fix: keep only the 4 ng/L limit, the annual average, two to four initial samples and the 2 ng/L trigger. Add the European limit here. Cut the list of preprints, plans and deposits to the arsenic study, ref. 33 and one summary sentence (saves about 150 words).

**9. Methods tell the revision history. Moderate.**
- Evidence: ten protocols are introduced across seven subsections, out of order. "Departures" reports superseded values ("−0.8 points before, 2.1 now").
- Fix: add one table listing protocol, what was known when it was written, tests, and planned or exploratory. Keep the two corrected data errors and true departures (about 150 words). Put the rest in the repository.

**10. The 12 ng/L trigger is a second message. Minor.**
- Evidence: it takes an Introduction paragraph, a Results section and a Discussion paragraph, yet Results says it follows "by definition".
- Fix: shorten as in the plan.

**11. Placeholders. Minor.** Authors, repository, funding and the statement on use of a language model are unfinished. Only the authors can complete them.

### Cut plan: Results, about 4,250 to 3,250 words

| Section | Now → target | Action |
|---|---|---|
| First samples | 900 → 750 | Move the last row of Table 1 to Supplementary Table 15 (it answers another question; −45 with its caption text). Move "had no later reportable result" to the supplement (−30). Keep one sentence each on sample order and other limits (−25). Shorten the explanation of California rates (−50) |
| Other PFAS and limits | 1,300 → 1,015 | Texts A and B (−175). Low values: keep 3–4 ng/L, no safe cut-off, and 95% above 5.25/5.75 ng/L (−55). Move the national weaker-baseline gain to the next section; trim costs (−55) |
| Other programmes | 480 → 400 | Keep planned estimates, p values and "advantage held after weighting"; weighted percentages to Supplementary Table 11 (−60). Trim state details, but keep "clear only in Massachusetts" (−20) |
| Changes | 740 → 570 | Text C (−80). Direction paragraph to 60 words, keeping the failed nitrate test (−45). Averaging to 60 words (−45) |
| Models | 750 → 440 | Texts D and E (−260). Method comparison to 95 words, keeping "our proposed method brought no improvement" (−50) |
| Trigger | 90 → 75 | Drop the opening "By definition" sentence |

### Discussion, about 1,225 to 1,000 words
- **First paragraph:** cut the French aside (−25).
- **Mechanism:** one well example instead of two; merge the next short paragraph into it (−65).
- **Follow-up rule:** drop the vinyl chloride precedent and numbers already in Results (−45).
- **Trigger levels:** state once that the rule fills no regulatory gap (−40).
- **Models:** merge the two paragraphs (−35).
- **12 ng/L:** −25.
- **Limits:** keep all.

### Replacement texts

**A. Trigger levels**
> The federal trigger levels are a stronger competitor, but UCMR 5 cannot test them, because its reporting limit is twice the trigger. We therefore used data from laboratories that report lower (Table 2); PFAS that were not measured counted as not detected (Supplementary Table 9). In California wells the trigger missed fewer later exceedances than the any-PFAS rule, by 4.1 percentage points for PFOS (95% CI 2.6 to 5.7) and 2.2 for PFOA (0.8 to 3.6), at almost the same workload. This held after weighting for resampling; in wells with all 13 PFAS measured, the PFOA interval reached zero. In the five states the trigger also missed fewer, but with more follow-up (42% against 34%). In France neither compound showed a clear difference (Supplementary Table 10).

**B. Adding other PFAS**
> Adding every other PFAS detection to the trigger did not pass its planned test. Against equal random additions, misses changed by −0.1 percentage points (95% CI −0.6 to 0.2) for PFOS and −0.4 (−1.0 to 0.1) for PFOA in California (adjusted p = 0.76 and 0.41), and by −2.1 (−3.9 to −0.4) and −0.8 (−2.6 to 0.9) in France (adjusted p = 0.06 and 0.76). Some exploratory intervals excluded zero, but none did after weighting (Supplementary Table 10), so the question remains open. EPA has proposed to keep only the PFOA and PFOS triggers⁴²; with those alone, misses of either compound rose by at most 0.3 percentage points.

**C. Variation**
> In California wells with a mean of at least 4 ng/L, large changes were rarer within a day than over weeks (exploratory; Supplementary Table 13). Results from one laboratory differed by more than 30% in 16% of pairs taken 1 to 45 days apart, against 1 to 3% of same-day pairs. A minority of wells caused this: 5% held about 70% of the variance. The median well varied little more over weeks than between same-day results analysed on two dates (difference 0.8 percentage points, 95% CI −0.3 to 2.9, for PFOS; 2.2, 0.8 to 4.2, for PFOA). Most of those same-day pairs also used two methods, so date and method cannot be separated. Variation rose with time between samples (Fig. 4a).

**D. Models**
> At the workload of the any-PFAS rule, boosting missed 2.4 (95% CI 1.3 to 3.6) and 2.9 (1.7 to 4.1) percentage points fewer exceedances nationally, and 1.8 to 2.6 fewer with only the predictors available in California or France (Supplementary Table 18). This gain did not transfer (Fig. 3b). In California the model ranked wells better than the first result alone (adjusted p = 0.002 and 0.020) but missed no fewer exceedances than the rule (0.4, −0.7 to 1.7; 0.6, −0.7 to 2.0). In France it ranked better for PFOS (adjusted p = 0.002) but not clearly for PFOA (p = 0.13), and did not clearly beat the rule (0.8, −1.6 to 3.6; −1.9, −5.0 to 0.6); for PFOA a gain of national size remains possible. The five states showed no clear gain. A table for use by hand improved on the first result for PFOS but not for PFOA (Supplementary Table 20).

**E. Risk control**
> Conformal risk control⁴⁵ sets a follow-up threshold meant to keep the expected miss rate below a target in similar systems. It did so in national cross-validation (21% of entry points followed up for PFOS at a 10% target) and came close in California wells. It failed elsewhere: averaged over left-out states, miss rates exceeded every target, reaching 36% at a 20% target, and in France a 10% target gave 17.4% for PFOS. Calibrating on states met the targets but raised the PFOS workload to 57%. Recalibration on 20 French units met the 10% target on average, but followed up 51% of points, and single draws ranged from 1 to 21% (Supplementary Tables 21 and 23).

## 4. Checked and sound; not checked
- **Read:** all 27 manuscript pages and all 11 figure files as images; the full supplement as text, with two of its pages as images.
- **Sound:** quoted values that I compared with Tables 1 and 2 and Supplementary Tables 1–8, 10–16, 18, 20, 23 and 26 agree. Display items are cited in order. Legends are under 350 words and define their error bars. There is no red-green contrast. Planned tests that failed are reported openly.
- **Not checked:** code, raw data, cited sources, or live journal pages (the profile reports 503 errors).

## 5. Recommendation
**Major revision**, for presentation only: the evidence supports one clear message, but dense paragraphs, unexplained duplicate results and side analyses keep a first-time reader from finding it.
