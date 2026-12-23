# Co-occurring PFAS flag drinking water exceedances that a first sample misses {.title}

[Author One]^1^, [Author Two]^1^

^1^ [Department, Institution, City, Country]

Corresponding author: [name, e-mail]

# Abstract

Utilities often judge per- and polyfluoroalkyl substances (PFAS) from few samples, yet how far a first result can be trusted is poorly documented. In {{n_ep}} entry points of {{n_sys}} United States water systems, {{unc_PFOS}}% (PFOS) and {{unc_PFOA}}% (PFOA) of first results above 4 ng/L were not confirmed by later samples, and {{mis_PFOS}}% and {{mis_PFOA}}% of later exceedances were missed. Following up any PFAS detection roughly halved the misses. Under a protocol fixed in advance, we then tested this rule in {{cw_n}} California wells, where it again outperformed equal-sized random follow-up; it also did so in five other states combined. A machine learning model’s small advantage over the rule did not transfer. Repeat results from the same day agreed closely, whereas results months apart did not, so disagreement mostly reflects changing water. Utilities should treat first results as provisional and act on every PFAS detected.

# Introduction

Per- and polyfluoroalkyl substances (PFAS) are found in drinking water across the United States and elsewhere [@smalling; @andrews; @cserbik; @wee]. Occurrence is linked to industrial sites, military fire-training areas and wastewater plants [@hu; @liddie], and exposure is unevenly distributed [@liddie; @maruzzo]. Human exposure to these compounds is associated with several health outcomes [@nasem]. In 2024 the US Environmental Protection Agency (EPA) set maximum contaminant levels (MCLs) of 4.0 ng/L for perfluorooctanoic acid (PFOA) and perfluorooctane sulfonic acid (PFOS) [@fr2024]. Compliance rests on a running annual average at each entry point to the distribution system. Before that average exists, utilities and regulators decide from a handful of samples: two for groundwater systems serving 10,000 people or fewer and four for most others [@fr2024].

Decisions made from so few samples can be wrong in two ways. A high first result can fall back below the limit, as expected from regression to the mean [@barnett], and a low one can precede an exceedance. Published evidence is mixed. A national tap-water survey reported limited variation over time at the few locations it revisited [@smalling], and one-off samples represented long-term risk well in a community supplied by a contaminated aquifer [@island]. In a North Carolina community, PFAS concentrations changed between two sampling times and the authors warned that infrequent sampling may miss contamination [@hall]. Monthly concentrations at two contaminated military sites scattered widely around any trend [@steele], and monthly grab samples failed to represent PFAS and other variable contaminants in two rivers [@weber]. For lead, compliance data have been used to show how uncertain a system's status can be [@schwet]. For finished drinking water, national evidence on how often the first decision is overturned has been lacking.

Several lines of work come close to this question. National and state studies predict or explain where PFAS occur [@tokranov; @mcmahon; @george; @dong; @barton; @wang; @gao; @khanal]. EPA's hierarchical Bayesian occurrence model represents variation within systems, but it was built to estimate national occurrence, not to test decisions at individual entry points [@cadwallader; @tsd]. Recent preprints and data deposits using the Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) examine how non-detects are handled [@lin], eligibility for reduced monitoring under censored reporting [@ghassemi] and how monitoring designs differ in sampling frequency and site-level disagreement across two national surveys [@mashhout]. A registered analysis plan will ask how certain each UCMR 5 flag is [@osf]. A recent assessment of the same programme concluded that many exceedances go undetected because sampling is infrequent, but did not measure how often [@singer]. To our knowledge, none reports a held-out test in which information available at the first sample is used to predict the decision that later samples produce, or a follow-up rule whose miss rate is controlled and then checked on independent data.

Models for water quality are also rarely tested where they would be used. A review of studies on artificial intelligence in water regulation found that only 18% addressed assurance, such as explainability or trustworthiness [@airev], and evidence standards proposed for machine learning in wastewater treatment call for external validation, which few studies report [@jiang]. Recent work in this journal has begun to address transfer to new places and imperfect measurements [@zheng; @sensor; @ambel; @nathaniel].

The question has become more pressing. In May 2026 EPA proposed a two-year exemption from the PFOA and PFOS deadline, with interim control measures for systems that have results at or above 12 ng/L [@fr2026]. A trigger that responds to any single high result may depend on how many samples a system happens to take.

Here we use the repeat samples in UCMR 5 [@ucmr5] and two independent sets of state monitoring data [@cadata; @stdata] to answer five questions. How often does the first sample disagree with later ones, and who is affected? Which information available at that time identifies the exceedances it misses? Do those findings hold in data from other programmes? Why do decisions change, and would more samples or lower reporting limits help? How strongly does a single-result trigger depend on sampling frequency? The main national analysis and the external validation each followed a protocol written in advance, the second before any California result had been tabulated. We report where the methods we proposed did not help.

# Results

## First samples often disagree with later ones

UCMR 5 contained {{n_ep}} entry points in {{n_sys}} systems with a PFOS result and at least one later sample taken 30 days or more afterwards. The first sample is called the index sample. The outcome is whether the mean of the later samples exceeds 4.0 ng/L, with non-detects counted as zero as in the federal rule (Fig. 1a). The index sample never contributes to the outcome.

For PFOS, {{io_PFOS}} entry points were above the MCL in the index sample, and {{unc_PFOS}}% of these (95% confidence interval (CI) {{unc_ci_PFOS}}%) were not confirmed by the later mean. For PFOA the share was {{unc_PFOA}}% ({{unc_ci_PFOA}}%) of {{io_PFOA}}. In the other direction, the index sample missed {{mis_PFOS}}% ({{mis_ci_PFOS}}%) of the {{lo_PFOS}} later PFOS exceedances and {{mis_PFOA}}% ({{mis_ci_PFOA}}%) of the {{lo_PFOA}} PFOA exceedances. At the level of whole systems, {{sys_unc_PFOS}}% and {{sys_unc_PFOA}}% of flagged systems were not confirmed at any entry point.

Disagreement was greatest near the limit (Fig. 1b). Index results above 4 and up to 6 ng/L were followed by an exceedance in {{b46_PFOS}}% of cases for PFOS and {{b46_PFOA}}% for PFOA, compared with {{b12_PFOS}}% and {{b12_PFOA}}% above 12 ng/L. After a non-detect only {{bnd_PFOS}}% exceeded later, but non-detects are so common that they preceded {{ndpos_PFOS}} PFOS and {{ndpos_PFOA}} PFOA exceedances. Proximity to the limit was not the whole explanation. In {{z_PFOS}}% of unconfirmed PFOS cases and {{z_PFOA}}% of unconfirmed PFOA cases, no later sample contained a reportable amount. When the index and next samples both had reportable values, the median change was a factor of {{fc_PFOS}} for PFOS and {{fc_PFOA}} for PFOA.

Confirmation also depended on source water. In surface water, {{sw_PFOS}}% of first PFOS exceedances and {{sw_PFOA}}% of first PFOA exceedances were not confirmed, against {{gw_PFOS}}% and {{gw_PFOA}}% in groundwater (Supplementary Table 8). Surface water supplies usually had three later samples and groundwater supplies one, and a mean over a year smooths a single peak. With one later sample and the same index concentrations, the difference shrank to {{sw1_PFOS}} percentage points for PFOS (95% CI {{sw1_ci_PFOS}}) and {{sw1_PFOA}} for PFOA ({{sw1_ci_PFOA}}).

These errors affect many people (Fig. 2). Systems with a later exceedance of either compound at one or more entry points serve {{pop_later}} million people. In {{sys_miss}} of these {{sys_later}} systems, serving {{pop_miss}} million, the first samples showed no exceedance at any entry point that later exceeded the limit. These are whole-system populations, and an affected entry point may supply only part of a system.

The pattern did not depend on which sample came first. In entry points with four samples, which are mostly surface water, treating the first, second, third or fourth as the index left {{sym_PFOS}}% of PFOS and {{sym_PFOA}}% of PFOA exceedances unconfirmed. It also persisted when the limit was moved from 4 to 5, 6, 8 or 12 ng/L (unconfirmed share {{thr_PFOS}}% for PFOS and {{thr_PFOA}}% for PFOA).

![**Fig. 1 Index samples and later outcomes.** a) Decision tested. Only information dated on or before the index sample is used to clear an entry point or to follow it up; the outcome comes from later samples alone. b) Share of entry points whose later mean exceeded 4.0 ng/L, by index concentration. Not detected means below the reporting limit of 4 ng/L; 4.0 includes results below 4.05 ng/L.](../figures/Figure_1.png){width=6.5in}

![**Fig. 2 Later exceedances by state.** a) Share of entry points whose later mean exceeded 4.0 ng/L for PFOS or PFOA. b) Number of entry points where the first sample missed a later exceedance of at least one compound, and the number with a later exceedance. Each tile is a state or territory in its approximate position; other territories and tribal systems are not shown. Counts reflect sampling effort as well as contamination.](../figures/Figure_2.png){width=6.5in}

## Co-occurring PFAS and nearby results add information

We compared nine methods on held-out systems, using average precision because exceedances are rare ({{prev_PFOS}}% of entry points for PFOS) (Fig. 3, Supplementary Table 1). A logistic model using only the index result reached {{ap_li_PFOS}} for PFOS and {{ap_li_PFOA}} for PFOA. Adding the other PFAS in the same sample, earlier results at sibling entry points of the same system, location, and system characteristics raised this to {{ap_gb_PFOS}} and {{ap_gb_PFOA}} with gradient boosting. A random forest performed equally well ({{ap_rf_PFOS}} and {{ap_rf_PFOA}}).

The method we had proposed, boosting informed by a censored random-effects (CRE) model, brought no improvement. In the primary comparison set by the protocol, its average precision differed from that of the best other method, the random forest, by {{d_rf_PFOS}} (95% CI {{d_rf_ci_PFOS}}) for PFOS and {{d_rf_PFOA}} ({{d_rf_ci_PFOA}}) for PFOA. The differences from plain boosting were {{d_cre_PFOS}} ({{d_cre_ci_PFOS}}) and {{d_cre_PFOA}} ({{d_cre_ci_PFOA}}). We therefore use plain gradient boosting, which trained about six times faster than the forest, in the rest of the paper.

Removing predictor groups one at a time showed that they overlap (Supplementary Fig. 1). Removing the other PFAS alone did not reduce average precision, probably because the CRE score also carries that information; removing both reduced it by {{ab_creco_PFOS}} (PFOS) and {{ab_creco_PFOA}} (PFOA). Removing sibling and geographic information together cost {{ab_sibgeo_PFOS}} and {{ab_sibgeo_PFOA}}. Keeping only the index result cost {{ab_idx_PFOS}} and {{ab_idx_PFOA}}. UCMR 3 history and the utility questionnaire had no detectable effect.

Predictor contributions [@shap] show when the extra information matters (Fig. 3c). Where the target compound was detected, the index result supplied {{sh_d_PFOS}}% (PFOS) and {{sh_d_PFOA}}% (PFOA) of the absolute contribution to the prediction. Where it was not detected, that share fell to {{sh_n_PFOS}}% and {{sh_n_PFOA}}%, and the other PFAS and the other entry points of the same system together supplied {{sh_o_PFOS}}% and {{sh_o_PFOA}}%.

Exceedances after a non-detect remained hard to foresee. Within that group boosting reached an average precision of only {{nd_ap_PFOS}} for PFOS and {{nd_ap_PFOA}} for PFOA, against a base rate near 1%, although it ranked entry points well (area under the receiver operating characteristic curve {{nd_auc_PFOS}} and {{nd_auc_PFOA}}).

![**Fig. 3 Prediction of later exceedance from the index sample.** Average precision for a) PFOS and b) PFOA on held-out systems, with 95% confidence intervals from resampling whole systems. Predictions are averaged over five repeats of five-fold cross-validation. The dotted line is the share of entry points with a later exceedance. c) Share of the absolute SHAP contributions to gradient boosting predictions by predictor group, for entry points where the target compound was or was not detected in the index sample. This model uses only the predictors that are also available in the state data.](../figures/Figure_3.png){width=6.5in}

## A simple follow-up rule halves missed exceedances

Acting only on index results above 4 ng/L meant revisiting {{r1_fu_PFOS}}% of entry points for PFOS and missing {{mis_PFOS}}% of later exceedances (Table 1, Fig. 4). Following up any entry point with *any* PFAS detected raised the workload to {{any_fu_PFOS}}% and roughly halved misses, to {{any_miss_PFOS}}% (95% CI {{any_ci_PFOS}}%) for PFOS and {{any_miss_PFOA}}% ({{any_ci_PFOA}}%) for PFOA. Adding entry points with an earlier detection of the target compound at a sibling reduced misses further, to {{sib_miss_PFOS}}% and {{sib_miss_PFOA}}%, at a workload of about {{sib_fu_PFOS}}% for both.

At the same workload as the any-PFAS rule, gradient boosting missed {{gbm_miss_PFOS}}% for PFOS and {{gbm_miss_PFOA}}% for PFOA, which is {{gd_PFOS}} (95% CI {{gd_ci_PFOS}}) and {{gd_PFOA}} ({{gd_ci_PFOA}}) percentage points lower. At the workload of the MCL rule, boosting offered little or no gain. Most of the benefit therefore came from using information already in the laboratory report, and a model added a smaller amount.

The gain was not simply a result of more follow-up. Had the extra entry points been chosen at random, misses would have been {{rnd_PFOS}}% for PFOS and {{rnd_PFOA}}% for PFOA, so the any-PFAS rule was better by {{rd_PFOS}} (95% CI {{rd_ci_PFOS}}) and {{rd_PFOA}} ({{rd_ci_PFOA}}) percentage points. The advantage over random follow-up was present in groundwater and surface water, small and large systems, entry points first sampled in 2023 and later, and entry points with three later samples, where the outcome is measured best (Supplementary Table 7). Short-chain compounds were informative: when the target was not detected but perfluorobutane sulfonic acid (PFBS) was, a later exceedance was {{pfbs_PFOS}} times (PFOS) and {{pfbs_PFOA}} times (PFOA) as frequent as when PFBS was also absent. These comparisons were added after the protocol was written.

Because one visit serves both compounds, the cost can be stated per visit. Acting on first results above the limit for either compound covered {{v_first}} entry points. The any-PFAS rule added {{v_extra}} visits and found {{v_found}} further entry points with an exceedance, or one for every {{v_per}} visits (95% CI {{v_per_ci}}), against one for every {{v_rnd}} visits chosen at random. At the laboratory cost of $309 per sample used by EPA [@ea2024], and one sample per visit, this is about ${{v_cost}} per exceedance found instead of ${{v_cost_rnd}}. The rule also lowered the population of systems in which every later exceedance had been missed from {{pop_miss}} to {{pop_any}} million.

{{TABLE1}}

![**Fig. 4 Follow-up workload and missed exceedances.** a, b) Share of later exceedances missed against share of entry points followed up. Curves are models ranked by predicted probability; symbols are fixed rules with 95% confidence intervals. c) Miss rate achieved by gradient boosting on held-out systems against the target set by conformal risk control. Labels give the workload; error bars are standard deviations over five repeats.](../figures/Figure_4.png){width=6.5in}

## Miss rates can be set in advance for new systems

Conformal risk control [@crc] converts scores into a follow-up threshold whose expected miss rate stays at or below a chosen target for new systems similar to those used for calibration. With gradient boosting, targets of 5, 10 and 20% gave average miss rates of {{crc_m_PFOS}}% for PFOS and {{crc_m_PFOA}}% for PFOA. The matching workloads were {{crc_f_PFOS}}% and {{crc_f_PFOA}}% of entry points (Fig. 4c, Supplementary Table 3). A strict target is therefore costly: going from a 10% to a 5% miss rate about doubled the number of entry points revisited. With the index result alone, targets of 5 and 10% could be guaranteed only by following up every entry point.

## Control holds over time but weakens in unseen states

In EPA regions left out of training, boosting outperformed the index result alone in {{reg_better}} of {{reg_total}} region and compound combinations, with average precision from {{reg_min}} to {{reg_max}} (Fig. 5a). Left-out states were the harder test for risk control. With thresholds calibrated across systems, miss rates averaged over states were {{st_sys_PFOS}}% (PFOS) and {{st_sys_PFOA}}% (PFOA) for targets of 5, 10 and 20%, above the target in {{st_n}} of 6 cases (Fig. 5b). Pooled over all exceedances they stayed below it ({{st_pool_PFOS}}% and {{st_pool_PFOA}}%), so the excess came from states with few exceedances. Treating states as the units of calibration brought the averages down to {{st_st_PFOS}}% and {{st_st_PFOA}}%, but at a 10% target the workload rose from {{st_fsys_PFOS}}% to {{st_fst_PFOS}}% of entry points for PFOS and from {{st_fsys_PFOA}}% to {{st_fst_PFOA}}% for PFOA.

In the chronological test we trained and calibrated on entry points whose sampling was complete by June 2024 and tested on those first sampled afterwards. Average precision was {{t_ap_PFOS}} for PFOS and {{t_ap_PFOA}} for PFOA. Miss rates for targets of 5, 10 and 20% were {{t_m_PFOS}}% and {{t_m_PFOA}}% on average over five calibration splits (Fig. 5c), close to or below the target. Single splits varied: at a 10% target they gave {{t_r_PFOS}}% for PFOS and {{t_r_PFOA}}% for PFOA. One calibration of this size therefore does not ensure that a particular year will meet the target.

![**Fig. 5 Performance under shift.** a) Average precision in left-out EPA regions for gradient boosting (filled) and the index result alone (open); only regions with at least ten later exceedances are shown. b) Miss rate averaged over left-out states, with systems or states as calibration units. c) Miss rate in entry points first sampled after June 2024, with thresholds calibrated on earlier data; error bars are standard deviations over five calibration splits. Dotted lines mark the target.](../figures/Figure_5.png){width=6.5in}

Performance was robust to moderate measurement error and degraded slowly with less training data (Supplementary Fig. 2). Adding log-scale error with a standard deviation of 0.2 to the index sample changed the average precision of boosting from {{rb_base_PFOS}} to {{rb_err_PFOS}} for PFOS. Training on a quarter of the systems gave {{rb_q_PFOS}}. Raising the reporting limit to 8 ng/L at prediction time had a larger effect ({{rb_mrl_PFOS}}).

## The rule holds in independent data but the model gain does not

We next asked whether these results hold outside the national programme (Fig. 6, Supplementary Tables 9–11). The main test used {{cw_n}} untreated California wells in {{cw_sys}} systems, sampled since 2019, with models trained on national data from which all California systems had been removed. With results censored at the national reporting limits, {{cw_unc_PFOS}}% (PFOS) and {{cw_unc_PFOA}}% (PFOA) of first exceedances were not confirmed and {{cw_mis_PFOS}}% and {{cw_mis_PFOA}}% of later exceedances were missed. First results were therefore more reliable than in the national data, where the shares for groundwater were {{gw_PFOS}}% and {{gw_PFOA}}% unconfirmed.

The any-PFAS rule passed its test. It missed {{ca_any_PFOS}}% of later PFOS exceedances and {{ca_any_PFOA}}% of PFOA exceedances, against {{ca_rnd_PFOS}}% and {{ca_rnd_PFOA}}% for random follow-up of the same size. The differences were {{c1_PFOS}} percentage points (95% CI {{c1_ci_PFOS}}) and {{c1_PFOA}} ({{c1_ci_PFOA}}; adjusted p = {{c1_p}} for both). Both are smaller than in the national data. Weighting for the chance that a well was sampled again, which was {{rs_t}}% after a detection of PFOS and {{rs_n}}% when nothing was detected, did not change the conclusion.

The model passed one test and failed the other. Applied without any change, gradient boosting ranked wells better than the index result alone, with average precision of {{ca_gb_PFOS}} against {{ca_li_PFOS}} for PFOS and {{ca_gb_PFOA}} against {{ca_li_PFOA}} for PFOA (adjusted p = {{c2_p_PFOS}} and {{c2_p_PFOA}}). At the workload of the any-PFAS rule, however, it did not miss fewer exceedances; the differences were {{c3_PFOS}} points ({{c3_ci_PFOS}}) and {{c3_PFOA}} points ({{c3_ci_PFOA}}). The gain of about three points seen in the national data did not transfer. In a separate set of {{pt_n}} California intakes, springs and treated points, the rule was again better than random follow-up, but the model was not clearly better than the index result alone.

Risk control transferred well on average. Thresholds calibrated on national systems for targets of 5, 10 and 20% gave miss rates of {{rt_m_PFOS}}% for PFOS and {{rt_m_PFOA}}% for PFOA in California wells (Fig. 6c), although at a 10% target {{rt_f_PFOS}}% and {{rt_f_PFOA}}% of wells had to be followed up.

Records compiled by EPA from Massachusetts, New Jersey, Vermont, Michigan and Illinois gave a second test, mostly on samples taken before 2022. Across {{f_n}} sampling points, {{f_unc_PFOS}}% and {{f_unc_PFOA}}% of first exceedances were not confirmed, the same as the national share for PFOS and lower for PFOA. The any-PFAS rule was better than random follow-up when the states were pooled, with differences of {{f1_PFOS}} points ({{f1_ci_PFOS}}) for PFOS and {{f1_PFOA}} ({{f1_ci_PFOA}}) for PFOA, and the model was again no better than the rule. Within single states the advantage was clear only in Massachusetts. In New Jersey the difference was small, and in Vermont, Illinois and Michigan, with {{f_minpos}} to {{f_maxpos}} later exceedances each, the intervals were too wide to tell.

![**Fig. 6 External validation.** a) Later exceedances missed by the any-PFAS rule minus those missed by random follow-up of the same size. b) Later exceedances missed by gradient boosting minus those missed by the any-PFAS rule at the same workload. Values below zero favour the first method named; bars are 95% confidence intervals and are cut at the edge of the plot. The shaded row is the national analysis. All results were censored at the national reporting limits. c) Miss rate achieved in California wells against the target, with thresholds calibrated on national systems or on a random half of California systems.](../figures/Figure_6.png){width=6.5in}

## Decisions change because the water changes

The state data explain why a first result can mislead. In California wells with a mean of at least 4 ng/L, two results from the same day differed little: after removing identical pairs, which may be repeated records, the standard deviation of a single result was about {{sd0_PFOS}}% for PFOS and {{sd0_PFOA}}% for PFOA. For samples taken up to 45 days apart it was {{sd1_PFOS}}% and {{sd1_PFOA}}%, and for samples more than four years apart {{sd9_PFOS}}% and {{sd9_PFOA}}% (Fig. 7a). Changing laboratories was not the reason: for pairs up to 45 days apart analysed by the same laboratory the figures were {{sdl_PFOS}}% and {{sdl_PFOA}}%. Measurement repeatability therefore accounts for a small part of the disagreement. Most of it arises between sampling dates and grows slowly with time.

A lower reporting limit helped. California laboratories usually report down to 2 ng/L, so results just under the limit carry information (Fig. 7b). Wells first reported between 3 and 4 ng/L later exceeded the limit in {{b34_PFOS}}% (PFOS) and {{b34_PFOA}}% (PFOA) of cases, compared with less than 1% of wells with no detection. Even just above the limit, at up to 5 ng/L, only {{b45_PFOS}}% and {{b45_PFOA}}% did. When a fifth of wells were followed up, using these low values reduced missed exceedances from {{rl_c_PFOS}}% to {{rl_n_PFOS}}% for PFOS and from {{rl_c_PFOA}}% to {{rl_n_PFOA}}% for PFOA. With a tenth of wells it made no difference, because most of that effort goes to wells that are clearly above the limit. No concentration gave a safe lower cut-off. A band chosen so that at most 5% of wells below it would later exceed the limit could be set in only {{lo_n_PFOS}}% (PFOS) and {{lo_n_PFOA}}% (PFOA) of random halves of the systems, and in the other halves {{lo_c_PFOS}}% and {{lo_c_PFOA}}% exceeded it. The upper band was more dependable: first results of at least {{up_PFOS}} ng/L (PFOS) and {{up_PFOA}} ng/L (PFOA) were followed by an exceedance in {{up_c_PFOS}}% of cases in the other halves for both compounds.

Averaging more recent samples did not help. In {{k_n}} wells with at least eight sampled quarters, decisions based on the most recent quarter disagreed with the mean of the next four quarters in {{k1_PFOS}}% (PFOS) and {{k1_PFOA}}% (PFOA) of wells; with the mean of four quarters the shares were {{k4_PFOS}}% and {{k4_PFOA}}% (Fig. 7c, Supplementary Table 12). The five other states gave the same picture at a higher level of error. In national entry points with four samples, where most repeats fall within a year, using two samples instead of one reduced wrong decisions slightly, from {{n1_PFOS}}% to {{n2_PFOS}}% for PFOS and from {{n1_PFOA}}% to {{n2_PFOA}}% for PFOA, by avoiding unconfirmed exceedances at the price of more missed ones.

![**Fig. 7 Why decisions change.** a) Standard deviation of a single result on the log scale, estimated from pairs of results in California wells with a mean of at least 4 ng/L, by time between samples. Same-day pairs include identical records. b) Share of California wells whose later mean exceeded 4.0 ng/L, by first result at the reporting limits used in the state. ND, not detected. c) Share of points where the mean of the most recent one to four sampled quarters gave a different decision from the mean of the next four. Filled symbols, California wells; open symbols, five other states. Bars are 95% confidence intervals.](../figures/Figure_7.png){width=6.5in}

## Single-result triggers depend on sampling frequency

We used entry points with four samples to ask how the number of samples affects a trigger based on any result at or above 12 ng/L (Fig. 8). Averaged over all subsets of the samples, the expected number of triggered entry points rose from {{tr1_PFOS}} with one sample to {{tr4_PFOS}} with four for PFOS, a ratio of {{trg_PFOS}} (95% CI {{trg_ci_PFOS}}). For PFOA it rose from {{tr1_PFOA}} to {{tr4_PFOA}}, a ratio of {{trg_PFOA}} ({{trg_ci_PFOA}}). A trigger based on the mean did not rise with the number of samples; the ratios were {{trm_PFOS}} ({{trm_ci_PFOS}}) and {{trm_PFOA}} ({{trm_ci_PFOA}}). That a trigger on any sample cannot fall as samples are added follows from its definition; the finding is the size of the increase. In California wells, where concentrations are steadier, four sampled quarters gave ratios of only {{tw_PFOS}} ({{tw_ci_PFOS}}) and {{tw_PFOA}} ({{tw_ci_PFOA}}). Two systems with the same water can thus face different requirements because one was sampled more often.

![**Fig. 8 Trigger frequency and number of samples.** Number of entry points triggered with one to four samples, relative to one sample, for a) PFOS and b) PFOA. Solid lines: any sample at or above 12 ng/L. Dashed lines: mean at or above 12 ng/L. Grey squares: any sample at or above 12 ng/L in California wells with eight sampled quarters. Shading and bars show 95% confidence intervals. All {{n4_PFOS}} entry points with four PFOS results ({{n4_PFOA}} for PFOA) were used.](../figures/Figure_8.png){width=5.2in}

## Where follow-up still fails

At a threshold that misses 10% of later exceedances, every missed entry point had a non-detect for the target compound in its index sample, and {{err_np_PFOS}}% (PFOS) and {{err_np_PFOA}}% (PFOA) had no PFAS detected at all. About three-fifths ({{err_low_PFOS}}% and {{err_low_PFOA}}%) had later means between 4 and 6 ng/L, compared with {{cau_low_PFOS}}% and {{cau_low_PFOA}}% of exceedances that were caught. The remaining misses are thus mostly small exceedances with no early chemical signal, which no rule based on the index sample can be expected to find.

# Discussion

A single PFAS result is an uncertain guide to the decision that later samples will support. In the national data, between a fifth and a quarter of first results above the MCL were not confirmed, and a similar share of later exceedances was missed. State records from five other states gave broadly similar rates, while California wells were steadier. Part of the difference may reflect source type, because surface water supplies changed more than groundwater in the national data. No single error rate applies everywhere. The earlier reports of limited variation over time [@smalling; @island] and of wide scatter [@steele; @hall] can both be right, because a change that is small compared with the range of PFAS concentrations is large enough to cross a limit of 4 ng/L.

The state data also show where the error comes from. Two results from the same day agreed within about a tenth, and results weeks or years apart did not. Laboratory repeatability is therefore not the main problem, and re-analysing a stored sample is unlikely to settle a doubtful decision. The same data show that averaging a longer run of recent samples did not predict the next year better than the latest result in regularly monitored wells. Regression to the mean [@barnett] explains why high first results fall back, but here it is joined by real movement in the water, consistent with the within-system variability built into EPA's national model [@cadwallader; @tsd]. The practical reading is that monitoring needs to continue over time, particularly for sources near the limit. Our design cannot say whether pumping, blending, plume movement or season causes the change.

The most useful result for utilities is also the simplest. PFAS are known to occur together [@tsd; @cadwallader], and several have lower reporting limits than PFOS and PFOA in UCMR 5. A detection of any of them is a warning even when the regulated compounds are not reported. Following up on that signal roughly halved missed exceedances nationally. It outperformed random follow-up in the national data, in California wells, where the test was fixed in advance, and in five other states taken together, although by a smaller margin outside the national data. It needs no model and no new measurement, and in the national data it found an exceedance for about a quarter of the laboratory cost of random follow-up. That cost excludes staff time and any treatment that follows, and the rule still more than doubles the entry points revisited compared with acting on exceedances of either compound alone.

The model results carry a different lesson. In national cross-validation, gradient boosting beat the simple rule by about three percentage points, with confidence intervals that excluded zero. In two independent sources of data that advantage disappeared, although the model still ranked California wells better than the first result alone. Had we stopped at internal validation, we would have recommended a model that offers most users nothing beyond a rule they can apply by hand. This supports calls for external tests before machine learning is used in water management [@jiang; @liu; @airev] and matches guidance in other fields [@tripod]. Our own censored model gave no gain at any stage, in line with the strong record of tree ensembles on tabular data [@grinsztajn].

Models remain useful where an agency must choose a miss rate and plan the workload. Thresholds set on national data gave close to the intended miss rates in California wells. The guarantee is an average over systems like those used for calibration, however, and it did not hold on average across all states left out of the national calibration unless states were treated as the units, at a much higher workload. Agencies should check the achieved miss rate as new results arrive.

The findings on the 12 ng/L trigger bear on a current proposal [@fr2026]. A rule that responds to any single result penalises frequent sampling: with four samples instead of one, the number of triggered entry points rose by {{trp_PFOS}}% for PFOS and {{trp_PFOA}}% for PFOA nationally, and by {{twp_PFOS}}% and {{twp_PFOA}}% in the steadier California wells. A trigger based on an average, or one that states the number of samples to be considered, would avoid this effect. The proposal refers in different passages to "any" result and to the "most recent" results, and our analysis applies to the first reading. An any-result trigger is more protective, because it catches short-lived peaks, so the choice involves a value judgement that our analysis cannot settle.

Several limits apply. The outcome is itself measured from few samples; {{one_later}}% of national entry points had only one later sample. None of the data sets determines compliance, and our outcome imitates the averaging rule without replacing it. California wells are sources, not entry points, and wells with detections were resampled more often; weighting addresses this only as far as the measured variables explain it. The records from the five states mix raw and treated water, and changes in treatment there may add to disagreement. Same-day pairs usually come from one laboratory and probably one batch, so day-to-day drift within a laboratory is counted here as change in the water. Results are unweighted and describe the sampled points, not all US supplies. All data come from one country, although the problem of deciding from few samples is general.

Within those limits, the evidence supports three practices: treat a first result as provisional, use every PFAS in the laboratory report when choosing where to sample again, and define triggers so that they do not depend on how often a system is sampled.

# Methods

## Data

UCMR 5 required all public water systems serving more than 3,300 people, and a representative sample of smaller ones, to test finished water for 29 PFAS and lithium [@ucmr5]. We used the occurrence file released in October 2026 (SHA-256 checksum in the repository), which holds 1,991,977 results from 10,313 systems collected between January 2023 and June 2026. The unit of analysis is the entry point, defined by system, facility and sampling point. Reporting limits were 4 ng/L for PFOS and PFOA and 3 to 5 ng/L for the other PFAS used as predictors. History came from UCMR 3 [@ucmr3]. Populations served came from the federal drinking water information system [@sdwis]. The data contain no information on individuals, and no ethical approval was needed.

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

which bounds the expected loss at $\alpha$ for an exchangeable new system [@crc]. In each repeat three folds were used for training, one for calibration and one for testing. For left-out states we also used states as the exchangeable units, following work on hierarchical data [@dunn], with cross-validated scores in place of a separate calibration set; that variant is approximate.

## Workload comparison and trigger analysis

Each rule was compared with the model by following up the same number of entry points in order of predicted probability. Differences in miss rate were bootstrapped by system. The random comparison followed up every detection of the target plus the same number of other entry points as the any-PFAS rule, drawn at random; its miss rate is the exact expected value. For the trigger analysis we used entry points with exactly four samples. For $k=1,\dots,4$ we computed the share of all $k$-sample subsets that met the trigger and summed over entry points, which gives the expected number triggered with $k$ samples at random times.

## External validation

The protocol for this part was committed to the repository before any California concentration, detection rate or outcome had been tabulated. We used all laboratory results for the same 13 PFAS in the state's public files from 2019 to November 2026 [@cadata]. The primary set was wells whose sampling point name showed no treatment, blending or process position, so that treatment could not explain changes. Results from the same day were averaged and non-detects set to zero. The index sample was the first with both PFOS and PFOA. Later samples were taken 30 days to 36 months afterwards; they were averaged by calendar quarter and then over quarters, because sampling was irregular, and compared with 4.05 ng/L.

Three confirmatory tests were specified, each adjusted by Holm's method over the two compounds: the any-PFAS rule misses fewer exceedances than random follow-up of equal size; gradient boosting has a higher average precision than logistic regression on the index result; and at the workload of the rule, boosting misses fewer exceedances than the rule. Results were first censored at the UCMR 5 reporting limits. Both models were trained on national data without California and applied unchanged. Predictors that California lacks were left out: the questionnaire, lithium, UCMR 3 history, location rates and the number of later samples. The tests were repeated with inverse-probability weights [@seaman] from a logistic model for being resampled, given the index results, system size and year, and on intakes, springs and treated points.

The second source was EPA's compilation of drinking water results from state agencies [@stdata]. We kept states that reported non-detects and had at least 200 repeatedly sampled points. In the New Jersey records every result without a concentration carries a reporting limit with a "less than" sign, so these were taken as non-detects. The definitions were as above, and the model for each state was trained without California and without that state.

## Variation, reporting limits and number of samples

Variation was estimated in California wells with a mean of at least 4 ng/L from pairs of detected results: for a pair with log ratio $r$, the variance of a single result is $r^2/2$. Values were averaged within wells and then over wells for each interval of time; same-day pairs were pooled directly. The value of low reporting limits was measured by five-fold cross-validation within California, with the same outcome and with predictors either as reported or censored at national limits. For the number of samples we used points with at least eight sampled quarters, based decisions on the mean of the last one to four of the first four, and compared them with the mean of the next four. Decision bands were estimated on random halves of the systems and checked on the other half, 100 times.

Predictor contributions are SHAP values for trees [@shap], computed for held-out systems and summed within groups before taking absolute values.

## Departures from the protocols

The first protocol was committed to the repository before any model was fitted; counts of agreement between the first sample and the four-sample mean had been seen by then and are listed in it. The matched-workload and random follow-up comparisons, the subgroup results, the adjusted source water comparison and the sensitivity checks on sample order and limit were added later and are exploratory. In the external part, the second protocol specified only the first test and the disagreement rates for the five states; the model comparison there, the number of samples outside California, the trigger analysis in wells, the predictor contributions, the population estimates and the costs were added after the California results were known.

## Use of a large language model

A large language model (Claude, Anthropic) was used extensively in this work: to search the literature, propose the study design, write and run the analysis code, and draft the manuscript. [The authors must state here what they checked, and confirm that they reviewed the code, results, references and text and take full responsibility for them.]

# Data availability

UCMR 5 and UCMR 3 occurrence data are available from the US EPA at https://www.epa.gov/dwucmr. California results are available from the State Water Resources Control Board, and the compiled state results from EPA's PFAS Analytic Tools; addresses are in refs. {{REFN}}. The processed tables, source data for all figures and complete results are in the project repository [repository URL and archived DOI to be added].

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
