# First PFAS samples are uncertain guides to later drinking water exceedances {.title}

[Author One]^1^, [Author Two]^1^

^1^ [Department, Institution, City, Country]

Corresponding author: [name, e-mail]

# Abstract

Utilities often judge per- and polyfluoroalkyl substances (PFAS) from few samples, yet how far a first result can be trusted is poorly documented. In 26,098 United States entry points, 22% (PFOS) and 25% (PFOA) of first results above 4 ng/L were not confirmed by later samples (usually one), and 20% and 22% of later exceedances were missed. With results reported only to about 4 ng/L, following up any PFAS detection roughly halved the misses. Under protocols fixed in advance, this outperformed equal-sized random follow-up in 6,252 California wells and at 6,005 French sampling points. Where California laboratories reported lower, the federal 2 ng/L trigger levels missed fewer still, and other PFAS added no confirmed benefit. A machine learning model’s small advantage did not transfer. Same-day results agreed closely but results weeks apart did not, suggesting that the water itself changes. First results are provisional, and low reporting limits matter.

# Introduction

Per- and polyfluoroalkyl substances (PFAS) are found in drinking water across the United States and elsewhere^1,2^. Occurrence is linked to industrial sites, military fire-training areas and wastewater plants^3,4^, and exposure is unevenly distributed^4,5^. Human exposure to these compounds is associated with several health outcomes^6^. In 2024 the US Environmental Protection Agency (EPA) set maximum contaminant levels (MCLs) of 4.0 ng/L for perfluorooctanoic acid (PFOA) and perfluorooctane sulfonic acid (PFOS)^7^. Compliance rests on a running annual average at each entry point to the distribution system. Before that average exists, utilities and regulators decide from a handful of samples: two for groundwater systems serving 10,000 people or fewer and four for most others^7^. The rule adds a safeguard: a system must sample quarterly if any regulated PFAS reaches a trigger level, which is 2.0 ng/L for PFOA and PFOS. It nevertheless accepts earlier results reported only down to the MCL as initial monitoring^7^.

Decisions made from so few samples can be wrong in two ways. A high first result can fall back below the limit, as expected from regression to the mean^8^, and a low one can precede an exceedance. Published evidence is mixed. A national tap-water survey reported limited variation over time at the few locations it revisited^1^, and one-off samples represented long-term risk well in a community supplied by a contaminated aquifer^9^. In a North Carolina community, PFAS concentrations changed between two sampling times and the authors warned that infrequent sampling may miss contamination^10^. Monthly concentrations at two contaminated military sites scattered widely around any trend^11^, and monthly grab samples failed to represent PFAS and other variable contaminants in two rivers^12^. For lead, compliance data have been used to show how uncertain a system's status can be^13^. For finished drinking water, national evidence on how often the first decision is overturned has been lacking.

Several lines of work come close to this question. National and state studies predict or explain where PFAS occur^14–19^. EPA's hierarchical Bayesian occurrence model represents variation within systems, but it was built to estimate national occurrence, not to test decisions at individual entry points^20,21^. Recent preprints and data deposits using the Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) and other recent work examine how non-detects are handled^22,23^, how often pairs of PFAS found together are found together again in the next sample (71–73% of cases)^24^, eligibility for reduced monitoring under censored reporting^25^ and how monitoring designs differ in sampling frequency and site-level disagreement across two national surveys^26^. A registered analysis plan will ask how certain each UCMR 5 flag is^27^. A recent assessment of the same programme concluded that many exceedances remain undetected because of low sample quality and infrequent sampling^28^. To our knowledge, none reports a held-out test in which information available at the first sample is used to predict the decision that later samples produce, or a follow-up rule whose miss rate is controlled and then checked on independent data.

Models for water quality are also rarely tested where they would be used. A review of studies on artificial intelligence in water regulation found that only 18% addressed assurance, such as explainability or trustworthiness^29^, and a review of machine learning in water treatment, which asks for validation on future or external data, found it in only 18% of 423 studies^30^. A recent preprint found that models of US drinking water contamination lost skill in regions left out of training^31^, and other work has begun to address transfer to new places^32^.

The question has become more pressing. In May 2026 EPA proposed a two-year exemption from the PFOA and PFOS deadline, with interim control measures for systems that have results at or above 12 ng/L^33^. A trigger that responds to any single high result may depend on how many samples a system happens to take.

Here we use the repeat samples in UCMR 5^34^ and three independent sets of monitoring data, from California, five other states and France^35–37^, to answer five questions. How often does the first sample disagree with later ones, and who is affected? Which information available at that time identifies the exceedances it misses? Do those findings hold in data from other programmes? Why do decisions change, and would more samples or lower reporting limits help? How strongly does a single-result trigger depend on sampling frequency? The national analysis, the California tests and the French tests each followed a protocol written in advance, the last two before any PFAS result from those sources had been tabulated. We report where the methods we proposed did not help.

# Results

## First samples often disagree with later ones

UCMR 5 contained 26,098 entry points in 10,228 systems with a PFOS result and at least one later sample taken 30 days or more afterwards. The first sample is called the index sample. The outcome is whether the mean of the later samples exceeds 4.0 ng/L, with non-detects counted as zero as in the federal rule (Fig. 1a). The index sample never contributes to the outcome.

For PFOS, 1,678 entry points were above the MCL in the index sample, and 22% of these (95% confidence interval (CI) 20 to 25%) were not confirmed by the later mean. For PFOA the share was 25% (22 to 28%) of 1,596. In the other direction, the index sample missed 20% (18 to 22%) of the 1,625 later PFOS exceedances and 22% (19 to 24%) of the 1,532 PFOA exceedances. At the level of whole systems, 20% and 23% of flagged systems were not confirmed at any entry point.

Most entry points (74%) had only one later sample. For these, 'not confirmed' means that two samples disagreed, not that the first was wrong. Disagreement was not confined to them. Where three or more later samples were available, mostly in surface water, 38% and 34% of first PFOS and PFOA exceedances were not confirmed, against 18% and 22% with one (Supplementary Table 20). The closest match to a compliance average was a subset of the California wells described below, in which each of the next four quarters had been sampled (776 wells for PFOS and 781 for PFOA). There the disagreement was smaller: 9% and 10% of first exceedances were not confirmed and 7% and 11% of later ones were missed (Supplementary Table 12). These shares resemble those for all California wells, so the lower error than in the national data probably reflects the wells and their monitoring more than the use of a yearly average.

Disagreement was greatest near the limit (Fig. 1b). Index results above 4 and up to 6 ng/L were followed by an exceedance in 60% of cases for PFOS and 62% for PFOA, compared with 93% and 87% above 12 ng/L. After a non-detect only 1.2% exceeded later, but non-detects are so common that they preceded 294 PFOS and 304 PFOA exceedances. Proximity to the limit was not the whole explanation. In 72% of unconfirmed PFOS cases and 71% of unconfirmed PFOA cases, no later sample contained a reportable amount. When the index and next samples both had reportable values, the median change was a factor of 1.15 for PFOS and 1.14 for PFOA.

Confirmation also depended on source water. In surface water, 35% of first PFOS exceedances and 34% of first PFOA exceedances were not confirmed, against 17% and 22% in groundwater (Supplementary Table 8). Surface water supplies usually had three later samples and groundwater supplies one, and a mean over a year smooths a single peak. With one later sample and the same index concentrations, the difference shrank to 7.2 percentage points for PFOS (95% CI 3.2 to 11.1) and 1.6 for PFOA (−2.8 to 5.9).

Treatment did not explain the disagreement. Among entry points where the utility never reported treatment that removes PFAS, 21% (95% CI 19 to 23%) of first PFOS exceedances and 23% (20 to 25%) of first PFOA exceedances were not confirmed, close to the shares for all entry points. Entry points where such treatment was reported with some samples and not others held only 4% and 4% of the unconfirmed exceedances (Supplementary Table 19).

These errors affect many people (Fig. 2). Systems with a later exceedance of either compound at one or more entry points serve 58 million people. In 217 of these 1,229 systems, serving 9.2 million, the first samples showed no exceedance at any entry point that later exceeded the limit. These are whole-system populations, and an affected entry point may supply only part of a system.

The pattern did not depend on which sample came first. In entry points with four samples, which are mostly surface water, treating the first, second, third or fourth as the index left 34–39% of PFOS and 34–43% of PFOA exceedances unconfirmed. It also persisted when the limit was moved from 4 to 5, 6, 8 or 12 ng/L (unconfirmed share 20–28% for PFOS and 25–36% for PFOA).

![**Fig. 1 Index samples and later outcomes.** a) Decision tested. Only information dated on or before the index sample is used to clear an entry point or to follow it up; the outcome comes from later samples alone. b) Share of entry points whose later mean exceeded 4.0 ng/L, by index concentration, with 95% confidence intervals from resampling whole systems. Not detected means below the reporting limit of 4 ng/L; 4.0 includes results below 4.05 ng/L.](../figures/Figure_1.png){width=6.5in}

![**Fig. 2 Later exceedances by state.** a) Share of entry points whose later mean exceeded 4.0 ng/L for PFOS or PFOA. b) Number of entry points where the first sample missed a later exceedance of at least one compound, and the number with a later exceedance. Each tile is a state or territory in its approximate position; other territories and tribal systems are not shown. Counts reflect sampling effort as well as contamination.](../figures/Figure_2.png){width=6.5in}

## Co-occurring PFAS and nearby results add information

We compared nine methods on held-out systems, using average precision because exceedances are rare (6.2% of entry points for PFOS) (Fig. 3, Supplementary Table 1). A logistic model using only the index result reached 0.756 for PFOS and 0.703 for PFOA. Adding the other PFAS in the same sample, earlier results at sibling entry points of the same system, location, and system characteristics raised this to 0.819 and 0.794 with gradient boosting. A random forest performed equally well (0.818 and 0.796).

The method we had proposed, boosting informed by a censored random-effects (CRE) model, brought no improvement. The primary comparison set by the protocol was with the best other method. For PFOS that was plain boosting, and the proposed method was slightly worse (difference in average precision −0.0032, 95% CI −0.0055 to −0.0011). For PFOA it was the random forest, and the two were level (0.0001, −0.0058 to 0.0071). Supplementary Table 1 gives all comparisons. We therefore use plain gradient boosting, which trained several times faster than the forest, in the rest of the paper.

The predictor groups overlap (Supplementary Fig. 1). Removing the other PFAS alone did not reduce average precision, probably because the CRE score also carries that information; removing both cost 0.009 (PFOS) and 0.012 (PFOA), and keeping only the index result cost 0.080 and 0.100. UCMR 3 history and the utility questionnaire had no detectable effect.

Predictor contributions^38^ show when the extra information matters (Fig. 3c). Where the target compound was detected, the index result supplied 71% (PFOS) and 64% (PFOA) of the absolute contribution to the prediction. Where it was not detected, that share fell to 29% and 25%, and the other PFAS and the other entry points of the same system together supplied 52% and 59%.

Exceedances after a non-detect remained hard to foresee. Within that group boosting reached an average precision of only 0.067 for PFOS and 0.143 for PFOA, against a base rate near 1%, although it ranked entry points well (area under the receiver operating characteristic curve 0.83 and 0.87).

![**Fig. 3 Prediction of later exceedance from the index sample.** Average precision for a) PFOS and b) PFOA on held-out systems, with 95% confidence intervals from resampling whole systems. Predictions are averaged over five repeats of five-fold cross-validation. The dotted line is the share of entry points with a later exceedance. c) Share of the absolute SHAP contributions to gradient boosting predictions by predictor group, for entry points where the target compound was or was not detected in the index sample. This model uses only the predictors that are also available in the state data.](../figures/Figure_3.png){width=6.5in}

## A simple follow-up rule halves missed exceedances

Acting only on index results above 4 ng/L meant revisiting 6.4% of entry points for PFOS and missing 20% of later exceedances (Table 1, Fig. 4). Following up any entry point with *any* PFAS detected raised the workload to 18% and roughly halved misses, to 10% (95% CI 8 to 12%) for PFOS and 9% (7 to 10%) for PFOA. Adding entry points with an earlier detection of the target compound at a sibling reduced misses further, to 6% and 5%, at a workload of 26% and 25%.

At the same workload as the any-PFAS rule, gradient boosting missed 7% for PFOS and 6% for PFOA, which is 2.6 (95% CI 1.4 to 3.8) and 3.1 (1.8 to 4.3) percentage points lower. At the workload of the MCL rule, boosting offered little or no gain. Most of the benefit therefore came from using information already in the laboratory report, and a model added a smaller amount.

The gain was not simply a result of more follow-up. Had the extra entry points been chosen at random, misses would have been 16% for PFOS and 17% for PFOA, so the any-PFAS rule was better by 6.0 (95% CI 4.8 to 7.2) and 8.4 (7.0 to 9.9) percentage points. The advantage over random follow-up was present in groundwater and surface water, small and large systems, entry points first sampled in 2023 and later, and entry points with three later samples, where the outcome is measured best (Supplementary Table 7). Short-chain compounds were informative: when the target was not detected but perfluorobutane sulfonic acid (PFBS) was, a later exceedance was 6 times (PFOS) and 9 times (PFOA) as frequent as when PFBS was also absent. These comparisons were added after the protocol was written.

Because one visit serves both compounds, the cost can be stated per visit. Acting on first results above the limit for either compound covered 2,273 entry points. The any-PFAS rule added 2,533 visits and found 180 further entry points with an exceedance, or one for every 14 visits (95% CI 12 to 16), against one for every 58 visits chosen at random. At the laboratory cost of $309 per sample used by EPA^39^, and one sample per visit, this is about $4,300 per exceedance found instead of $17,800. The rule also lowered the population of systems in which every later exceedance had been missed from 9.2 to 3.4 million.

**Table 1. Missed exceedances under fixed rules and under gradient boosting at the same workload.** Values in brackets are 95% confidence intervals. A negative difference means that boosting missed fewer exceedances.

| Target | Follow-up rule | Followed up (%) | Missed (%) | Boosting, same workload (%) | Difference (points) |
|---|---|---|---|---|---|
| PFOS | Index result > 4 ng/L | 6.4 | 19.8 (17.7 to 22.0) | 19.1 | −0.7 (−1.6 to 0.1) |
| PFOS | Target detected | 6.7 | 18.1 (15.9 to 20.2) | 18.4 | 0.3 (−0.1 to 0.7) |
| PFOS | Any PFAS detected | 18.4 | 9.8 (8.3 to 11.5) | 7.3 | −2.6 (−3.8 to −1.4) |
| PFOS | Any PFAS, or detecting sibling | 26.1 | 5.8 (4.6 to 7.1) | 5.2 | −0.7 (−1.6 to 0.2) |
| PFOA | Index result > 4 ng/L | 6.1 | 21.7 (19.4 to 24.1) | 20.9 | −0.8 (−1.9 to 0.1) |
| PFOA | Target detected | 6.3 | 19.8 (17.6 to 22.2) | 19.5 | −0.3 (−1.2 to 0.5) |
| PFOA | Any PFAS detected | 18.4 | 8.9 (7.4 to 10.4) | 5.8 | −3.1 (−4.3 to −1.8) |
| PFOA | Any PFAS, or detecting sibling | 25.5 | 4.8 (3.7 to 6.0) | 3.8 | −1.0 (−2.0 to −0.1) |

![**Fig. 4 Follow-up workload and missed exceedances.** a, b) Share of later exceedances missed against share of entry points followed up. Curves are models ranked by predicted probability; symbols are fixed rules with 95% confidence intervals. c) Miss rate achieved by gradient boosting on held-out systems against the target set by conformal risk control. Labels give the workload; error bars are standard deviations over five repeats.](../figures/Figure_4.png){width=6.5in}

## Miss rates can be set in advance for new systems

Conformal risk control^40^ converts scores into a follow-up threshold whose expected miss rate stays at or below a chosen target for new systems similar to those used for calibration. With gradient boosting, targets of 5, 10 and 20% gave average miss rates of 4.6, 9.8 and 19.7% for PFOS and 4.5, 9.6 and 19.7% for PFOA. The matching workloads were 40, 20 and 7% and 35, 17 and 8% of entry points (Fig. 4c, Supplementary Table 3). A strict target is therefore costly: going from a 10% to a 5% miss rate about doubled the number of entry points revisited. With the index result alone, targets of 5 and 10% could be guaranteed only by following up every entry point.

## Control holds over time but weakens in unseen states

In EPA regions left out of training, boosting outperformed the index result alone in 17 of 18 region and compound combinations, with average precision from 0.42 to 0.88 (Fig. 5a). Left-out states were the harder test for risk control. With thresholds calibrated across systems, miss rates averaged over states were 8.2, 18.4 and 36.1% (PFOS) and 3.8, 13.6 and 22.1% (PFOA) for targets of 5, 10 and 20%, above the target in 5 of 6 cases (Fig. 5b). Pooled over all exceedances they stayed below it (3.0, 7.1 and 17.4% and 2.4, 6.1 and 15.1%), so the excess came from states with few exceedances. Treating states as the units of calibration brought the averages down to 3.5, 6.8 and 17.7% and 2.1, 6.5 and 17.1%, but at a 10% target the workload rose from 22% to 63% of entry points for PFOS and from 20% to 37% for PFOA.

In the chronological test we trained and calibrated on entry points whose sampling was complete by June 2024 and tested on those first sampled afterwards. Average precision was 0.837 for PFOS and 0.832 for PFOA. Miss rates for targets of 5, 10 and 20% were 2.6, 7.3 and 16.4% and 4.8, 8.5 and 16.1% on average over five calibration splits (Fig. 5c), close to or below the target. Single splits varied: at a 10% target they gave 5–9% for PFOS and 5–12% for PFOA. One calibration of this size therefore does not ensure that a particular year will meet the target.

![**Fig. 5 Performance under shift.** a) Average precision in left-out EPA regions for gradient boosting (filled) and the index result alone (open); only regions with at least ten later exceedances are shown. b) Miss rate averaged over left-out states, with systems or states as calibration units. c) Miss rate in entry points first sampled after June 2024, with thresholds calibrated on earlier data; error bars are standard deviations over five calibration splits. Dotted lines mark the target.](../figures/Figure_5.png){width=6.5in}

For PFOS, average precision fell little with measurement error of about 20% (from 0.814 to 0.790) or with a quarter of the training systems (0.801), and more when the reporting limit was raised to 8 ng/L at prediction time (0.614; Supplementary Fig. 2).

## The rule holds in independent data but the model gain does not

We next asked whether these results hold outside the national programme (Fig. 6, Supplementary Tables 9–12). The first test used 6,252 untreated California wells in 2,079 systems, sampled since 2019, with models trained on national data from which all California systems had been removed. With results censored at the national reporting limits, 11% (PFOS) and 17% (PFOA) of first exceedances were not confirmed and 10% and 13% of later exceedances were missed. First results were therefore more reliable than in the national data, where the shares for groundwater were 17% and 22% unconfirmed.

The any-PFAS rule passed its test. It missed 6.0% of later PFOS exceedances and 4.6% of PFOA exceedances, against 8.5% and 10.6% for random follow-up of the same size. The differences were −2.4 percentage points (95% CI −3.7 to −1.4) and −5.9 (−7.9 to −4.1; adjusted p = 0.002 for both). Both are smaller than in the national data. Weighting for the chance that a well was sampled again, which was 85% after a detection of PFOS and 62% when nothing was detected, did not change the conclusion.

The model passed one test and failed the other. Applied without any change, gradient boosting ranked wells better than the index result alone, with average precision of 0.923 against 0.894 for PFOS and 0.883 against 0.849 for PFOA (adjusted p = 0.004 and 0.024). At the workload of the any-PFAS rule, however, it did not miss fewer exceedances; the differences were 0.4 points (−0.7 to 1.7) and 0.6 points (−0.7 to 2.0). The gain of about three points seen in the national data did not transfer. In a separate set of 1,702 California intakes, springs and treated points, the rule was again better than random follow-up, but the model was not clearly better than the index result alone.

France provided a test in another country and in distributed water^37^. Its regulatory monitoring gave 6,005 sampling points with repeat results in 2,821 management units. First results were no more reliable there: judged against the same 4 ng/L, 33% (PFOS) and 30% (PFOA) of first exceedances were not confirmed, and 31% and 22% of later exceedances were missed. The any-PFAS rule passed again. It missed 13.1% and 8.2%, against 22.0% and 14.3% for random follow-up of the same size, with differences of −8.9 points (−12.2 to −5.8) and −6.0 points (−9.5 to −3.0; adjusted p = 0.002 for both). The model trained in the United States ranked French points better than the index result alone for PFOS (0.680 against 0.570, adjusted p = 0.004) but not clearly for PFOA (0.701 against 0.663, p = 0.14), and it was not reliably better than the rule for either (0.8 points, −1.6 to 3.6; −1.9 points, −5.0 to 0.6). The limit that applies in France is 100 ng/L for the sum of 20 PFAS^41^. Of 88 first results above it, 59% were not confirmed later, although treatment or a change of source after the first result may explain part of this.

Risk control transferred to California but not fully to France. Thresholds calibrated on national systems for targets of 5, 10 and 20% gave miss rates of 5.4, 9.3 and 15.5% for PFOS and 5.0, 8.2 and 18.0% for PFOA in California wells (Fig. 6c), although at a 10% target 31% and 29% of wells had to be followed up. In France the same targets gave 3.2, 9.4 and 17.0% for PFOA but 5.8, 17.4 and 31.0% for PFOS, well above the two higher targets.

Records compiled by EPA from Massachusetts, New Jersey, Vermont, Michigan and Illinois gave a third test, mostly on samples taken before 2022. Across 4,786 sampling points, 22% and 17% of first exceedances were not confirmed, the same as the national share for PFOS and lower for PFOA. The any-PFAS rule was better than random follow-up when the states were pooled, with differences of −2.3 points (−3.7 to −1.2) for PFOS and −1.1 (−1.9 to −0.5) for PFOA, and the model was again no better than the rule. Within single states the advantage was clear only in Massachusetts. In New Jersey the difference was small, and in Vermont, Illinois and Michigan, with 17 to 33 later exceedances each, the intervals were too wide to tell.

![**Fig. 6 External validation.** a) Later exceedances missed by the any-PFAS rule minus those missed by random follow-up of the same size. b) Later exceedances missed by gradient boosting minus those missed by the any-PFAS rule at the same workload. Values below zero favour the first method named; bars are 95% confidence intervals and are cut at the edge of the plot. The shaded row is the US national analysis. All results were censored at the national reporting limits. c) Miss rate achieved in California wells against the target, with thresholds calibrated on national systems or on a random half of California systems.](../figures/Figure_6.png){width=6.5in}

## Federal trigger levels do better where laboratories report lower

Random follow-up is a weak competitor. The federal rule names a stronger one, its trigger levels, which UCMR 5 cannot test because its reporting limit for PFOA and PFOS is twice the trigger level. Most state and French laboratories report down to 1 or 2 ng/L, so we compared the rules there, under a further protocol (Table 2).

In California wells the federal trigger was better than the any-PFAS rule at UCMR 5 limits. It missed 3.3% of later PFOS exceedances and 2.9% of PFOA exceedances, against 7.4% and 5.1%. The differences were 4.1 (95% CI 2.6 to 5.7) and 2.2 (0.8 to 3.6) percentage points at almost the same workload (25% against 24% of wells). In the five states it also missed fewer, at a higher workload. In France the differences pointed the same way but were not clear (2.0 points, −0.5 to 4.5, and 2.3 points, −0.4 to 5.4).

EPA has proposed to remove the trigger levels for all PFAS except PFOA and PFOS^42^. This would change little here. With the PFOA and PFOS triggers alone, the share of later exceedances missed rose by at most 0.3 percentage points for either compound in any of the three data sets.

Following up every other PFAS detection in addition to the trigger did not pass its test. Compared with adding the same number of points at random, misses changed by −0.1 and −0.4 points in California (adjusted p = 0.76 and 0.41) and by −2.1 and −0.8 points in France (adjusted p = 0.06 and 0.76). Other PFAS are therefore mainly a substitute for a low reporting limit. Compared with following up only detections of PFOA or PFOS at UCMR 5 limits, they reduced misses of PFOS from 10.1% to 7.4% in California and from 24.1% to 13.3% in France. Where results reach 2 ng/L, the trigger levels are the better guide.

**Table 2. Follow-up rules and the reporting limit they need.** Share of points followed up and of later exceedances missed, with 95% confidence intervals from resampling whole systems. Results as reported by the laboratories; for the first two rules, results below UCMR 5 limits were treated as not detected.

| Data | Followed up when | Reporting limit needed (ng/L) | Followed up (%) | PFOS exceedances missed (%) | PFOA exceedances missed (%) |
|---|---|---|---|---|---|
| California wells | PFOA or PFOS detected | 4 | 17 | 10.1 (7.6–12.9) | 9.3 (6.9–11.9) |
| California wells | Any PFAS detected (this study) | 3–5 | 24 | 7.4 (5.3–9.9) | 5.1 (3.4–6.9) |
| California wells | Federal trigger levels | 2 | 25 | 3.3 (2.0–5.0) | 2.9 (1.7–4.3) |
| California wells | Federal trigger or any PFAS detected | 2 or lower | 32 | 2.9 (1.7–4.5) | 2.3 (1.2–3.5) |
| France | PFOA or PFOS detected | 4 | 9 | 24.1 (19.3–29.1) | 13.1 (7.9–18.8) |
| France | Any PFAS detected (this study) | 3–5 | 17 | 13.3 (9.8–16.8) | 9.4 (5.1–14.2) |
| France | Federal trigger levels | 2 | 16 | 11.3 (8.2–14.4) | 7.0 (3.5–11.3) |
| France | Federal trigger or any PFAS detected | 2 or lower | 34 | 6.8 (4.4–9.4) | 4.7 (1.7–8.5) |
| Five states | PFOA or PFOS detected | 4 | 29 | 6.5 (4.8–8.5) | 8.5 (6.8–10.4) |
| Five states | Any PFAS detected (this study) | 3–5 | 34 | 5.3 (3.8–7.0) | 7.3 (5.8–9.0) |
| Five states | Federal trigger levels | 2 | 42 | 2.6 (1.6–3.9) | 2.2 (1.2–3.4) |
| Five states | Federal trigger or any PFAS detected | 2 or lower | 53 | 2.2 (1.2–3.3) | 1.6 (0.8–2.6) |

## A simple table and local calibration help put the results to use

For results that stop at about 4 ng/L, a utility needs neither the model nor new software to use these findings. Table 3 gives the chance of a later exceedance from two facts in every laboratory report: the first result and the number of other PFAS detected. After a non-detect the chance was 0.8% (PFOS) and 0.6% (PFOA) when nothing else was found, and 5% and 9% when three or more other PFAS were. Applied unchanged to independent data, the table ranked points better than the first result alone for PFOS, with average precision of 0.908 against 0.894 in California wells and 0.608 against 0.570 in France (adjusted p = 0.016 and 0.021), but not for PFOA (p = 0.82 and 0.68). The number of later exceedances was 1.10 (PFOS) and 1.08 (PFOA) times the number expected from the table in California and 0.90 and 0.74 times in France. The model ranked points better than the table everywhere (Supplementary Table 16).

**Table 3. Chance that later samples exceed the limit, by first result and number of other PFAS detected.** Values are percentages of points whose later mean exceeded 4.0 ng/L, with the number of points in brackets. The US columns give the values to use; the others show what happened in independent data, – where there were fewer than 20 points. US values from fewer than 20 points are uncertain. Results at UCMR 5 reporting limits, 3 to 5 ng/L.

| First result (ng/L) | Other PFAS | PFOS, US | PFOS, California | PFOS, France | PFOA, US | PFOA, California | PFOA, France |
|---|---|---|---|---|---|---|---|
| Not detected | 0 | 0.8 (21,294) | 1 (4,753) | 1 (4,972) | 0.6 (21,293) | 1 (4,753) | 0 (4,972) |
| Not detected | 1 or 2 | 3.9 (2,126) | 5 (397) | 8 (427) | 4.1 (2,280) | 7 (566) | 3 (505) |
| Not detected | 3 or more | 5.5 (938) | 6 (190) | 5 (151) | 8.6 (865) | 9 (170) | 2 (252) |
| 4 to 6 | 0 | 58 (129) | 59 (61) | 25 (40) | 60 (118) | – (12) | – (18) |
| 4 to 6 | 1 or 2 | 65 (241) | 72 (86) | 43 (67) | 59 (269) | 60 (96) | 64 (28) |
| 4 to 6 | 3 or more | 54 (352) | 59 (70) | 42 (80) | 63 (398) | 52 (124) | 43 (67) |
| >6 to 12 | 0 | 79 (58) | 88 (32) | – (16) | 78 (37) | – (6) | – (7) |
| >6 to 12 | 1 or 2 | 89 (178) | 94 (108) | 71 (35) | 81 (94) | 89 (65) | – (14) |
| >6 to 12 | 3 or more | 88 (422) | 93 (118) | 77 (92) | 87 (548) | 93 (231) | 76 (62) |
| >12 | 0 | 42 (5) | – (6) | – (9) | 81 (7) | – (1) | – (6) |
| >12 | 1 or 2 | 95 (65) | 99 (110) | 62 (29) | 64 (6) | 100 (26) | – (12) |
| >12 | 3 or more | 93 (290) | 98 (321) | 87 (87) | 88 (180) | 97 (202) | 81 (62) |

Recalibration on local data repaired average risk control in France. With the US model unchanged and the threshold set on 20 French management units with a later exceedance, the mean miss rate at a 10% target was 9.4% for PFOS and 8.6% for PFOA (Supplementary Table 15). The mean hides a wide spread. Single draws of 20 units gave 1 to 21% for PFOS and 1 to 21% for PFOA (5th to 95th percentile), and even with 80 units the range for PFOS was 4 to 16%. The workload was also high, at 45% of points for PFOS with 80 units.

## Disagreement arises between dates and tracks other changes in the water

The state data explain why a first result can mislead. In California wells with a mean of at least 4 ng/L, two results from the same day differed little: after removing identical pairs, which may be repeated records, the standard deviation of a single result was about 9% for PFOS and 7% for PFOA. For samples taken up to 45 days apart it was 24% for both compounds, and for samples more than four years apart 41% (Fig. 7a). Changing laboratories was not the reason: for pairs up to 45 days apart analysed by the same laboratory it was also 24%. Measurement repeatability therefore accounts for a small part of the disagreement. Most of it arises between sampling dates and grows slowly with time.

If the water itself changes, other constituents measured by other methods should change at the same time. They did (Fig. 7b, Supplementary Table 14). In a test fixed in advance, larger changes in PFAS between consecutive samples from a well went with larger changes in nitrate, with rank correlations of 0.29 (95% CI 0.22 to 0.34) for PFOS and 0.27 (0.19 to 0.34) for PFOA, and in electrical conductivity, with 0.22 (0.13 to 0.30) and 0.19 (0.10 to 0.26; all adjusted p ≤ 0.004). Chloride, sulfate and dissolved solids behaved in the same way, and the associations remained when each well was compared only with itself. Between the thirds of sample pairs with the smallest and the largest changes in nitrate, the standard deviation of a PFOS result rose from 20% to 45%. PFOS and PFOA also rose and fell together over time (correlation 0.64), whereas their differences between same-day results were unrelated (0.05, −0.03 to 0.12), as expected if the shared changes are in the water and not in the analysis. The direction differed between wells. In 183 wells with at least eight pairs, more nitrate went with clearly more PFOS in 9% and with clearly less in 7%, both more often than chance allows (p = 0.0005 for the spread, within-well permutation), and PFOA was similar (8% and 7%). A linear trend explained 27% (PFOS) and 25% (PFOA) of the variance within wells with long records, and a common season explained almost none.

We also asked whether a change in nitrate tells a utility when to test for PFAS again. This was not confirmed. Adding it to the distance from the limit raised the average precision for a reversed decision by 0.060 (−0.004 to 0.118) for PFOS and 0.050 (0.001 to 0.093) for PFOA (adjusted p = 0.10 for both).

A lower reporting limit helped. California laboratories usually report down to 2 ng/L, so results just under the limit carry information (Fig. 7c). Wells first reported between 3 and 4 ng/L later exceeded the limit in 32% (PFOS) and 36% (PFOA) of cases, compared with less than 1% of wells with no detection. Even just above the limit, at up to 5 ng/L, only 70% and 66% did. When a fifth of wells were followed up, using these low values reduced missed exceedances from 9.7% to 5.4% for PFOS and from 7.5% to 3.9% for PFOA. With a tenth of wells it made no difference, because most of that effort goes to wells that are clearly above the limit. No concentration gave a safe lower cut-off. A band chosen so that at most 5% of wells below it would later exceed the limit could be set in only 44% (PFOS) and 61% (PFOA) of random halves of the systems, and in the other halves 9% and 8% exceeded it. The upper band was more dependable: first results of at least 5.25 ng/L (PFOS) and 5.75 ng/L (PFOA) were followed by an exceedance in 95% of cases in the other halves for both compounds.

Averaging more recent samples did not help. In 1,614 wells with at least eight sampled quarters, decisions based on the most recent quarter disagreed with the mean of the next four quarters in 4.2% (PFOS) and 4.4% (PFOA) of wells; with the mean of four quarters the shares were 4.3% and 4.6% (Fig. 7d, Supplementary Table 13). The five other states gave the same picture at a higher level of error. In national entry points with four samples, where most repeats fall within a year, using two samples instead of one reduced wrong decisions slightly, from 3.2% to 2.5% for PFOS and from 3.3% to 3.0% for PFOA, by avoiding unconfirmed exceedances at the price of more missed ones. The gain was clear for PFOS only; the interval for PFOA reached zero.

![**Fig. 7 Why decisions change.** a) Standard deviation of a single result on the log scale, estimated from pairs of results in California wells with a mean of at least 4 ng/L, by time between samples. Same-day pairs include identical records. b) Rank correlation between the size of the change in PFAS and the size of the change in other constituents of the same well between consecutive samples, adjusted for time between samples and mean concentration; grey, correlation between changes in PFOS and in PFOA over time and between same-day results. c) Share of California wells whose later mean exceeded 4.0 ng/L, by first result at the reporting limits used in the state. ND, not detected. d) Share of points where the mean of the most recent one to four sampled quarters gave a different decision from the mean of the next four. Filled symbols, California wells; open symbols, five other states. Bars are 95% confidence intervals.](../figures/Figure_7.png){width=6.5in}

## Single-result triggers depend on sampling frequency

We used entry points with four samples to ask how the number of samples affects a trigger based on any result at or above 12 ng/L (Fig. 8). Averaged over all subsets of the samples, the expected number of triggered entry points rose from 67 with one sample to 118 with four for PFOS, a ratio of 1.8 (95% CI 1.6 to 2.0). For PFOA it rose from 35 to 66, a ratio of 1.9 (1.7 to 2.2). A trigger based on the mean did not rise with the number of samples; the ratios were 0.91 (0.79 to 1.03) and 0.86 (0.65 to 1.05). The direction follows from the definition of the trigger; the finding is the size of the increase. In California wells, where concentrations are steadier, four sampled quarters gave ratios of only 1.16 (1.12 to 1.21) and 1.33 (1.25 to 1.44). Two systems with the same water can thus face different requirements because one was sampled more often.

![**Fig. 8 Trigger frequency and number of samples.** Number of entry points triggered with one to four samples, relative to one sample, for a) PFOS and b) PFOA. Solid lines: any sample at or above 12 ng/L. Dashed lines: mean at or above 12 ng/L. Grey squares: any sample at or above 12 ng/L in California wells with eight sampled quarters. Shading and bars show 95% confidence intervals. All 6,390 entry points with four PFOS results (6,392 for PFOA) were used.](../figures/Figure_8.png){width=5.2in}

## Where follow-up still fails

At a threshold that misses 10% of later exceedances, every missed entry point had a non-detect for the target compound in its index sample, and 79% (PFOS) and 69% (PFOA) had no PFAS detected at all. About three-fifths (62% and 63%) had later means between 4 and 6 ng/L, compared with 32% and 40% of exceedances that were caught. The remaining misses are thus mostly small exceedances with no early chemical signal, which no rule based on the index sample can be expected to find.

# Discussion

A single PFAS result is an uncertain guide to the decision that later samples will support. In the national data, between a fifth and a quarter of first results above the MCL were not confirmed, and a similar share of later exceedances was missed. State records from five other states gave broadly similar rates, California wells were steadier and French supplies were less so. Part of the difference may reflect source type, because surface water supplies changed more than groundwater in the national data. No single error rate applies everywhere. The earlier reports of limited variation over time^1,9^ and of wide scatter^10,11^ can both be right, because a change that is small compared with the range of PFAS concentrations is large enough to cross a limit of 4 ng/L.

The state data also show where the error comes from. Two results from the same day agreed within about a tenth, and results weeks or years apart did not. PFAS changed most when nitrate and dissolved salts changed, and the two PFAS moved together over time but not between same-day results. These constituents are measured by separate methods, so analytical error is an unlikely explanation. A plausible cause is that the mixture of water drawn by a well shifts, for example as pumping or water levels change. Such shifts are documented for other contaminants: in public supply wells in Modesto, California, summer pumping drew younger water with more nitrate and uranium from shallow depths, while in Albuquerque idle wells let water move between layers^43^. The varying direction of the relationship fits this, because nitrate-rich shallow water carries PFAS in some places and not in others. We have no pumping or water-level records to test the explanation directly, and a sample taken from the wrong tap would leave the same signature. Regression to the mean^8^ explains why high first results fall back, but here it is joined by real movement in the water, consistent with the within-system variability built into EPA's national model^20,21^.

Three practical points follow. Re-analysing a stored sample is unlikely to settle a doubtful decision. Averaging a longer run of recent samples predicted the next year no better than the latest result in regularly monitored wells, so continued sampling matters more than a long average, particularly near the limit. And although PFAS changes with nitrate, the evidence is not yet strong enough to use nitrate as a prompt for new PFAS tests.

For utilities, the best follow-up rule depends on how low the laboratory reports. PFAS are known to occur together^20,21^, and several have lower reporting limits than PFOS and PFOA in UCMR 5. A detection of any of them is a warning even when the regulated compounds are not reported. Following up on that signal roughly halved missed exceedances nationally. It outperformed random follow-up in the national data, in California wells and French supplies, where the tests were fixed in advance, and in five other states taken together. The margin ranged from about one to nine percentage points. It needs no model and no new measurement, and in the national data it found an exceedance for about a quarter of the laboratory cost of random follow-up. That cost excludes staff time and any treatment that follows, and the rule still more than doubles the entry points revisited compared with acting on exceedances of either compound alone.

The rule has a clear limit. Where laboratories reported lower, the trigger levels of the federal rule missed fewer exceedances in California and the five states, and we could not confirm that other PFAS add anything to them. Our results thus support the federal trigger levels and the low reporting limits that they need. The any-PFAS rule is for results that stop at about 4 ng/L, which include all of UCMR 5 and which the federal rule accepts as initial monitoring. Such a non-detect does not show that a sampling point is below the trigger level, and the other PFAS in the report help to decide where to sample again first.

The model results carry a different lesson. In national cross-validation, gradient boosting beat the simple rule by about three percentage points, with confidence intervals that excluded zero. In three independent sources of data that advantage could not be confirmed, although the model usually still ranked points better than the first result alone. Had we stopped at internal validation, we would have recommended a model that offers most users nothing beyond a rule they can apply by hand. This supports calls for tests on future or external data before machine learning is used in water management^30,44^ and matches guidance in other fields^45^. Our own censored model gave no gain at any stage, in line with the strong record of tree ensembles on tabular data^46^.

Models remain useful where an agency must choose a miss rate and plan the workload. Thresholds set on national data gave close to the intended miss rates in California wells but not for PFOS in France. The guarantee is an average over systems like those used for calibration, and it also failed on average across states left out of the national calibration unless states were treated as the units, at a much higher workload. Setting the threshold on local results corrected this on average in France, but a small local sample leaves a wide margin, so agencies should check the achieved miss rate as new results arrive.

The findings on the 12 ng/L trigger bear on a current proposal^33^. A rule that responds to any single result penalises frequent sampling: with four samples instead of one, the number of triggered entry points rose by 77% for PFOS and 89% for PFOA nationally, and by 16% and 33% in the steadier California wells. A trigger based on an average, or one that states the number of samples to be considered, would avoid this effect. The proposal refers in different passages to "any" result and to the "most recent" results, and our analysis applies to the first reading. An any-result trigger is more protective, because it catches short-lived peaks, so the choice involves a value judgement that our analysis cannot settle.

Several limits apply. The outcome is itself measured from few samples; 74% of national entry points had only one later sample, and disagreement between two single samples does not show which of them was closer to the annual mean. Treatment in the national data is as reported by the utilities, and changes of source or blending are not recorded. None of the data sets determines compliance, and our outcome imitates the averaging rule without replacing it. California wells are sources, not entry points, and wells with detections were resampled more often; weighting addresses this only as far as the measured variables explain it. The records from the five states mix raw and treated water, and French results describe distributed water, so changes in treatment or supply may add to disagreement there. French points were also resampled more often after a detection. Same-day pairs usually come from one laboratory and probably one batch, so day-to-day drift within a laboratory is counted here as change in the water. Results are unweighted and describe the sampled points, not all US supplies. The data come from two high-income countries with established monitoring.

Within those limits, the evidence supports three practices: treat a first result as provisional; obtain results down to 2 ng/L and, where these are lacking, use every PFAS in the laboratory report when choosing where to sample again; and define triggers so that they do not depend on how often a system is sampled.

# Methods

## Data

UCMR 5 required all public water systems serving more than 3,300 people, and a representative sample of smaller ones, to test finished water for 29 PFAS and lithium^34^. We used the occurrence file released in October 2026 (SHA-256 checksum in the repository), which holds 1,991,977 results from 10,313 systems collected between January 2023 and June 2026. The unit of analysis is the entry point, defined by system, facility and sampling point. Reporting limits were 4 ng/L for PFOS and PFOA and 3 to 5 ng/L for the other PFAS used as predictors. History came from UCMR 3^47^. Populations served came from the federal drinking water information system^48^. The data contain no information on individuals, and no ethical approval was needed.

## Index sample, outcomes and exclusions

Samples at each entry point were ordered by date, because event codes and dates disagreed at 731 entry points. In 150 sampling events some PFAS had been collected on another date; results of different dates were kept apart, and repeated results of one date were averaged. The first was the index sample. Later samples taken fewer than 30 days after it were discarded, and entry points without a remaining later sample were excluded (606 for PFOS and 609 for PFOA). For entry point $i$ with later results $c_{i1},\dots,c_{im_i}$, set to zero when below the reporting limit $L$, the primary outcome was

$$D_i=\mathbf{1}\left[\frac{1}{m_i}\sum_{j=1}^{m_i}c_{ij}\,\mathbf{1}(c_{ij}\ge L)\ \ge\ 4.05\ \text{ng/L}\right].$$

The value 4.05 ng/L reflects the two significant figures in which the MCL is expressed, as in EPA's own analysis^7^. The secondary outcome was any later result of at least 12 ng/L.

## Predictors and safeguards against leakage

Predictors formed seven groups: the index result; the other PFAS in the index sample (12 individual concentrations, number detected, maximum and sum); index results at sibling entry points dated on or before the index date; context (source water type, system size, season, lithium, number of later samples in the design); the utility questionnaire completed with the index sample; UCMR 3 history; and detection rates by state and three-digit postal area. The rates were computed from training data only, excluded the system being predicted and were shrunk towards broader averages. Unit tests confirm that altering all later samples leaves the predictors unchanged and that test-fold results do not influence the rates. All splits kept systems whole, because entry points of one system are related^49,50^.

## Methods compared

Three fixed rules flagged an index result above the MCL, any detection of the target, or any PFAS detection. Statistical methods were logistic regression on the index result, logistic regression on all predictors, a random forest^51^ and gradient boosting with LightGBM^52^. Settings were fixed in advance and are listed in the repository; no test result was used to choose them. Training on about 20,800 entry points took about one second or less for boosting and 5 seconds for the random forest on one processor core.

The censored random-effects model describes the log concentration $z_{ij}$ of sample $j$ at entry point $i$ as

$$z_{ij}=\mathbf{x}_i^{\top}\boldsymbol\beta+\tau u_i+\sigma\varepsilon_{ij},\qquad u_i,\varepsilon_{ij}\sim N(0,1),$$

with $z_{ij}$ left-censored at $\log L$^53,54^. The vector $\mathbf{x}_i$ holds an intercept, groundwater source, large system, number and maximum of other PFAS detected, and maximum sibling result. The marginal likelihood

$$\ell(\boldsymbol\beta,\tau,\sigma)=\sum_i\log\int\phi(u)\prod_{j}\left[\frac{1}{\sigma}\phi\!\left(\frac{z_{ij}-\eta_i(u)}{\sigma}\right)\right]^{1-\delta_{ij}}\Phi\!\left(\frac{\log L-\eta_i(u)}{\sigma}\right)^{\delta_{ij}}du,\quad \eta_i(u)=\mathbf{x}_i^{\top}\boldsymbol\beta+\tau u,$$

where $\delta_{ij}=1$ for non-detects, was maximised with 32-point Gauss–Hermite quadrature, analytic gradients and a small ridge penalty. Entry points with no detections were subsampled to 3,000 and reweighted. The predicted probability of $D_i$ integrates over $u_i$ given the index result only. CRE-informed boosting received the logit of this probability as an extra predictor.

## Treatment

Utilities report treatment with every UCMR 5 sample. A sample was counted as treated when activated carbon or ion exchange was listed, or when these, nanofiltration, reverse osmosis or biologically active carbon were listed as changes made after testing for PFAS. Entry points were grouped by whether this applied to none, all or some of their samples. The definition was fixed in a sixth protocol before the result was seen, but after all other analyses.

## Evaluation

The main evaluation used five-fold cross-validation grouped by system and repeated with five seeds fixed in advance. The primary metric was average precision, which suits rare outcomes^55^; we also report the area under the receiver operating characteristic curve, the Brier score^56^ and the calibration slope (Supplementary Table 2). Predictions were averaged over seeds before comparison. Confidence intervals and two-sided p values came from 2,000 bootstrap samples of whole systems^57^, which treats the system as the independent unit. P values for the comparisons with CRE-informed boosting were adjusted by Holm's method^58^ within each compound and outcome, but not across them. The intervals describe sampling of systems and do not include variation from refitting the models.

Ablations removed one or two predictor groups. Geographic transfer left out each EPA region, and separately each of ten groups of states. The chronological test used entry points with all samples taken by 30 June 2024 for training and calibration and those first sampled later for testing; systems in the test set were removed from training. Robustness tests varied the number of training systems, added log-normal error to the concentrations in the index sample and raised the reporting limit at prediction time.

## Risk control

For a score $s$ and threshold $t$, the loss of system $g$ is the share of its later exceedances with $s<t$. Among $n$ calibration systems with at least one later exceedance and mean loss $\hat R(t)$, we chose

$$\hat t=\max\left\{t:\frac{n\,\hat R(t)+1}{n+1}\le\alpha\right\},$$

which bounds the expected loss at $\alpha$ for an exchangeable new system^40^. In each repeat three folds were used for training, one for calibration and one for testing. For left-out states we also used states as the exchangeable units, following work on hierarchical data^59^, with cross-validated scores in place of a separate calibration set; that variant is approximate.

## Workload comparison and trigger analysis

Each rule was compared with the model by following up the same number of entry points in order of predicted probability. Differences in miss rate were bootstrapped by system. The random comparison followed up every detection of the target plus the same number of other entry points as the any-PFAS rule, drawn at random; its miss rate is the exact expected value. For the trigger analysis we used entry points with exactly four samples. For $k=1,\dots,4$ we computed the share of all $k$-sample subsets that met the trigger and summed over entry points, which gives the expected number triggered with $k$ samples at random times.

## External validation

The protocol for this part was committed to the repository before any California concentration, detection rate or outcome had been tabulated. We used all laboratory results for the same 13 PFAS in the state's public files from 2019 to November 2026^35^. The primary set was wells whose sampling point name showed no treatment, blending or process position, so that treatment could not explain changes. Results from the same day were averaged and non-detects set to zero. The index sample was the first with both PFOS and PFOA. Later samples were taken 30 days to 36 months afterwards; they were averaged by calendar quarter and then over quarters, because sampling was irregular, and compared with 4.05 ng/L.

Three confirmatory tests were specified, each adjusted by Holm's method over the two compounds: the any-PFAS rule misses fewer exceedances than random follow-up of equal size; gradient boosting has a higher average precision than logistic regression on the index result; and at the workload of the rule, boosting misses fewer exceedances than the rule. Results were first censored at the UCMR 5 reporting limits. Both models were trained on national data without California and applied unchanged. Predictors that California lacks were left out: the questionnaire, lithium, UCMR 3 history, location rates and the number of later samples. The tests were repeated with inverse-probability weights^60^ from a logistic model for being resampled, given the index results, system size and year, and on intakes, springs and treated points.

The second source was EPA's compilation of drinking water results from state agencies^36^. We kept states that reported non-detects and had at least 200 repeatedly sampled points. In the New Jersey records every result without a concentration carries a reporting limit with a "less than" sign, so these were taken as non-detects. The definitions were as above, and the model for each state was trained without California and without that state.

The French tests followed a third protocol, committed before any French result had been tabulated. The files contain regulatory results for distributed water with reporting limits of usually 1 to 2 ng/L^37^. The sampling point was the upstream installation where one was given and otherwise the distribution network; management units served as systems. Samples and outcomes were defined as for California and the same three tests were used, with models trained on all US national data. Source water, system size and two PFAS that are not measured in France were left out of the model. The US limit was applied so that the same decision was tested everywhere.

## Comparison with federal trigger levels

A fifth protocol was committed after all other analyses, when we noticed that we had not compared our rule with the one in force. It was written with knowledge of the results above but before any result for the trigger levels. The federal trigger was met when PFOA or PFOS was at least 2.0 ng/L, when PFHxS, PFNA or HFPO-DA was at least 5 ng/L, or when the hazard index (HFPO-DA, PFHxS and PFNA divided by 10 ng/L and PFBS by 2,000 ng/L) was at least 0.5. HFPO-DA is not measured in France. Results were used as reported by the laboratories, for the rules and for the outcome, except for the two rules at UCMR 5 limits. The planned test compared following up every other PFAS detection, in addition to the trigger, with adding the same number of points at random; it was adjusted by Holm's method over two compounds and two places. The first row for each data set in Table 2 was added after the results were known.

## Use in practice

A fourth protocol fixed these analyses before they were run, but after the California and French outcomes had been used in the tests above; they are therefore weaker evidence. Table 3 has twelve cells fixed in advance, with values (x + 0.5)/(n + 1) from x later exceedances among n national entry points; California was left out when the table was tested there. For local calibration, thresholds were set on random draws of 10 to 80 local systems with a later exceedance and tested on the rest, 500 times. For nitrate, we predicted whether consecutive samples of a well fell on different sides of the limit, using logistic regression on the distance of the first result from the limit, its side and the time between samples, with and without the change in nitrate, in five-fold cross-validation by system.

## Changes in other constituents

This test was also fixed in the third protocol. We took consecutive PFAS samples from California wells with a mean of at least 4 ng/L, 30 days to 24 months apart and with the compound detected in both, and matched nitrate, conductivity, chloride, sulfate and dissolved solids measured within 14 days of each. The absolute log ratios of the PFAS and of the other constituent were ranked, a linear dependence on the ranks of time between samples and mean concentration was removed, and the residuals were correlated. The four tests (two PFAS with nitrate and conductivity) were adjusted by Holm's method. The comparison within wells and the test of direction, which shuffled nitrate changes within each well 2,000 times, were added after the result was known.

## Variation, reporting limits and number of samples

Variation was estimated in California wells with a mean of at least 4 ng/L from pairs of detected results: for a pair with log ratio $r$, the variance of a single result is $r^2/2$. Values were averaged within wells and then over wells for each interval of time; same-day pairs were pooled directly. The value of low reporting limits was measured by five-fold cross-validation within California, with the same outcome and with predictors either as reported or censored at national limits. For the number of samples we used points with at least eight sampled quarters, based decisions on the mean of the last one to four of the first four, and compared them with the mean of the next four. Decision bands were estimated on random halves of the systems and checked on the other half, 100 times.

Predictor contributions are SHAP values for trees^38^, computed for held-out systems and summed within groups before taking absolute values.

## Statistics and reproducibility

The unit of analysis was the entry point, well or sampling point, and the independent unit was the water system (in France the management unit). Sample sizes were set by the available records. Supplementary Table 17 describes each data set, with medians, interquartile ranges and maxima because concentrations were strongly skewed.

All tests were two-sided with an alpha level of 0.05. Except for the test of direction, p values and 95% confidence intervals came from 2,000 bootstrap samples of whole systems. The percentile interval was used, and the p value is twice the smaller share of bootstrap differences on either side of zero, with one added to numerator and denominator, so the smallest possible value before adjustment is 0.001. We chose this method because results within a system are related, and because it needs no assumption of normality, which neither concentrations nor differences in average precision satisfy. It relies on a large number of independent systems; the smallest set in a planned test had 38 systems. The test of direction shuffled values within wells 2,000 times. Holm's method was applied within each planned test as stated above, and across the tests for Table 3 and those for the federal trigger levels over both compounds and both regions. Every planned test, with its sample size, estimate and adjusted p value, is listed in Supplementary Table 18. Comparisons described as exploratory are given with confidence intervals and should not be read as tests of hypotheses.

Seeds were fixed, and a complete second run in a separate copy of the repository gave identical results. The main counts for all four data sets were also recalculated from the original files with separate code.

## Departures from the protocols

The first protocol was committed to the repository before any model was fitted. It states what was known at that time: counts of agreement between the first sample and the four-sample mean had been seen by then and are listed in it. The matched-workload and random follow-up comparisons, the subgroup results, the adjusted source water comparison and the sensitivity checks on sample order and limit were added later and are exploratory. In the external part, the second protocol specified only the first test and the disagreement rates for the five states; the model comparison there, the number of samples outside California, the trigger analysis in wells, the predictor contributions, the population estimates and the costs were added after the California results were known.

After the analysis was complete, we recalculated the main counts from the raw files with separate code. The French counts agreed. The national counts did not, because the 150 events with several collection dates had been treated as single samples, which let some later results into the first sample. We corrected this and repeated all national analyses and all models trained on them; the two calculations then agreed exactly. Two findings changed. Our proposed model, level with plain boosting before, became slightly worse for PFOS, and the small gain from a second sample was no longer clear for PFOA.

## Use of a large language model

A large language model (Claude, Anthropic) was used extensively in this work: to search the literature, propose the study design, write and run the analysis code, and draft the manuscript. [To be completed truthfully by the authors before submission: who checked which parts of the design, code, results, references and text, what they changed, and that they take full responsibility for the work. See the verification record supplied with this manuscript.]

# Data availability

UCMR 5 and UCMR 3 occurrence data are available from the US EPA at https://www.epa.gov/dwucmr. California results are available from the State Water Resources Control Board and the compiled state results from EPA's PFAS Analytic Tools. French results are on data.gouv.fr; addresses are in refs. 35–37. The processed tables, source data for all figures and complete results are in the project repository [repository URL and archived DOI to be added].

# Code availability

Code, tests and the six protocols are in the same repository [URL and DOI to be added]. The command `python run_all.py --mode full` regenerates every result, figure and table.

# Acknowledgements

[Funding statement, or: This research received no specific funding.]

# Author contributions

[Initials of each author and their contributions.]

# Competing interests

[The authors declare no competing interests. To be confirmed by all authors.]

# References

1\. Smalling, K. L. et al. Per- and polyfluoroalkyl substances (PFAS) in United States tapwater: Comparison of underserved private-well and public-supply exposures and associated health implications. *Environment International* **178**, 108033 (2023). https://doi.org/10.1016/j.envint.2023.108033.

2\. Wee, S. Y. & Aris, A. Z. Revisiting the “forever chemicals”, PFOA and PFOS exposure in drinking water. *npj Clean Water* **6**, 57 (2023). https://doi.org/10.1038/s41545-023-00274-6.

3\. Hu, X. C. et al. Detection of Poly- and Perfluoroalkyl Substances (PFASs) in U.S. Drinking Water Linked to Industrial Sites, Military Fire Training Areas, and Wastewater Treatment Plants. *Environmental Science & Technology Letters* **3**, 344–350 (2016). https://doi.org/10.1021/acs.estlett.6b00260.

4\. Liddie, J. M., Schaider, L. A. & Sunderland, E. M. Sociodemographic Factors Are Associated with the Abundance of PFAS Sources and Detection in U.S. Community Water Systems. *Environmental Science & Technology* **57**, 7902–7912 (2023). https://doi.org/10.1021/acs.est.2c07255.

5\. Maruzzo, A. J., Hernandez, A. B., Swartz, C. H., Liddie, J. M. & Schaider, L. A. Socioeconomic Disparities in Exposures to PFAS and Other Unregulated Industrial Drinking Water Contaminants in US Public Water Systems. *Environmental Health Perspectives* **133**, 017002 (2025). https://doi.org/10.1289/ehp14721.

6\. Committee on the Guidance on PFAS Testing and Health Outcomes et al. Guidance on PFAS Exposure, Testing, and Clinical Follow-Up. https://doi.org/10.17226/26156 (2022).

7\. US Environmental Protection Agency. PFAS National Primary Drinking Water Regulation. *Fed. Regist.* **89**, 32532–32757 (2024). https://www.federalregister.gov/documents/2024/04/26/2024-07773/pfas-national-primary-drinking-water-regulation.

8\. Barnett, A. G. Regression to the mean: what it is and how to deal with it. *International Journal of Epidemiology* **34**, 215–220 (2004). https://doi.org/10.1093/ije/dyh299.

9\. Bradley, P. M. et al. Tapwater exposures, residential risk, and mitigation in a PFAS-impacted-groundwater community. *Environmental Science: Processes & Impacts* **27**, 1368–1388 (2025). https://doi.org/10.1039/d5em00005j.

10\. Hall, S. M. et al. PFAS levels in paired drinking water and serum samples collected from an exposed community in Central North Carolina. *Science of The Total Environment* **895**, 165091 (2023). https://doi.org/10.1016/j.scitotenv.2023.165091.

11\. Steele, M., Griffith, C. & Duran, C. Monthly Variations in Perfluorinated Compound Concentrations in Groundwater. *Toxics* **6**, 56 (2018). https://doi.org/10.3390/toxics6030056.

12\. Weber, N. et al. How reliable are estimates of trace contaminants in rivers based on monthly grab samples? *Environmental Sciences Europe* **38**, 37 (2026). https://doi.org/10.1186/s12302-025-01314-3.

13\. Schwetschenau, S. E., Small, M. J. & Vanbriesen, J. M. Using Compliance Data to Understand Uncertainty in Drinking Water Lead Levels in Southwestern Pennsylvania. *Environmental Science & Technology* **54**, 8857–8867 (2020). https://doi.org/10.1021/acs.est.9b07303.

14\. Tokranov, A. K. et al. Predictions of groundwater PFAS occurrence at drinking water supply depths in the United States. *Science* **386**, 748–755 (2024). https://doi.org/10.1126/science.ado6638.

15\. McMahon, P. B. et al. Perfluoroalkyl and Polyfluoroalkyl Substances in Groundwater Used as a Source of Drinking Water in the Eastern United States. *Environmental Science & Technology* **56**, 2279–2288 (2022). https://doi.org/10.1021/acs.est.1c04795.

16\. George, S. & Dixit, A. A machine learning approach for prioritizing groundwater testing for per-and polyfluoroalkyl substances (PFAS). *Journal of Environmental Management* **295**, 113359 (2021). https://doi.org/10.1016/j.jenvman.2021.113359.

17\. Barton, K. E. et al. A data-driven approach to identifying PFAS water sampling priorities in Colorado, United States. *Journal of Exposure Science & Environmental Epidemiology* **35**, 414–424 (2024). https://doi.org/10.1038/s41370-024-00705-7.

18\. Wang, L. et al. Assessing features of PFAS groundwater occurrence using SHAP-enhanced machine learning. *Environmental Pollution* **408**, 128849 (2026). https://doi.org/10.1016/j.envpol.2026.128849.

19\. Gao, S., Jia, T., Xu, Q., Tian, X. & Gang, S. Environmental Susceptibility to PFAS Occurrence in California Public Supply Groundwater Wells: Reporting-Limit-Aware Machine Learning with Spatial and Temporal Validation. *Water* **18**, 2723 (2026). https://doi.org/10.3390/w18212723.

20\. Cadwallader, A. et al. A Bayesian hierarchical model for estimating national PFAS drinking water occurrence. *AWWA Water Science* **4**, e1284 (2022). https://doi.org/10.1002/aws2.1284.

21\. US Environmental Protection Agency. *Per- and Polyfluoroalkyl Substances (PFAS) Occurrence and Contaminant Background Support Document for the Final PFAS National Primary Drinking Water Regulation* (2024). https://www.epa.gov/system/files/documents/2024-04/updated-technical-support-document-on-pfas-occurrence_final508.pdf.

22\. Lin, H. Y. When Nondetects Decide the Verdict: Left-Censored Data Handling and Compliance Decision Errors under Extreme Censoring. Preprint at https://doi.org/10.26434/chemrxiv.15012734/v1 (2026).

23\. Kharel, G., Kirilenko, A. P., Harvey, O. R. & Zou, C. B. Censoring-aware models quantify systematic underestimation of PFAS occurrence in US drinking-water monitoring. *Cell Reports Sustainability* **3**, 100893 (2026). https://doi.org/10.1016/j.crsus.2026.100893.

24\. Yang, H. et al. PFAS Occurrence and Mixture Composition in U.S. Public Water Systems. *Toxics* **14**, 1126 (2026). https://doi.org/10.3390/toxics14121126.

25\. Ghassemi, S. A. & Hajizadegan, S. Hidden eligibility below a public reporting limit: PFOA/PFOS triennial monitoring and the censored UCMR 5 record (code and data). *Zenodo* https://doi.org/10.5281/zenodo.25014673 (2026).

26\. Mashhout, H. O. Data and code for Similar counts, different sites: paired evaluation of PFAS monitoring designs across UCMR 3 and UCMR 5. *Zenodo* https://doi.org/10.5281/zenodo.25413179 (2026).

27\. Jogiya, D. Analysis plan: purchased water, how sure a flag is, and agreement with state data (EPA UCMR 5 PFAS results). *Open Science Framework* https://doi.org/10.17605/osf.io/3kx7q (2026).

28\. Singer, L., Sankary, N. & Pagilla, K. Monitoring limitations and challenges in implementation of drinking water PFAS standards in US public water systems. *Environmental Monitoring and Assessment* **198**, 871 (2026). https://doi.org/10.1007/s10661-026-15715-1.

29\. Wang, Y., Wilchek, M. & Batarseh, F. A. From data to policy: a systematic review of AI in water regulations and compliance. *npj Clean Water* **9**, 33 (2026). https://doi.org/10.1038/s41545-026-00555-w.

30\. Jiang, S., Yang, Y., Zhang, K., Mao, Y. & Cheng, X. Operational evidence standards for machine learning in wastewater treatment. *npj Clean Water* **9**, 55 (2026). https://doi.org/10.1038/s41545-026-00610-6.

31\. Newton, T. J. AquaContam: machine-learning models of drinking-water contamination learn who is monitored as much as where contamination occurs. Preprint at https://doi.org/10.31223/x51v3g (2026).

32\. Zheng, Y. et al. Deep representation learning enables cross-basin water quality prediction under data-scarce conditions. *npj Clean Water* **8**, 33 (2025). https://doi.org/10.1038/s41545-025-00466-2.

33\. US Environmental Protection Agency. Extending the Compliance Deadline for the PFOA and PFOS Maximum Contaminant Levels. *Fed. Regist.* **91**, 29425–29448 (2026). https://www.federalregister.gov/documents/2026/05/20/2026-10086/extending-the-compliance-deadline-for-the-pfoa-and-pfos-maximum-contaminant-levels.

34\. US Environmental Protection Agency. Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) occurrence data, October 2026 release (2026). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.

35\. California State Water Resources Control Board, Division of Drinking Water. Laboratory results for public water systems, 2019 to November 2026 (2026). https://www.waterboards.ca.gov/drinking_water/certlic/drinkingwater/EDTlibrary.html.

36\. US Environmental Protection Agency. PFAS Analytic Tools: drinking water (state) data (2026). https://awsedap.epa.gov/public/extensions/PFAS_Tools/PFAS_Tools.html.

37\. Ministère chargé de la Santé, France. Résultats du contrôle sanitaire de l’eau distribuée commune par commune, 2021 to 2026 (2026). https://www.data.gouv.fr/datasets/resultats-du-controle-sanitaire-de-leau-distribuee-commune-par-commune.

38\. Lundberg, S. M. et al. From local explanations to global understanding with explainable AI for trees. *Nature Machine Intelligence* **2**, 56–67 (2020). https://doi.org/10.1038/s42256-019-0138-9.

39\. US Environmental Protection Agency. *Economic Analysis for the Final Per- and Polyfluoroalkyl Substances National Primary Drinking Water Regulation*. EPA-815-R-24-001 (2024). https://www.epa.gov/system/files/documents/2024-04/pfas-npdwr_final-rule_ea.pdf.

40\. Angelopoulos, A. N., Bates, S., Fisch, A., Lei, L. & Schuster, T. Conformal risk control. Preprint at https://arxiv.org/abs/2208.02814 (2022).

41\. European Parliament and Council. Directive (EU) 2020/2184 on the quality of water intended for human consumption. *Off. J. Eur. Union* **L 435**, 1–62 (2020). https://eur-lex.europa.eu/eli/dir/2020/2184/oj.

42\. US Environmental Protection Agency. Rescission of Regulatory Determinations and Removal of Related Provisions for Four PFAS Substances (PFHxS, PFNA, HFPO-DA (GenX), and the Mixture of These Three PFAS Plus PFBS). *Fed. Regist.* **91**, 29413–29425 (2026). https://www.federalregister.gov/documents/2026/05/20/2026-10085/rescission-of-regulatory-determinations-and-removal-of-related-provisions-for-four-pfas-substances.

43\. Bexfield, L. M. & Jurgens, B. C. Effects of Seasonal Operation on the Quality of Water Produced by Public-Supply Wells. *Groundwater* **52**, 10–24 (2014). https://doi.org/10.1111/gwat.12174.

44\. Liu, C., Balasubramanian, P., Zhang, P., Sun, X. & Li, F. Machine learning phosphate soft sensing from full-scale wastewater SCADA: data leakage, predictor availability and alert burden. *npj Clean Water* (2026). https://doi.org/10.1038/s41545-026-00647-7.

45\. Collins, G. S. et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ* **385**, e078378 (2024). https://doi.org/10.1136/bmj-2023-078378.

46\. Grinsztajn, L., Oyallon, E. & Varoquaux, G. Why Do Tree-Based Models Still Outperform Deep Learning on Typical Tabular Data? *Advances in Neural Information Processing Systems 35* 507–520 (2022). https://doi.org/10.52202/068431-0037.

47\. US Environmental Protection Agency. Third Unregulated Contaminant Monitoring Rule (UCMR 3) occurrence data (2017). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.

48\. US Environmental Protection Agency. Safe Drinking Water Information System, public water system inventory, third quarter 2026 (2026). https://echo.epa.gov/tools/data-downloads.

49\. Roberts, D. R. et al. Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography* **40**, 913–929 (2017). https://doi.org/10.1111/ecog.02881.

50\. Kapoor, S. & Narayanan, A. Leakage and the reproducibility crisis in machine-learning-based science. *Patterns* **4**, 100804 (2023). https://doi.org/10.1016/j.patter.2023.100804.

51\. Breiman, L. Random Forests. *Machine Learning* **45**, 5–32 (2001). https://doi.org/10.1023/A:1010933404324.

52\. Ke, G. et al. LightGBM: a highly efficient gradient boosting decision tree. *Advances in Neural Information Processing Systems* **30** (2017). https://papers.nips.cc/paper/6907-lightgbm-a-highly-efficient-gradient-boosting-decision-tree.

53\. Tobin, J. Estimation of Relationships for Limited Dependent Variables. *Econometrica* **26**, 24 (1958). https://doi.org/10.2307/1907382.

54\. Helsel, D. R. Less than obvious - statistical treatment of data below the detection limit. *Environmental Science & Technology* **24**, 1766–1774 (1990). https://doi.org/10.1021/es00082a001.

55\. Saito, T. & Rehmsmeier, M. The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets. *PLOS ONE* **10**, e0118432 (2015). https://doi.org/10.1371/journal.pone.0118432.

56\. Brier, G. W. Verification of forecasts expressed in terms of probability. *Monthly Weather Review* **78**, 1–3 (1950). https://doi.org/10.1175/1520-0493(1950)078<0001:vofeit>2.0.co;2.

57\. Cameron, A. C., Gelbach, J. B. & Miller, D. L. Bootstrap-Based Improvements for Inference with Clustered Errors. *Review of Economics and Statistics* **90**, 414–427 (2008). https://doi.org/10.1162/rest.90.3.414.

58\. Holm, S. A simple sequentially rejective multiple test procedure. *Scand. J. Stat.* **6**, 65–70 (1979).

59\. Dunn, R., Wasserman, L. & Ramdas, A. Distribution-Free Prediction Sets for Two-Layer Hierarchical Models. *Journal of the American Statistical Association* **118**, 2491–2502 (2022). https://doi.org/10.1080/01621459.2022.2060112.

60\. Seaman, S. R. & White, I. R. Review of inverse probability weighting for dealing with missing data. *Statistical Methods in Medical Research* **22**, 278–295 (2011). https://doi.org/10.1177/0962280210395740.
