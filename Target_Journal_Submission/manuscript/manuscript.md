# Repeat sampling and chemical co-occurrence guide PFAS compliance follow up in drinking water {.title}

[Author One]^1^, [Author Two]^1^

^1^ [Department, Institution, City, Country]

Corresponding author: [name, e-mail]

# Abstract

Utilities often judge per- and polyfluoroalkyl substances (PFAS) from few samples, yet how well one result predicts later ones is poorly documented. Using {{n_ep}} entry points in {{n_sys}} United States water systems, we tested whether a first sample anticipates the decision reached by later samples. Among entry points first above 4 ng/L, {{unc_PFOS}}% (PFOS) and {{unc_PFOA}}% (PFOA) were not confirmed; first results missed {{mis_PFOS}}% and {{mis_PFOA}}% of later exceedances. Following up any PFAS detection reduced misses to {{any_miss_PFOS}}% and {{any_miss_PFOA}}% while revisiting {{any_fu_PFOS}}% of entry points. Gradient boosting reduced them to {{gbm_miss_PFOS}}% and {{gbm_miss_PFOA}}% at equal effort. Calibrated miss rates held in new systems and later periods but not across unseen states. A trigger based on any sample at or above 12 ng/L flagged {{trg_PFOS}} to {{trg_PFOA}} times more entry points with four samples than with one. Follow-up rules should use all measured PFAS and account for sampling frequency.

# Introduction

Per- and polyfluoroalkyl substances (PFAS) are found in drinking water across the United States and elsewhere [@smalling; @andrews; @cserbik; @wee]. Occurrence is linked to industrial sites, military fire-training areas and wastewater plants [@hu; @liddie], and exposure is unevenly distributed [@liddie; @maruzzo]. Human exposure to these compounds is associated with several health outcomes [@nasem]. In 2024 the US Environmental Protection Agency (EPA) set maximum contaminant levels (MCLs) of 4.0 ng/L for perfluorooctanoic acid (PFOA) and perfluorooctane sulfonic acid (PFOS) [@fr2024]. Compliance rests on a running annual average at each entry point to the distribution system. Before that average exists, utilities and regulators decide from a handful of samples: two for groundwater systems serving 10,000 people or fewer and four for most others [@fr2024].

Decisions made from so few samples can be wrong in two ways. A high first result can fall back below the limit, as expected from regression to the mean [@barnett], and a low one can precede an exceedance. Repeated sampling elsewhere shows that the concern is real. In a North Carolina community, PFAS concentrations changed between two sampling times and the authors warned that infrequent sampling may miss contamination [@hall]. In two rivers, monthly grab samples failed to represent PFAS and other variable contaminants [@weber]. For finished drinking water, national evidence on how often the first decision is overturned has been lacking.

Several lines of work come close to this question. National and state studies predict or explain where PFAS occur [@tokranov; @dong; @barton; @wang; @khanal]. EPA's hierarchical Bayesian occurrence model represents variation within systems, but it was built to estimate national occurrence, not to test decisions at individual entry points [@cadwallader; @tsd]. Recent preprints and data deposits using the Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) examine how non-detects are handled [@lin], eligibility for reduced monitoring under censored reporting [@ghassemi] and how monitoring designs differ in sampling frequency and site-level disagreement across two national surveys [@mashhout]. A registered analysis plan will ask how certain each UCMR 5 flag is [@osf]. To our knowledge, none reports a held-out test in which information available at the first sample is used to predict the decision that later samples produce, or a follow-up rule whose miss rate is controlled and then checked in unseen states and later periods.

The question has become more pressing. In May 2026 EPA proposed a two-year exemption from the PFOA and PFOS deadline, with interim control measures for systems that have results at or above 12 ng/L [@fr2026]. A trigger that responds to any single high result may depend on how many samples a system happens to take.

Here we use the repeat samples in UCMR 5 [@ucmr5] to answer five questions. How often does the first sample disagree with later ones? Which information available at that time improves the prediction? Can follow-up be allocated with a controlled miss rate? Does performance hold in unseen regions, states and later periods? How strongly does a single-result trigger depend on sampling frequency? We fixed the main analysis in a written protocol before fitting any model, and we report where the method we proposed did not help.

# Results

## First samples often disagree with later ones

UCMR 5 contained {{n_ep}} entry points in {{n_sys}} systems with a PFOS result and at least one later sample taken 30 days or more afterwards. The first sample is called the index sample. The outcome is whether the mean of the later samples exceeds 4.0 ng/L, with non-detects counted as zero as in the federal rule (Fig. 1a). The index sample never contributes to the outcome.

For PFOS, {{io_PFOS}} entry points were above the MCL in the index sample, and {{unc_PFOS}}% of these (95% confidence interval (CI) {{unc_ci_PFOS}}%) were not confirmed by the later mean. For PFOA the share was {{unc_PFOA}}% ({{unc_ci_PFOA}}%) of {{io_PFOA}}. In the other direction, the index sample missed {{mis_PFOS}}% ({{mis_ci_PFOS}}%) of the {{lo_PFOS}} later PFOS exceedances and {{mis_PFOA}}% ({{mis_ci_PFOA}}%) of the {{lo_PFOA}} PFOA exceedances. At the level of whole systems, {{sys_unc_PFOS}}% and {{sys_unc_PFOA}}% of flagged systems were not confirmed at any entry point.

Disagreement was greatest near the limit (Fig. 1b). Index results above 4 and up to 6 ng/L were followed by an exceedance in {{b46_PFOS}}% of cases for PFOS and {{b46_PFOA}}% for PFOA, compared with {{b12_PFOS}}% and {{b12_PFOA}}% above 12 ng/L. After a non-detect only {{bnd_PFOS}}% exceeded later, but non-detects are so common that they preceded {{ndpos_PFOS}} PFOS and {{ndpos_PFOA}} PFOA exceedances. Proximity to the limit was not the whole explanation. In {{z_PFOS}}% of unconfirmed PFOS cases and {{z_PFOA}}% of unconfirmed PFOA cases, no later sample contained a reportable amount. When the index and next samples both had reportable values, the median change was a factor of {{fc_PFOS}} for PFOS and {{fc_PFOA}} for PFOA.

Confirmation also depended on source water. In surface water, {{sw_PFOS}}% of first PFOS exceedances and {{sw_PFOA}}% of first PFOA exceedances were not confirmed, against {{gw_PFOS}}% and {{gw_PFOA}}% in groundwater (Supplementary Table 8). Surface water supplies usually had three later samples and groundwater supplies one, and a mean over a year smooths a single peak. With one later sample and the same index concentrations, the difference shrank to {{sw1_PFOS}} percentage points for PFOS (95% CI {{sw1_ci_PFOS}}) and {{sw1_PFOA}} for PFOA ({{sw1_ci_PFOA}}).

The pattern did not depend on which sample came first. In entry points with four samples, which are mostly surface water, treating the first, second, third or fourth as the index left {{sym_PFOS}}% of PFOS and {{sym_PFOA}}% of PFOA exceedances unconfirmed. It also persisted when the limit was moved from 4 to 5, 6, 8 or 12 ng/L (unconfirmed share {{thr_PFOS}}% for PFOS and {{thr_PFOA}}% for PFOA).

![**Fig. 1 Index samples and later outcomes.** a) Decision tested. Only information dated on or before the index sample is used to clear an entry point or to follow it up; the outcome comes from later samples alone. b) Share of entry points whose later mean exceeded 4.0 ng/L, by index concentration. Not detected means below the reporting limit of 4 ng/L; 4.0 includes results below 4.05 ng/L.](../figures/Figure_1.png){width=6.5in}

## Co-occurring PFAS and nearby results add information

We compared nine methods on held-out systems, using average precision because exceedances are rare ({{prev_PFOS}}% of entry points for PFOS) (Fig. 2, Supplementary Table 1). A logistic model using only the index result reached {{ap_li_PFOS}} for PFOS and {{ap_li_PFOA}} for PFOA. Adding the other PFAS in the same sample, earlier results at sibling entry points of the same system, location, and system characteristics raised this to {{ap_gb_PFOS}} and {{ap_gb_PFOA}} with gradient boosting. A random forest performed equally well ({{ap_rf_PFOS}} and {{ap_rf_PFOA}}).

The method we had proposed, boosting informed by a censored random-effects (CRE) model, brought no improvement. In the primary comparison set by the protocol, its average precision differed from that of the best other method, the random forest, by {{d_rf_PFOS}} (95% CI {{d_rf_ci_PFOS}}) for PFOS and {{d_rf_PFOA}} ({{d_rf_ci_PFOA}}) for PFOA. The differences from plain boosting were {{d_cre_PFOS}} ({{d_cre_ci_PFOS}}) and {{d_cre_PFOA}} ({{d_cre_ci_PFOA}}). We therefore use plain gradient boosting, which trained about six times faster than the forest, in the rest of the paper.

Removing predictor groups one at a time showed that they overlap (Supplementary Fig. 1). Removing the other PFAS alone did not reduce average precision, probably because the CRE score also carries that information; removing both reduced it by {{ab_creco_PFOS}} (PFOS) and {{ab_creco_PFOA}} (PFOA). Removing sibling and geographic information together cost {{ab_sibgeo_PFOS}} and {{ab_sibgeo_PFOA}}. Keeping only the index result cost {{ab_idx_PFOS}} and {{ab_idx_PFOA}}. UCMR 3 history and the utility questionnaire had no detectable effect.

Exceedances after a non-detect remained hard to foresee. Within that group boosting reached an average precision of only {{nd_ap_PFOS}} for PFOS and {{nd_ap_PFOA}} for PFOA, against a base rate near 1%, although it ranked entry points well (area under the receiver operating characteristic curve {{nd_auc_PFOS}} and {{nd_auc_PFOA}}).

![**Fig. 2 Prediction of later exceedance from the index sample.** Average precision for a) PFOS and b) PFOA on held-out systems, with 95% confidence intervals from resampling whole systems. Predictions are averaged over five repeats of five-fold cross-validation. The dotted line is the share of entry points with a later exceedance.](../figures/Figure_2.png){width=6.5in}

## A simple follow-up rule halves missed exceedances

Acting only on index results above 4 ng/L meant revisiting {{r1_fu_PFOS}}% of entry points for PFOS and missing {{mis_PFOS}}% of later exceedances (Table 1, Fig. 3). Following up any entry point with *any* PFAS detected raised the workload to {{any_fu_PFOS}}% and roughly halved misses, to {{any_miss_PFOS}}% (95% CI {{any_ci_PFOS}}%) for PFOS and {{any_miss_PFOA}}% ({{any_ci_PFOA}}%) for PFOA. Adding entry points with an earlier detection of the target compound at a sibling reduced misses further, to {{sib_miss_PFOS}}% and {{sib_miss_PFOA}}%, at a workload of about {{sib_fu_PFOS}}% for both.

At the same workload as the any-PFAS rule, gradient boosting missed {{gbm_miss_PFOS}}% for PFOS and {{gbm_miss_PFOA}}% for PFOA, which is {{gd_PFOS}} (95% CI {{gd_ci_PFOS}}) and {{gd_PFOA}} ({{gd_ci_PFOA}}) percentage points lower. At the workload of the MCL rule, boosting offered little or no gain. Most of the benefit therefore came from using information already in the laboratory report, and a model added a smaller amount.

The gain was not simply a result of more follow-up. Had the extra entry points been chosen at random, misses would have been {{rnd_PFOS}}% for PFOS and {{rnd_PFOA}}% for PFOA, so the any-PFAS rule was better by {{rd_PFOS}} (95% CI {{rd_ci_PFOS}}) and {{rd_PFOA}} ({{rd_ci_PFOA}}) percentage points. The advantage over random follow-up was present in groundwater and surface water, small and large systems, entry points first sampled in 2023 and later, and entry points with three later samples, where the outcome is measured best (Supplementary Table 7). Short-chain compounds were informative: when the target was not detected but perfluorobutane sulfonic acid (PFBS) was, a later exceedance was {{pfbs_PFOS}} times (PFOS) and {{pfbs_PFOA}} times (PFOA) as frequent as when PFBS was also absent. These comparisons were added after the protocol was written.

{{TABLE1}}

![**Fig. 3 Follow-up workload and missed exceedances.** a, b) Share of later exceedances missed against share of entry points followed up. Curves are models ranked by predicted probability; symbols are fixed rules with 95% confidence intervals. c) Miss rate achieved by gradient boosting on held-out systems against the target set by conformal risk control. Labels give the workload; error bars are standard deviations over five repeats.](../figures/Figure_3.png){width=6.5in}

## Miss rates can be set in advance for new systems

Conformal risk control [@crc] converts scores into a follow-up threshold whose expected miss rate stays at or below a chosen target for new systems similar to those used for calibration. With gradient boosting, targets of 5, 10 and 20% gave average miss rates of {{crc_m_PFOS}}% for PFOS and {{crc_m_PFOA}}% for PFOA. The matching workloads were {{crc_f_PFOS}}% and {{crc_f_PFOA}}% of entry points (Fig. 3c, Supplementary Table 3). A strict target is therefore costly: going from a 10% to a 5% miss rate about doubled the number of entry points revisited. With the index result alone, targets of 5 and 10% could be guaranteed only by following up every entry point.

## Control holds over time but weakens in unseen states

In EPA regions left out of training, boosting outperformed the index result alone in {{reg_better}} of {{reg_total}} region and compound combinations, with average precision from {{reg_min}} to {{reg_max}} (Fig. 4a). Left-out states were the harder test for risk control. With thresholds calibrated across systems, miss rates averaged over states were {{st_sys_PFOS}}% (PFOS) and {{st_sys_PFOA}}% (PFOA) for targets of 5, 10 and 20%, above the target in {{st_n}} of 6 cases (Fig. 4b). Pooled over all exceedances they stayed below it ({{st_pool_PFOS}}% and {{st_pool_PFOA}}%), so the excess came from states with few exceedances. Treating states as the units of calibration brought the averages down to {{st_st_PFOS}}% and {{st_st_PFOA}}%, but at a 10% target the workload rose from {{st_fsys_PFOS}}% to {{st_fst_PFOS}}% of entry points for PFOS and from {{st_fsys_PFOA}}% to {{st_fst_PFOA}}% for PFOA.

In the chronological test we trained and calibrated on entry points whose sampling was complete by June 2024 and tested on those first sampled afterwards. Average precision was {{t_ap_PFOS}} for PFOS and {{t_ap_PFOA}} for PFOA. Miss rates for targets of 5, 10 and 20% were {{t_m_PFOS}}% and {{t_m_PFOA}}% on average over five calibration splits (Fig. 4c), close to or below the target. Single splits varied: at a 10% target they gave {{t_r_PFOS}}% for PFOS and {{t_r_PFOA}}% for PFOA. One calibration of this size therefore does not ensure that a particular year will meet the target.

![**Fig. 4 Performance under shift.** a) Average precision in left-out EPA regions for gradient boosting (filled) and the index result alone (open); only regions with at least ten later exceedances are shown. b) Miss rate averaged over left-out states, with systems or states as calibration units. c) Miss rate in entry points first sampled after June 2024, with thresholds calibrated on earlier data; error bars are standard deviations over five calibration splits. Dotted lines mark the target.](../figures/Figure_4.png){width=6.5in}

Performance was robust to moderate measurement error and degraded slowly with less training data (Supplementary Fig. 2). Adding log-scale error with a standard deviation of 0.2 to the index sample changed the average precision of boosting from {{rb_base_PFOS}} to {{rb_err_PFOS}} for PFOS. Training on a quarter of the systems gave {{rb_q_PFOS}}. Raising the reporting limit to 8 ng/L at prediction time had a larger effect ({{rb_mrl_PFOS}}).

## Single-result triggers depend on sampling frequency

We used entry points with four samples to ask how the number of samples affects a trigger based on any result at or above 12 ng/L (Fig. 5). Averaged over all subsets of the samples, the expected number of triggered entry points rose from {{tr1_PFOS}} with one sample to {{tr4_PFOS}} with four for PFOS, a ratio of {{trg_PFOS}} (95% CI {{trg_ci_PFOS}}). For PFOA it rose from {{tr1_PFOA}} to {{tr4_PFOA}}, a ratio of {{trg_PFOA}} ({{trg_ci_PFOA}}). A trigger based on the mean did not rise with the number of samples; the ratios were {{trm_PFOS}} ({{trm_ci_PFOS}}) and {{trm_PFOA}} ({{trm_ci_PFOA}}). That a trigger on any sample cannot fall as samples are added follows from its definition; the finding is the size of the increase. Two systems with the same water can thus face different requirements because one was sampled more often.

![**Fig. 5 Trigger frequency and number of samples.** Number of entry points triggered with one to four samples, relative to one sample, for a) PFOS and b) PFOA. Solid lines: any sample at or above 12 ng/L. Dashed lines: mean at or above 12 ng/L. Shading shows 95% confidence intervals. All {{n4_PFOS}} entry points with four PFOS results ({{n4_PFOA}} for PFOA) were used.](../figures/Figure_5.png){width=5.2in}

## Where follow-up still fails

At a threshold that misses 10% of later exceedances, every missed entry point had a non-detect for the target compound in its index sample, and {{err_np_PFOS}}% (PFOS) and {{err_np_PFOA}}% (PFOA) had no PFAS detected at all. About three-fifths ({{err_low_PFOS}}% and {{err_low_PFOA}}%) had later means between 4 and 6 ng/L, compared with {{cau_low_PFOS}}% and {{cau_low_PFOA}}% of exceedances that were caught. The remaining misses are thus mostly small exceedances with no early chemical signal, which no rule based on the index sample can be expected to find.

# Discussion

A single PFAS result is an uncertain guide to the decision that later samples will support. Between a fifth and a quarter of first results above the MCL were not confirmed, and a similar share of later exceedances was missed. In surface water, where a year of samples was usually available, more than a third were not confirmed, so the overall figure may understate how often a running annual average would overturn a first result. The pattern did not depend on sample order, which points to fluctuation around a stable level more than to a trend. This is what regression to the mean predicts [@barnett], and it is consistent with the within-system variability already built into EPA's national model [@cadwallader; @tsd]. What the held-out test adds is its size at the scale where decisions are made.

The most useful result for utilities is also the simplest. PFAS are known to occur together [@tsd; @cadwallader], and several have lower reporting limits than PFOS and PFOA in UCMR 5. A detection of any of them is therefore a warning even when the regulated compounds are not reported. Following up on that signal roughly halved missed exceedances, clearly outperformed random follow-up of the same size and needs no model. It does triple the number of entry points revisited compared with acting on MCL exceedances alone, and whether that is worthwhile depends on sampling budgets that we did not cost. Gradient boosting improved on it by about three percentage points at equal effort, which may justify its use by a state agency that manages thousands of entry points but probably not by a single small utility. The absence of any gain from our censored model is informative too: tree ensembles recovered the same information from the raw predictors, in line with their strong record on tabular data [@grinsztajn].

Risk control makes the cost of caution explicit. An agency can choose an acceptable miss rate and see the workload it implies. However, the guarantee is an average over systems like those used for calibration. It does not cover each system or each calibration, and it did not hold on average across states absent from calibration unless states were treated as the units, at a much higher workload. Agencies should therefore calibrate with data from their own state where possible and check the achieved miss rate as new results arrive, as others have urged for machine learning in water treatment [@jiang; @liu].

The findings on the 12 ng/L trigger bear on a current proposal [@fr2026]. A rule that responds to any single result penalises frequent sampling: with four samples instead of one, the number of triggered entry points rose by {{trp_PFOS}}% for PFOS and {{trp_PFOA}}% for PFOA. A trigger based on an average, or one that states the number of samples to be considered, would avoid this effect. The proposal refers in different passages to "any" result and to the "most recent" results, and our analysis applies to the first reading. An any-result trigger is more protective, because it catches short-lived peaks, so the choice involves a value judgement that our analysis cannot settle.

Several limits apply. The outcome is itself measured from few samples; {{one_later}}% of entry points had only one later sample, so some disagreement reflects noise in the outcome and not an error in the first decision. UCMR 5 results do not determine compliance, and our outcome imitates the averaging rule without replacing it. The reporting limit for PFOS and PFOA equals the MCL, so we cannot study fluctuations below 4 ng/L. The data do not identify laboratory error, changes in treatment or changes in source blending, any of which could explain why some high results were followed by non-detects. Results are unweighted and describe the sampled entry points, not all US supplies. All data come from one country and one programme, although the problem of deciding from few samples is general. State monitoring data with lower reporting limits would provide a valuable external test. Finally, the comparison of simple rules was not in the protocol and should be confirmed on new data.

Within those limits, the evidence supports three practices: treat a first result as provisional, use every PFAS in the laboratory report when choosing where to sample again, and define triggers so that they do not depend on how often a system is sampled.

# Methods

## Data

UCMR 5 required all public water systems serving more than 3,300 people, and a representative sample of smaller ones, to test finished water for 29 PFAS and lithium [@ucmr5]. We used the occurrence file released in October 2026 (SHA-256 checksum in the repository), which holds 1,991,977 results from 10,313 systems collected between January 2023 and June 2026. The unit of analysis is the entry point, defined by system, facility and sampling point. Reporting limits were 4 ng/L for PFOS and PFOA and 3 to 5 ng/L for the other PFAS used as predictors. History came from UCMR 3 [@ucmr3]. The data contain no information on individuals, and no ethical approval was needed.

## Index sample, outcomes and exclusions

Samples at each entry point were ordered by date, because event codes and dates disagreed at 722 entry points. The first was the index sample. Later samples taken fewer than 30 days after it were discarded, and entry points without a remaining later sample were excluded ({{excl_PFOS}} for PFOS and {{excl_PFOA}} for PFOA). For entry point $i$ with later results $c_{i1},\dots,c_{im_i}$, set to zero when below the reporting limit $L$, the primary outcome was

$$D_i=\mathbf{1}\left[\frac{1}{m_i}\sum_{j=1}^{m_i}c_{ij}\,\mathbf{1}(c_{ij}\ge L)\ \ge\ 4.05\ \text{ng/L}\right].$$

The value 4.05 ng/L reflects the two significant figures in which the MCL is expressed, as in EPA's own analysis [@fr2024]. The secondary outcome was any later result of at least 12 ng/L.

## Predictors and safeguards against leakage

Predictors formed seven groups: the index result; the other PFAS in the index sample (12 individual concentrations, number detected, maximum and sum); index results at sibling entry points dated on or before the index date; context (source water type, system size, season, lithium, number of later samples in the design); the utility questionnaire completed with the index sample; UCMR 3 history; and detection rates by state and three-digit postal area. The rates were computed from training data only, excluded the system being predicted and were shrunk towards broader averages. Unit tests confirm that altering all later samples leaves the predictors unchanged and that test-fold results do not influence the rates. All splits kept systems whole, because entry points of one system are related [@roberts; @kapoor].

## Methods compared

Three fixed rules flagged an index result above the MCL, any detection of the target, or any PFAS detection. Statistical methods were logistic regression on the index result, logistic regression on all predictors, a random forest [@breiman] and gradient boosting with LightGBM [@lgbm]. Settings were fixed in advance and are listed in the repository; no test result was used to choose them. Training on about 20,800 entry points took under one second for boosting and {{rf_sec}} seconds for the random forest on one processor core.

The censored random-effects model describes the log concentration $z_{ij}$ of sample $j$ at entry point $i$ as

$$z_{ij}=\mathbf{x}_i^{\top}\boldsymbol\beta+\tau u_i+\sigma\varepsilon_{ij},\qquad u_i,\varepsilon_{ij}\sim N(0,1),$$

with $z_{ij}$ left-censored at $\log L$ [@tobin; @helsel]. The vector $\mathbf{x}_i$ holds an intercept, groundwater source, large system, number and maximum of other PFAS detected, and maximum sibling result. The marginal likelihood

$$\ell(\boldsymbol\beta,\tau,\sigma)=\sum_i\log\int\phi(u)\prod_{j}\left[\frac{1}{\sigma}\phi\!\left(\frac{z_{ij}-\eta_i(u)}{\sigma}\right)\right]^{1-\delta_{ij}}\Phi\!\left(\frac{\log L-\eta_i(u)}{\sigma}\right)^{\delta_{ij}}du,\quad \eta_i(u)=\mathbf{x}_i^{\top}\boldsymbol\beta+\tau u,$$

where $\delta_{ij}=1$ for non-detects, was maximised with 32-point Gauss–Hermite quadrature, analytic gradients and a small ridge penalty. Entry points with no detections were subsampled to 3,000 and reweighted. The predicted probability of $D_i$ integrates over $u_i$ given the index result only. CRE-informed boosting received the logit of this probability as an extra predictor.

## Evaluation

The main evaluation used five-fold cross-validation grouped by system and repeated with five seeds fixed in advance. The primary metric was average precision, which suits rare outcomes [@saito]; we also report the area under the receiver operating characteristic curve, the Brier score [@brier] and the calibration slope (Supplementary Table 2). Predictions were averaged over seeds before comparison. Confidence intervals and two-sided p values came from 2,000 bootstrap samples of whole systems [@cameron], which treats the system as the independent unit. P values for the comparisons with CRE-informed boosting were adjusted by Holm's method [@holm] within each compound and outcome, but not across them. The intervals describe sampling of systems and do not include variation from refitting the models.

Ablations removed one or two predictor groups. Geographic transfer left out each EPA region, and separately each of ten groups of states. The chronological test used entry points with all samples taken by 30 June 2024 for training and calibration and those first sampled later for testing; systems in the test set were removed from training. Robustness tests varied the number of training systems, added log-normal error to the concentrations in the index sample and raised the reporting limit at prediction time.

## Risk control

For a score $s$ and threshold $t$, the loss of system $g$ is the share of its later exceedances with $s<t$. Among $n$ calibration systems with at least one later exceedance and mean loss $\hat R(t)$, we chose

$$\hat t=\max\left\{t:\frac{n\,\hat R(t)+1}{n+1}\le\alpha\right\},$$

which bounds the expected loss at $\alpha$ for an exchangeable new system [@crc; @bates]. In each repeat three folds were used for training, one for calibration and one for testing. For left-out states we also used states as the exchangeable units, following work on hierarchical data [@dunn], with cross-validated scores in place of a separate calibration set; that variant is approximate.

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

{{REFS}}
