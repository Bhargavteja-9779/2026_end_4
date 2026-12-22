# Repeat sampling and chemical co-occurrence guide PFAS compliance follow up in drinking water {.title}

[Author One]^1^, [Author Two]^1^

^1^ [Department, Institution, City, Country]

Corresponding author: [name, e-mail]

# Abstract

Utilities often judge per- and polyfluoroalkyl substances (PFAS) from few samples, yet how well one result predicts later ones is poorly documented. Using 26,098 entry points in 10,228 United States water systems, we tested whether a first sample anticipates the decision reached by later samples. Among entry points first above 4 ng/L, 22% (PFOS) and 25% (PFOA) were not confirmed; first results missed 20% and 22% of later exceedances. Following up any PFAS detection reduced misses to 10% and 9% while revisiting 18% of entry points. Gradient boosting reduced them to 7% and 6% at equal effort. Calibrated miss rates held in new systems and later periods but not across unseen states. A trigger based on any sample at or above 12 ng/L flagged 1.8 to 1.9 times more entry points with four samples than with one. Follow-up rules should use all measured PFAS and account for sampling frequency.

# Introduction

Per- and polyfluoroalkyl substances (PFAS) are found in drinking water across the United States and elsewhere^1–4^. Occurrence is linked to industrial sites, military fire-training areas and wastewater plants^5,6^, and exposure is unevenly distributed^6,7^. Human exposure to these compounds is associated with several health outcomes^8^. In 2024 the US Environmental Protection Agency (EPA) set maximum contaminant levels (MCLs) of 4.0 ng/L for perfluorooctanoic acid (PFOA) and perfluorooctane sulfonic acid (PFOS)^9^. Compliance rests on a running annual average at each entry point to the distribution system. Before that average exists, utilities and regulators decide from a handful of samples: two for groundwater systems serving 10,000 people or fewer and four for most others^9^.

Decisions made from so few samples can be wrong in two ways. A high first result can fall back below the limit, as expected from regression to the mean^10^, and a low one can precede an exceedance. Repeated sampling elsewhere shows that the concern is real. In a North Carolina community, PFAS concentrations changed between two sampling times and the authors warned that infrequent sampling may miss contamination^11^. In two rivers, monthly grab samples failed to represent PFAS and other variable contaminants^12^. For finished drinking water, national evidence on how often the first decision is overturned has been lacking.

Several lines of work come close to this question. National and state studies predict or explain where PFAS occur^13–17^. EPA's hierarchical Bayesian occurrence model represents variation within systems, but it was built to estimate national occurrence, not to test decisions at individual entry points^18,19^. Recent preprints and data deposits using the Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) examine how non-detects are handled^20^, eligibility for reduced monitoring under censored reporting^21^ and how monitoring designs differ in sampling frequency and site-level disagreement across two national surveys^22^. A registered analysis plan will ask how certain each UCMR 5 flag is^23^. To our knowledge, none reports a held-out test in which information available at the first sample is used to predict the decision that later samples produce, or a follow-up rule whose miss rate is controlled and then checked in unseen states and later periods.

The question has become more pressing. In May 2026 EPA proposed a two-year exemption from the PFOA and PFOS deadline, with interim control measures for systems that have results at or above 12 ng/L^24^. A trigger that responds to any single high result may depend on how many samples a system happens to take.

Here we use the repeat samples in UCMR 5^25^ to answer five questions. How often does the first sample disagree with later ones? Which information available at that time improves the prediction? Can follow-up be allocated with a controlled miss rate? Does performance hold in unseen regions, states and later periods? How strongly does a single-result trigger depend on sampling frequency? We fixed the main analysis in a written protocol before fitting any model, and we report where the method we proposed did not help.

# Results

## First samples often disagree with later ones

UCMR 5 contained 26,098 entry points in 10,228 systems with a PFOS result and at least one later sample taken 30 days or more afterwards. The first sample is called the index sample. The outcome is whether the mean of the later samples exceeds 4.0 ng/L, with non-detects counted as zero as in the federal rule (Fig. 1a). The index sample never contributes to the outcome.

For PFOS, 1,677 entry points were above the MCL in the index sample, and 22% of these (95% confidence interval (CI) 20 to 25%) were not confirmed by the later mean. For PFOA the share was 25% (22 to 27%) of 1,599. In the other direction, the index sample missed 20% (18 to 22%) of the 1,626 later PFOS exceedances and 22% (19 to 24%) of the 1,535 PFOA exceedances. At the level of whole systems, 20% and 23% of flagged systems were not confirmed at any entry point.

Disagreement was greatest near the limit (Fig. 1b). Index results above 4 and up to 6 ng/L were followed by an exceedance in 59% of cases for PFOS and 62% for PFOA, compared with 93% and 87% above 12 ng/L. After a non-detect only 1.2% exceeded later, but non-detects are so common that they preceded 296 PFOS and 304 PFOA exceedances. Proximity to the limit was not the whole explanation. In 72% of unconfirmed PFOS cases and 71% of unconfirmed PFOA cases, no later sample contained a reportable amount. When the index and next samples both had reportable values, the median change was a factor of 1.15 for PFOS and 1.14 for PFOA.

Confirmation also depended on source water. In surface water, 35% of first PFOS exceedances and 34% of first PFOA exceedances were not confirmed, against 17% and 22% in groundwater (Supplementary Table 8). Surface water supplies usually had three later samples and groundwater supplies one, and a mean over a year smooths a single peak. With one later sample and the same index concentrations, the difference shrank to 7.2 percentage points for PFOS (95% CI 3.1 to 11.1) and 1.7 for PFOA (−2.8 to 6.0).

The pattern did not depend on which sample came first. In entry points with four samples, which are mostly surface water, treating the first, second, third or fourth as the index left 34–39% of PFOS and 34–43% of PFOA exceedances unconfirmed. It also persisted when the limit was moved from 4 to 5, 6, 8 or 12 ng/L (unconfirmed share 20–28% for PFOS and 24–36% for PFOA).

![**Fig. 1 Index samples and later outcomes.** a) Decision tested. Only information dated on or before the index sample is used to clear an entry point or to follow it up; the outcome comes from later samples alone. b) Share of entry points whose later mean exceeded 4.0 ng/L, by index concentration. Not detected means below the reporting limit of 4 ng/L; 4.0 includes results below 4.05 ng/L.](../figures/Figure_1.png){width=6.5in}

## Co-occurring PFAS and nearby results add information

We compared nine methods on held-out systems, using average precision because exceedances are rare (6.2% of entry points for PFOS) (Fig. 2, Supplementary Table 1). A logistic model using only the index result reached 0.755 for PFOS and 0.703 for PFOA. Adding the other PFAS in the same sample, earlier results at sibling entry points of the same system, location, and system characteristics raised this to 0.818 and 0.796 with gradient boosting. A random forest performed equally well (0.819 and 0.796).

The method we had proposed, boosting informed by a censored random-effects (CRE) model, brought no improvement. In the primary comparison set by the protocol, its average precision differed from that of the best other method, the random forest, by −0.0030 (95% CI −0.0086 to 0.0022) for PFOS and −0.0002 (−0.0069 to 0.0072) for PFOA. The differences from plain boosting were −0.0015 (−0.0038 to 0.0007) and 0.0004 (−0.0021 to 0.0033). We therefore use plain gradient boosting, which trained about six times faster than the forest, in the rest of the paper.

Removing predictor groups one at a time showed that they overlap (Supplementary Fig. 1). Removing the other PFAS alone did not reduce average precision, probably because the CRE score also carries that information; removing both reduced it by 0.010 (PFOS) and 0.011 (PFOA). Removing sibling and geographic information together cost 0.011 and 0.025. Keeping only the index result cost 0.081 and 0.100. UCMR 3 history and the utility questionnaire had no detectable effect.

Exceedances after a non-detect remained hard to foresee. Within that group boosting reached an average precision of only 0.067 for PFOS and 0.141 for PFOA, against a base rate near 1%, although it ranked entry points well (area under the receiver operating characteristic curve 0.83 and 0.87).

![**Fig. 2 Prediction of later exceedance from the index sample.** Average precision for a) PFOS and b) PFOA on held-out systems, with 95% confidence intervals from resampling whole systems. Predictions are averaged over five repeats of five-fold cross-validation. The dotted line is the share of entry points with a later exceedance.](../figures/Figure_2.png){width=6.5in}

## A simple follow-up rule halves missed exceedances

Acting only on index results above 4 ng/L meant revisiting 6.4% of entry points for PFOS and missing 20% of later exceedances (Table 1, Fig. 3). Following up any entry point with *any* PFAS detected raised the workload to 18% and roughly halved misses, to 10% (95% CI 8 to 11%) for PFOS and 9% (7 to 10%) for PFOA. Adding entry points with an earlier detection of the target compound at a sibling reduced misses further, to 6% and 5%, at a workload of about 26% for both.

At the same workload as the any-PFAS rule, gradient boosting missed 7% for PFOS and 6% for PFOA, which is 2.6 (95% CI 1.4 to 3.8) and 3.1 (1.8 to 4.3) percentage points lower. At the workload of the MCL rule, boosting offered little or no gain. Most of the benefit therefore came from using information already in the laboratory report, and a model added a smaller amount.

The gain was not simply a result of more follow-up. Had the extra entry points been chosen at random, misses would have been 16% for PFOS and 17% for PFOA, so the any-PFAS rule was better by 6.1 (95% CI 4.9 to 7.3) and 8.5 (7.1 to 10.0) percentage points. The advantage over random follow-up was present in groundwater and surface water, small and large systems, entry points first sampled in 2023 and later, and entry points with three later samples, where the outcome is measured best (Supplementary Table 7). Short-chain compounds were informative: when the target was not detected but perfluorobutane sulfonic acid (PFBS) was, a later exceedance was 6 times (PFOS) and 9 times (PFOA) as frequent as when PFBS was also absent. These comparisons were added after the protocol was written.

**Table 1. Missed exceedances under fixed rules and under gradient boosting at the same workload.** Values in brackets are 95% confidence intervals. A negative difference means that boosting missed fewer exceedances.

| Target | Follow-up rule | Followed up (%) | Missed (%) | Boosting, same workload (%) | Difference (points) |
|---|---|---|---|---|---|
| PFOS | Index result > 4 ng/L | 6.4 | 19.9 (17.8 to 22.1) | 19.2 | -0.7 (-1.5 to 0.0) |
| PFOS | Target detected | 6.7 | 18.2 (16.1 to 20.3) | 18.6 | 0.4 (-0.1 to 0.8) |
| PFOS | Any PFAS detected | 18.5 | 9.8 (8.3 to 11.5) | 7.3 | -2.6 (-3.8 to -1.4) |
| PFOS | Any PFAS, or detecting sibling | 26.2 | 5.8 (4.6 to 7.1) | 5.2 | -0.7 (-1.7 to 0.2) |
| PFOA | Index result > 4 ng/L | 6.1 | 21.7 (19.4 to 24.1) | 20.7 | -1.0 (-2.0 to 0.0) |
| PFOA | Target detected | 6.4 | 19.8 (17.5 to 22.2) | 19.6 | -0.2 (-1.0 to 0.6) |
| PFOA | Any PFAS detected | 18.5 | 8.7 (7.3 to 10.3) | 5.7 | -3.1 (-4.3 to -1.8) |
| PFOA | Any PFAS, or detecting sibling | 25.6 | 4.8 (3.6 to 5.9) | 3.5 | -1.2 (-2.3 to -0.2) |

![**Fig. 3 Follow-up workload and missed exceedances.** a, b) Share of later exceedances missed against share of entry points followed up. Curves are models ranked by predicted probability; symbols are fixed rules with 95% confidence intervals. c) Miss rate achieved by gradient boosting on held-out systems against the target set by conformal risk control. Labels give the workload; error bars are standard deviations over five repeats.](../figures/Figure_3.png){width=6.5in}

## Miss rates can be set in advance for new systems

Conformal risk control^26^ converts scores into a follow-up threshold whose expected miss rate stays at or below a chosen target for new systems similar to those used for calibration. With gradient boosting, targets of 5, 10 and 20% gave average miss rates of 4.2, 9.6 and 19.8% for PFOS and 4.6, 9.7 and 19.8% for PFOA. The matching workloads were 42, 20 and 7% and 35, 17 and 8% of entry points (Fig. 3c, Supplementary Table 3). A strict target is therefore costly: going from a 10% to a 5% miss rate about doubled the number of entry points revisited. With the index result alone, targets of 5 and 10% could be guaranteed only by following up every entry point.

## Control holds over time but weakens in unseen states

In EPA regions left out of training, boosting outperformed the index result alone in 17 of 18 region and compound combinations, with average precision from 0.39 to 0.87 (Fig. 4a). Left-out states were the harder test for risk control. With thresholds calibrated across systems, miss rates averaged over states were 9.3, 16.1 and 35.3% (PFOS) and 3.7, 13.6 and 22.8% (PFOA) for targets of 5, 10 and 20%, above the target in 5 of 6 cases (Fig. 4b). Pooled over all exceedances they stayed below it (2.8, 7.1 and 17.3% and 2.5, 6.1 and 15.5%), so the excess came from states with few exceedances. Treating states as the units of calibration brought the averages down to 3.5, 8.4 and 17.6% and 1.9, 7.0 and 17.5%, but at a 10% target the workload rose from 21% to 61% of entry points for PFOS and from 20% to 36% for PFOA.

In the chronological test we trained and calibrated on entry points whose sampling was complete by June 2024 and tested on those first sampled afterwards. Average precision was 0.839 for PFOS and 0.827 for PFOA. Miss rates for targets of 5, 10 and 20% were 3.1, 7.6 and 15.8% and 5.5, 8.2 and 19.2% on average over five calibration splits (Fig. 4c), close to or below the target. Single splits varied: at a 10% target they gave 4–14% for PFOS and 5–11% for PFOA. One calibration of this size therefore does not ensure that a particular year will meet the target.

![**Fig. 4 Performance under shift.** a) Average precision in left-out EPA regions for gradient boosting (filled) and the index result alone (open); only regions with at least ten later exceedances are shown. b) Miss rate averaged over left-out states, with systems or states as calibration units. c) Miss rate in entry points first sampled after June 2024, with thresholds calibrated on earlier data; error bars are standard deviations over five calibration splits. Dotted lines mark the target.](../figures/Figure_4.png){width=6.5in}

Performance was robust to moderate measurement error and degraded slowly with less training data (Supplementary Fig. 2). Adding log-scale error with a standard deviation of 0.2 to the index sample changed the average precision of boosting from 0.814 to 0.792 for PFOS. Training on a quarter of the systems gave 0.800. Raising the reporting limit to 8 ng/L at prediction time had a larger effect (0.612).

## Single-result triggers depend on sampling frequency

We used entry points with four samples to ask how the number of samples affects a trigger based on any result at or above 12 ng/L (Fig. 5). Averaged over all subsets of the samples, the expected number of triggered entry points rose from 66 with one sample to 117 with four for PFOS, a ratio of 1.8 (95% CI 1.6 to 2.0). For PFOA it rose from 35 to 66, a ratio of 1.9 (1.6 to 2.2). A trigger based on the mean did not rise with the number of samples; the ratios were 0.91 (0.79 to 1.03) and 0.86 (0.65 to 1.03). That a trigger on any sample cannot fall as samples are added follows from its definition; the finding is the size of the increase. Two systems with the same water can thus face different requirements because one was sampled more often.

![**Fig. 5 Trigger frequency and number of samples.** Number of entry points triggered with one to four samples, relative to one sample, for a) PFOS and b) PFOA. Solid lines: any sample at or above 12 ng/L. Dashed lines: mean at or above 12 ng/L. Shading shows 95% confidence intervals. All 6,425 entry points with four PFOS results (6,427 for PFOA) were used.](../figures/Figure_5.png){width=5.2in}

## Where follow-up still fails

At a threshold that misses 10% of later exceedances, every missed entry point had a non-detect for the target compound in its index sample, and 80% (PFOS) and 69% (PFOA) had no PFAS detected at all. About three-fifths (60% and 61%) had later means between 4 and 6 ng/L, compared with 32% and 40% of exceedances that were caught. The remaining misses are thus mostly small exceedances with no early chemical signal, which no rule based on the index sample can be expected to find.

# Discussion

A single PFAS result is an uncertain guide to the decision that later samples will support. Between a fifth and a quarter of first results above the MCL were not confirmed, and a similar share of later exceedances was missed. In surface water, where a year of samples was usually available, more than a third were not confirmed, so the overall figure may understate how often a running annual average would overturn a first result. The pattern did not depend on sample order, which points to fluctuation around a stable level more than to a trend. This is what regression to the mean predicts^10^, and it is consistent with the within-system variability already built into EPA's national model^18,19^. What the held-out test adds is its size at the scale where decisions are made.

The most useful result for utilities is also the simplest. PFAS are known to occur together^18,19^, and several have lower reporting limits than PFOS and PFOA in UCMR 5. A detection of any of them is therefore a warning even when the regulated compounds are not reported. Following up on that signal roughly halved missed exceedances, clearly outperformed random follow-up of the same size and needs no model. It does triple the number of entry points revisited compared with acting on MCL exceedances alone, and whether that is worthwhile depends on sampling budgets that we did not cost. Gradient boosting improved on it by about three percentage points at equal effort, which may justify its use by a state agency that manages thousands of entry points but probably not by a single small utility. The absence of any gain from our censored model is informative too: tree ensembles recovered the same information from the raw predictors, in line with their strong record on tabular data^27^.

Risk control makes the cost of caution explicit. An agency can choose an acceptable miss rate and see the workload it implies. However, the guarantee is an average over systems like those used for calibration. It does not cover each system or each calibration, and it did not hold on average across states absent from calibration unless states were treated as the units, at a much higher workload. Agencies should therefore calibrate with data from their own state where possible and check the achieved miss rate as new results arrive, as others have urged for machine learning in water treatment^28,29^.

The findings on the 12 ng/L trigger bear on a current proposal^24^. A rule that responds to any single result penalises frequent sampling: with four samples instead of one, the number of triggered entry points rose by 77% for PFOS and 89% for PFOA. A trigger based on an average, or one that states the number of samples to be considered, would avoid this effect. The proposal refers in different passages to "any" result and to the "most recent" results, and our analysis applies to the first reading. An any-result trigger is more protective, because it catches short-lived peaks, so the choice involves a value judgement that our analysis cannot settle.

Several limits apply. The outcome is itself measured from few samples; 74% of entry points had only one later sample, so some disagreement reflects noise in the outcome and not an error in the first decision. UCMR 5 results do not determine compliance, and our outcome imitates the averaging rule without replacing it. The reporting limit for PFOS and PFOA equals the MCL, so we cannot study fluctuations below 4 ng/L. The data do not identify laboratory error, changes in treatment or changes in source blending, any of which could explain why some high results were followed by non-detects. Results are unweighted and describe the sampled entry points, not all US supplies. All data come from one country and one programme, although the problem of deciding from few samples is general. State monitoring data with lower reporting limits would provide a valuable external test. Finally, the comparison of simple rules was not in the protocol and should be confirmed on new data.

Within those limits, the evidence supports three practices: treat a first result as provisional, use every PFAS in the laboratory report when choosing where to sample again, and define triggers so that they do not depend on how often a system is sampled.

# Methods

## Data

UCMR 5 required all public water systems serving more than 3,300 people, and a representative sample of smaller ones, to test finished water for 29 PFAS and lithium^25^. We used the occurrence file released in October 2026 (SHA-256 checksum in the repository), which holds 1,991,977 results from 10,313 systems collected between January 2023 and June 2026. The unit of analysis is the entry point, defined by system, facility and sampling point. Reporting limits were 4 ng/L for PFOS and PFOA and 3 to 5 ng/L for the other PFAS used as predictors. History came from UCMR 3^30^. The data contain no information on individuals, and no ethical approval was needed.

## Index sample, outcomes and exclusions

Samples at each entry point were ordered by date, because event codes and dates disagreed at 722 entry points. The first was the index sample. Later samples taken fewer than 30 days after it were discarded, and entry points without a remaining later sample were excluded (605 for PFOS and 606 for PFOA). For entry point $i$ with later results $c_{i1},\dots,c_{im_i}$, set to zero when below the reporting limit $L$, the primary outcome was

$$D_i=\mathbf{1}\left[\frac{1}{m_i}\sum_{j=1}^{m_i}c_{ij}\,\mathbf{1}(c_{ij}\ge L)\ \ge\ 4.05\ \text{ng/L}\right].$$

The value 4.05 ng/L reflects the two significant figures in which the MCL is expressed, as in EPA's own analysis^9^. The secondary outcome was any later result of at least 12 ng/L.

## Predictors and safeguards against leakage

Predictors formed seven groups: the index result; the other PFAS in the index sample (12 individual concentrations, number detected, maximum and sum); index results at sibling entry points dated on or before the index date; context (source water type, system size, season, lithium, number of later samples in the design); the utility questionnaire completed with the index sample; UCMR 3 history; and detection rates by state and three-digit postal area. The rates were computed from training data only, excluded the system being predicted and were shrunk towards broader averages. Unit tests confirm that altering all later samples leaves the predictors unchanged and that test-fold results do not influence the rates. All splits kept systems whole, because entry points of one system are related^31,32^.

## Methods compared

Three fixed rules flagged an index result above the MCL, any detection of the target, or any PFAS detection. Statistical methods were logistic regression on the index result, logistic regression on all predictors, a random forest^33^ and gradient boosting with LightGBM^34^. Settings were fixed in advance and are listed in the repository; no test result was used to choose them. Training on about 20,800 entry points took under one second for boosting and 5 seconds for the random forest on one processor core.

The censored random-effects model describes the log concentration $z_{ij}$ of sample $j$ at entry point $i$ as

$$z_{ij}=\mathbf{x}_i^{\top}\boldsymbol\beta+\tau u_i+\sigma\varepsilon_{ij},\qquad u_i,\varepsilon_{ij}\sim N(0,1),$$

with $z_{ij}$ left-censored at $\log L$^35,36^. The vector $\mathbf{x}_i$ holds an intercept, groundwater source, large system, number and maximum of other PFAS detected, and maximum sibling result. The marginal likelihood

$$\ell(\boldsymbol\beta,\tau,\sigma)=\sum_i\log\int\phi(u)\prod_{j}\left[\frac{1}{\sigma}\phi\!\left(\frac{z_{ij}-\eta_i(u)}{\sigma}\right)\right]^{1-\delta_{ij}}\Phi\!\left(\frac{\log L-\eta_i(u)}{\sigma}\right)^{\delta_{ij}}du,\quad \eta_i(u)=\mathbf{x}_i^{\top}\boldsymbol\beta+\tau u,$$

where $\delta_{ij}=1$ for non-detects, was maximised with 32-point Gauss–Hermite quadrature, analytic gradients and a small ridge penalty. Entry points with no detections were subsampled to 3,000 and reweighted. The predicted probability of $D_i$ integrates over $u_i$ given the index result only. CRE-informed boosting received the logit of this probability as an extra predictor.

## Evaluation

The main evaluation used five-fold cross-validation grouped by system and repeated with five seeds fixed in advance. The primary metric was average precision, which suits rare outcomes^37^; we also report the area under the receiver operating characteristic curve, the Brier score^38^ and the calibration slope (Supplementary Table 2). Predictions were averaged over seeds before comparison. Confidence intervals and two-sided p values came from 2,000 bootstrap samples of whole systems^39^, which treats the system as the independent unit. P values for the comparisons with CRE-informed boosting were adjusted by Holm's method^40^ within each compound and outcome, but not across them. The intervals describe sampling of systems and do not include variation from refitting the models.

Ablations removed one or two predictor groups. Geographic transfer left out each EPA region, and separately each of ten groups of states. The chronological test used entry points with all samples taken by 30 June 2024 for training and calibration and those first sampled later for testing; systems in the test set were removed from training. Robustness tests varied the number of training systems, added log-normal error to the concentrations in the index sample and raised the reporting limit at prediction time.

## Risk control

For a score $s$ and threshold $t$, the loss of system $g$ is the share of its later exceedances with $s<t$. Among $n$ calibration systems with at least one later exceedance and mean loss $\hat R(t)$, we chose

$$\hat t=\max\left\{t:\frac{n\,\hat R(t)+1}{n+1}\le\alpha\right\},$$

which bounds the expected loss at $\alpha$ for an exchangeable new system^26,41^. In each repeat three folds were used for training, one for calibration and one for testing. For left-out states we also used states as the exchangeable units, following work on hierarchical data^42^, with cross-validated scores in place of a separate calibration set; that variant is approximate.

## Workload comparison and trigger analysis

Each rule was compared with the model by following up the same number of entry points in order of predicted probability. Differences in miss rate were bootstrapped by system. The random comparison followed up every detection of the target plus the same number of other entry points as the any-PFAS rule, drawn at random; its miss rate is the exact expected value. For the trigger analysis we used entry points with exactly four samples. For $k=1,\dots,4$ we computed the share of all $k$-sample subsets that met the trigger and summed over entry points, which gives the expected number triggered with $k$ samples at random times.

## Departures from the protocol

The protocol was committed to the repository before any model was fitted; counts of agreement between the first sample and the four-sample mean had been seen by then and are listed in it. The matched-workload and random follow-up comparisons, the subgroup results, the adjusted source water comparison and the sensitivity checks on sample order and limit were added later and are exploratory.

## Use of a large language model

A large language model (Claude, Anthropic) was used extensively in this work: to search the literature, propose the study design, write and run the analysis code, and draft the manuscript. [The authors must state here what they checked, and confirm that they reviewed the code, results, references and text and take full responsibility for them.]

# Data availability

UCMR 5 and UCMR 3 occurrence data are available from the US EPA at https://www.epa.gov/dwucmr. The processed tables, source data for all figures and complete results are in the project repository [repository URL and archived DOI to be added].

# Code availability

Code, tests and the protocol are in the same repository [URL and DOI to be added]. The command `python run_all.py --mode full` regenerates every result, figure and table.

# Acknowledgements

[Funding statement, or: This research received no specific funding.]

# Author contributions

[Initials of each author and their contributions.]

# Competing interests

[The authors declare no competing interests. To be confirmed by all authors.]

# References

1\. Smalling, K. L. et al. Per- and polyfluoroalkyl substances (PFAS) in United States tapwater: Comparison of underserved private-well and public-supply exposures and associated health implications. *Environment International* **178**, 108033 (2023). https://doi.org/10.1016/j.envint.2023.108033.

2\. Andrews, D. Q. & Naidenko, O. V. Population-Wide Exposure to Per- and Polyfluoroalkyl Substances from Drinking Water in the United States. *Environmental Science & Technology Letters* **7**, 931–936 (2020). https://doi.org/10.1021/acs.estlett.0c00713.

3\. Cserbik, D. et al. Human exposure to per- and polyfluoroalkyl substances and other emerging contaminants in drinking water. *npj Clean Water* **6**, 16 (2023). https://doi.org/10.1038/s41545-023-00236-y.

4\. Wee, S. Y. & Aris, A. Z. Revisiting the “forever chemicals”, PFOA and PFOS exposure in drinking water. *npj Clean Water* **6**, 57 (2023). https://doi.org/10.1038/s41545-023-00274-6.

5\. Hu, X. C. et al. Detection of Poly- and Perfluoroalkyl Substances (PFASs) in U.S. Drinking Water Linked to Industrial Sites, Military Fire Training Areas, and Wastewater Treatment Plants. *Environmental Science & Technology Letters* **3**, 344–350 (2016). https://doi.org/10.1021/acs.estlett.6b00260.

6\. Liddie, J. M., Schaider, L. A. & Sunderland, E. M. Sociodemographic Factors Are Associated with the Abundance of PFAS Sources and Detection in U.S. Community Water Systems. *Environmental Science & Technology* **57**, 7902–7912 (2023). https://doi.org/10.1021/acs.est.2c07255.

7\. Maruzzo, A. J., Hernandez, A. B., Swartz, C. H., Liddie, J. M. & Schaider, L. A. Socioeconomic Disparities in Exposures to PFAS and Other Unregulated Industrial Drinking Water Contaminants in US Public Water Systems. *Environmental Health Perspectives* **133**, 017002 (2025). https://doi.org/10.1289/ehp14721.

8\. Committee on the Guidance on PFAS Testing and Health Outcomes et al. Guidance on PFAS Exposure, Testing, and Clinical Follow-Up. https://doi.org/10.17226/26156 (2022).

9\. US Environmental Protection Agency. PFAS National Primary Drinking Water Regulation. *Fed. Regist.* **89**, 32532–32757 (2024). https://www.federalregister.gov/documents/2024/04/26/2024-07773/pfas-national-primary-drinking-water-regulation.

10\. Barnett, A. G. Regression to the mean: what it is and how to deal with it. *International Journal of Epidemiology* **34**, 215–220 (2004). https://doi.org/10.1093/ije/dyh299.

11\. Hall, S. M. et al. PFAS levels in paired drinking water and serum samples collected from an exposed community in Central North Carolina. *Science of The Total Environment* **895**, 165091 (2023). https://doi.org/10.1016/j.scitotenv.2023.165091.

12\. Weber, N. et al. How reliable are estimates of trace contaminants in rivers based on monthly grab samples? *Environmental Sciences Europe* **38**, 37 (2026). https://doi.org/10.1186/s12302-025-01314-3.

13\. Tokranov, A. K. et al. Predictions of groundwater PFAS occurrence at drinking water supply depths in the United States. *Science* **386**, 748–755 (2024). https://doi.org/10.1126/science.ado6638.

14\. Dong, J., Tsai, G. & Olivares, C. I. Prediction of 35 Target Per- and Polyfluoroalkyl Substances (PFASs) in California Groundwater Using Multilabel Semisupervised Machine Learning. *ACS ES&T Water* **4**, 969–981 (2023). https://doi.org/10.1021/acsestwater.3c00134.

15\. Barton, K. E. et al. A data-driven approach to identifying PFAS water sampling priorities in Colorado, United States. *Journal of Exposure Science & Environmental Epidemiology* **35**, 414–424 (2024). https://doi.org/10.1038/s41370-024-00705-7.

16\. Wang, L. et al. Assessing features of PFAS groundwater occurrence using SHAP-enhanced machine learning. *Environmental Pollution* **408**, 128849 (2026). https://doi.org/10.1016/j.envpol.2026.128849.

17\. Khanal, N. B. & Elbakidze, L. Peril in the Pipeline: Unraveling the threads of PFAS contamination in U.S. drinking water systems. *PLOS ONE* **19**, e0299789 (2024). https://doi.org/10.1371/journal.pone.0299789.

18\. Cadwallader, A. et al. A Bayesian hierarchical model for estimating national PFAS drinking water occurrence. *AWWA Water Science* **4**, e1284 (2022). https://doi.org/10.1002/aws2.1284.

19\. US Environmental Protection Agency. *Per- and Polyfluoroalkyl Substances (PFAS) Occurrence and Contaminant Background Support Document for the Final PFAS National Primary Drinking Water Regulation* (2024). https://www.epa.gov/system/files/documents/2024-04/updated-technical-support-document-on-pfas-occurrence_final508.pdf.

20\. Lin, H. Y. When Nondetects Decide the Verdict: Left-Censored Data Handling and Compliance Decision Errors under Extreme Censoring. Preprint at https://doi.org/10.26434/chemrxiv.15012734/v1 (2026).

21\. Ghassemi, S. A. & Hajizadegan, S. Hidden eligibility below a public reporting limit: PFOA/PFOS triennial monitoring and the censored UCMR 5 record (code and data). *Zenodo* https://doi.org/10.5281/zenodo.25014673 (2026).

22\. Mashhout, H. O. Data and code for Similar counts, different sites: paired evaluation of PFAS monitoring designs across UCMR 3 and UCMR 5. *Zenodo* https://doi.org/10.5281/zenodo.25413179 (2026).

23\. Jogiya, D. Analysis plan: purchased water, how sure a flag is, and agreement with state data (EPA UCMR 5 PFAS results). *Open Science Framework* https://doi.org/10.17605/osf.io/3kx7q (2026).

24\. US Environmental Protection Agency. Extending the Compliance Deadline for the PFOA and PFOS Maximum Contaminant Levels. *Fed. Regist.* **91**, 29425–29448 (2026). https://www.federalregister.gov/documents/2026/05/20/2026-10086/extending-the-compliance-deadline-for-the-pfoa-and-pfos-maximum-contaminant-levels.

25\. US Environmental Protection Agency. Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) occurrence data, October 2026 release (2026). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.

26\. Angelopoulos, A. N., Bates, S., Fisch, A., Lei, L. & Schuster, T. Conformal risk control. Preprint at https://arxiv.org/abs/2208.02814 (2022).

27\. Grinsztajn, L., Oyallon, E. & Varoquaux, G. Why Do Tree-Based Models Still Outperform Deep Learning on Typical Tabular Data? *Advances in Neural Information Processing Systems 35* 507–520 (2022). https://doi.org/10.52202/068431-0037.

28\. Jiang, S., Yang, Y., Zhang, K., Mao, Y. & Cheng, X. Operational evidence standards for machine learning in wastewater treatment. *npj Clean Water* **9**, 55 (2026). https://doi.org/10.1038/s41545-026-00610-6.

29\. Liu, C., Balasubramanian, P., Zhang, P., Sun, X. & Li, F. Machine learning phosphate soft sensing from full-scale wastewater SCADA: data leakage, predictor availability and alert burden. *npj Clean Water* (2026). https://doi.org/10.1038/s41545-026-00647-7.

30\. US Environmental Protection Agency. Third Unregulated Contaminant Monitoring Rule (UCMR 3) occurrence data (2017). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.

31\. Roberts, D. R. et al. Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography* **40**, 913–929 (2017). https://doi.org/10.1111/ecog.02881.

32\. Kapoor, S. & Narayanan, A. Leakage and the reproducibility crisis in machine-learning-based science. *Patterns* **4**, 100804 (2023). https://doi.org/10.1016/j.patter.2023.100804.

33\. Breiman, L. Random Forests. *Machine Learning* **45**, 5–32 (2001). https://doi.org/10.1023/A:1010933404324.

34\. Ke, G. et al. LightGBM: a highly efficient gradient boosting decision tree. *Advances in Neural Information Processing Systems* **30** (2017). https://papers.nips.cc/paper/6907-lightgbm-a-highly-efficient-gradient-boosting-decision-tree.

35\. Tobin, J. Estimation of Relationships for Limited Dependent Variables. *Econometrica* **26**, 24 (1958). https://doi.org/10.2307/1907382.

36\. Helsel, D. R. Less than obvious - statistical treatment of data below the detection limit. *Environmental Science & Technology* **24**, 1766–1774 (1990). https://doi.org/10.1021/es00082a001.

37\. Saito, T. & Rehmsmeier, M. The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets. *PLOS ONE* **10**, e0118432 (2015). https://doi.org/10.1371/journal.pone.0118432.

38\. Brier, G. W. Verification of forecasts expressed in terms of probability. *Monthly Weather Review* **78**, 1–3 (1950). https://doi.org/10.1175/1520-0493(1950)078<0001:vofeit>2.0.co;2.

39\. Cameron, A. C., Gelbach, J. B. & Miller, D. L. Bootstrap-Based Improvements for Inference with Clustered Errors. *Review of Economics and Statistics* **90**, 414–427 (2008). https://doi.org/10.1162/rest.90.3.414.

40\. Holm, S. A simple sequentially rejective multiple test procedure. *Scand. J. Stat.* **6**, 65–70 (1979).

41\. Angelopoulos, A. N. & Bates, S. Conformal Prediction: A Gentle Introduction. *Foundations and Trends® in Machine Learning* **16**, 494–591 (2023). https://doi.org/10.1561/2200000101.

42\. Dunn, R., Wasserman, L. & Ramdas, A. Distribution-Free Prediction Sets for Two-Layer Hierarchical Models. *Journal of the American Statistical Association* **118**, 2491–2502 (2022). https://doi.org/10.1080/01621459.2022.2060112.
