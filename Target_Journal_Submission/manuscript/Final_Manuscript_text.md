# First PFAS samples are uncertain guides to later drinking water exceedances {.title}

[Author One]^1^, [Author Two]^1^

^1^ [Department, Institution, City, Country]

Corresponding author: [name, e-mail]

# Abstract

Utilities judge per- and polyfluoroalkyl substances (PFAS) in drinking water from few samples. At 97% of 26,098 US sites, first and later samples agreed on whether PFOS (or PFOA) exceeded the 4 ng/L limit, mainly because most had no exceedance. Yet 22–25% of first exceedances were not confirmed, usually by one sample, and 20–22% of later ones missed. In California wells over four quarters, with higher concentrations, these shares were 13–16% and 3–7%. Where reports stop at 4 ng/L, revisiting sites with any PFAS detected, not only exceedances, cut misses from 16% to 9–10% but doubled visits; as many partly random visits left 13–14%. This rule beat random visits in California, France and, less clearly, five states. With lower reporting limits, the federal 2 ng/L trigger missed fewer in California. A machine-learning gain was not confirmed elsewhere. First results near the limit are provisional; other PFAS suggest retesting non-detects sooner.

# Introduction

Per- and polyfluoroalkyl substances (PFAS) are found in drinking water across the United States and elsewhere^1,2^, often near industry, military fire-training areas and wastewater plants^3,4^. Exposure is unevenly distributed^4,5^ and associated with several health outcomes^6^. In 2024 the US Environmental Protection Agency (EPA) set limits of 4.0 ng/L for perfluorooctanoic acid (PFOA) and perfluorooctane sulfonic acid (PFOS), judged on a running annual average^7^. The European Union limits the sum of 20 PFAS to 100 ng/L^8^. Before an average exists, utilities and regulators decide from a handful of samples. The US rule asks for two or four initial samples from most systems, and for quarterly sampling afterwards if any regulated PFAS reached its trigger level, which is 2.0 ng/L for PFOA and PFOS^7^. We study the first result because it comes before the others: a programme can use it to order its sampling and a utility to act early, and where no trigger applies it may be the only one. Many existing results stop at 4 ng/L. A utility must then choose where to sample first or sooner, and where to pay first for a lower reporting limit.

Decisions from so few samples can be wrong in two ways. A high first result can fall back below the limit, as expected from regression to the mean^9^, and a low one can precede an exceedance. Most environmental professionals in one survey placed far too much confidence in a hypothetical positive result^10^. The closest precedent concerns arsenic. From repeat samples of about 8,800 wells, one study estimated the chance of later exceeding a limit given the current concentration, recommended yearly tests above half the limit, and concluded that one result below the limit is not enough^11^. Another related changes in arsenic to redox conditions and major ions, and possibly to water levels and pumping^12^. For lead, compliance data have shown how uncertain a system's status can be^13^.

For PFAS the evidence is mixed. Variation over time was limited at the few locations revisited in a national tap-water survey^1^, in a community supplied by a contaminated aquifer^14^ and in 790 private wells in New Hampshire, where the mean coefficient of variation was below 25%^15^. Concentrations did change in a North Carolina community, whose authors warned that infrequent sampling may miss contamination^16^, and in 13 wells in Pennsylvania^17^. Monthly grab samples failed to represent PFAS in two rivers^18^. At one contaminated military installation, three wells exceeded the advisory level in only one or two of eight monthly samples. The authors warned about random variation in a single annual measurement, although data from a second base led them to judge monthly sampling not useful^19^.

National and state studies predict or explain where PFAS occur^20–22^, and EPA's simulations treat entry-point concentrations as constant^23–25^. Other recent work on the national data that we use concerns occurrence and geography^26^, non-detects^27,28^, reduced monitoring^29^, pairs of PFAS^30^ and gaps in sampling^31^; a registered plan concerns the certainty of single results^32^, and EPA's Data Finder gives averages by location (https://www.epa.gov/dwucmr/fifth-unregulated-contaminant-monitoring-rule-data-finder). One data deposit overlaps directly with our first question: the first of four rounds missed 36% (PFOS) and 43% (PFOA) of the entry points that reached 4 ng/L in any round^33^. It counts the first round within the outcome, and does not separate first exceedances that were contradicted.

To our knowledge, and as far as the public records of unpublished work show, no study has measured nationally how often a first PFAS result above the limit is contradicted, counted missed exceedances from later samples alone, or tested follow-up rules against equal random effort in other programmes. Models of water quality are also rarely tested where they would be used. A survey of machine learning in water treatment found validation on future or external data in only 18% of 423 studies^34^, and models of US drinking water contamination lost skill in regions left out of training^35^.

Here we use the repeat samples of the Fifth Unregulated Contaminant Monitoring Rule (UCMR 5)^36^, a national programme, and three separate sets of monitoring data, from California, five other states and France^37–39^. We ask three questions. How often do first and later samples lead to different decisions? Which follow-up rule finds the exceedances that the first sample misses, and how much does that depend on the reporting limit? Why do results change, and would more samples or a model help? The planned tests each followed a protocol written before the analysis.

We call every sampling location a site: an entry point to the distribution system in the national data, mainly an untreated well in California, and a sampling point elsewhere.

# Results

## First exceedances are often not confirmed

UCMR 5 contained 26,098 sites in 10,228 systems with a PFOS result and at least one later sample, taken 30 days or more after the first. The outcome is whether the mean of the later samples exceeds the limit of 4.0 ng/L, with non-detects as zero. If not, a first exceedance is 'not confirmed'; if so, and the first result did not exceed the limit, the later exceedance is 'missed'.

First and later decisions agreed at 97% of sites for each compound (Fig. 1a), mainly because most sites had none: at 92% (PFOS) and 93% (PFOA) neither result was above the limit. Calling every site below the limit would have been right at 94%. Among sites with an exceedance in either, the decision changed at 35% (PFOS) and 38% (PFOA).

Of 1,678 first PFOS exceedances, 22% (95% confidence interval (CI) 20 to 25%) were not confirmed, and of 1,596 for PFOA, 25% (22 to 28%). The first sample missed 20% (18 to 22%) of the 1,625 later PFOS exceedances and 22% (19 to 24%) of the 1,532 PFOA exceedances. In 217 of the 1,229 systems with a later exceedance, serving 9.2 of 58 million people, the first samples had missed it everywhere (Supplementary Fig. 1).

Most sites (74%) had only one later sample. For these, 'not confirmed' means that two samples disagreed, not that the first was wrong; for two interchangeable samples both rates should be similar, as they were (Table 1). With three or more later samples, mostly in surface water, 38% and 34% of first PFOS and PFOA exceedances were not confirmed (Supplementary Table 1).

At national sites with four samples, judged by the mean of the last two, deciding from the mean of two instead of one cut the share not confirmed from 35% to 23% (PFOS) and from 33% to 25% (PFOA), but raised the share missed from 21% to 26% and from 25% to 32% (Supplementary Table 2).

**Table 1. Agreement between first and later decisions, by outcome and data set.** Same decision: share of all sites. Not confirmed, of first exceedances, and missed, of later ones: with 95% confidence intervals from resampling whole systems. Results below UCMR 5 limits (4 ng/L) count as zero. Sites are those for PFOS; numbers for PFOA differ slightly. State and French shares are unweighted and probably understate misses.

| Data and outcome | Sites | PFOS same decision (%) | PFOS not confirmed (%) | PFOS missed (%) | PFOA same decision (%) | PFOA not confirmed (%) | PFOA missed (%) |
|---------------------------------|---------|-----------|--------------|-------------|-----------|--------------|-------------|
| National, all sites | 26,098 | 97 | 22 (20–25) | 20 (18–22) | 97 | 25 (22–28) | 22 (19–24) |
| National, one later sample | 19,297 | 97 | 18 (15–20) | 20 (18–23) | 97 | 22 (19–25) | 22 (19–25) |
| National, three or more later samples | 6,390 | 97 | 38 (32–43) | 18 (14–23) | 97 | 34 (29–39) | 19 (15–24) |
| Five states, all later samples | 4,786 | 94 | 22 (18–26) | 9 (7–12) | 93 | 17 (15–20) | 9 (7–11) |
| France, all later samples | 6,005 | 96 | 33 (28–38) | 31 (27–37) | 98 | 30 (24–37) | 22 (16–28) |
| California wells, all later samples | 6,252 | 97 | 11 (8–14) | 10 (8–13) | 96 | 17 (14–21) | 13 (10–16) |
| California wells, each of the next four quarters | 778 | 94 | 13 (8–18) | 3 (1–6) | 94 | 16 (11–22) | 7 (3–11) |

Among outcomes independent of the first sample, California wells sampled in each of the next four quarters, with results below 4 ng/L as zero, came closest to the federal average: 13% and 16% of first exceedances were not confirmed and 3% and 7% of later ones were missed. With values as reported, 9% and 10% were not confirmed, and with the first sample included, as the rule does, 7% and 12% (Supplementary Table 3). Higher concentrations partly explain these low rates: at the national mix of concentrations, 18% and 23% would not have been confirmed in all California wells, less than nationally for PFOS but not clearly for PFOA (exploratory). Of all California wells whose first exceedance was not confirmed over all later samples (97 for PFOS, 128 for PFOA; values below 4 ng/L as zero), 74% (95% CI 64 to 84%) and 78% (69 to 85%) still had a later mean, as reported, of at least 2 ng/L, the level that calls for quarterly sampling (exploratory). Nationally, at 72% and 71% of unconfirmed sites no later result reached the reporting limit.

French first exceedances were contradicted more often (Table 1): at the national mix of concentrations, by 18 (95% CI 10 to 25) percentage points for PFOS and 18 (10 to 26) for PFOA (exploratory; some concentration bands held few sites).

Disagreement was greatest near the limit (Fig. 1b): 60% (PFOS) and 62% (PFOA) of first results above 4 and up to 6 ng/L were followed by an exceedance. Even above 12 ng/L, 7% and 13% were not confirmed. After a non-detect only 1.2% exceeded later, but these made up 294 PFOS and 304 PFOA exceedances.

In surface water, 35% and 34% of first exceedances were not confirmed, against 17% and 22% in groundwater (Supplementary Table 4), a difference that shrank to 7.2 percentage points for PFOS (95% CI 3.2 to 11.1) and 1.6 for PFOA (−2.8 to 5.9) with one later sample and equal first concentrations (Supplementary Table 5). Treatment did not explain the disagreement: where none that removes PFAS was reported, 21% and 23% were not confirmed (Supplementary Table 6). The pattern held whichever of four samples came first and at limits of 5, 6, 8 or 12 ng/L (20 to 43% not confirmed).

![**Fig. 1 First samples and later outcomes.** a) National sites by the decision from the first sample and from the mean of the later samples. Dark cells: the two decisions differ. b) National sites whose later mean exceeded 4.0 ng/L, by first result, with 95% confidence intervals from resampling whole systems. Not detected: below 4 ng/L; 4.0 includes results below 4.05 ng/L.](../figures/Figure_1.png){width=6.5in}

## Other PFAS help when reporting limits are high; lower limits help more in California

For results that stop at about 4 ng/L, as in UCMR 5, we compared four rules (Table 2, Fig. 2a,b). Following up PFOA or PFOS above the limit covered 9% of sites and missed 16% of later exceedances of each compound. Following up *any* detection among 13 PFAS (listed in Methods), the any-PFAS rule, cut misses to 10% (PFOS) and 9% (PFOA), but doubled the workload to 18%. PFOA or PFOS detected, plus random sites up to the same workload, would have missed 14% and 13%, so the other PFAS account for 3.7 (95% CI 2.8 to 4.7) and 4.3 (3.3 to 5.5) percentage points. In this exploratory comparison gains elsewhere were 0.7 to 8.6 percentage points, with every interval excluding zero. In the five states, however, intervals reached zero in all three sensitivity analyses for PFOS and in two for PFOA, including that with values below 4 ng/L as zero; there PFOA in France only just excluded zero (−4.02 to −0.01; Supplementary Table 7).

Compared with acting only on exceedances, the rule added 2,533 visits and flagged 180 further later exceedances: one for every 14 visits (95% CI 12 to 16), against 58 at random. At EPA’s prices^25^, laboratory fees per later exceedance found are at best $4,300 to $8,200, against $17,800 to $19,500 at random, without and with field blanks (Supplementary Table 8). An estimated 58% (95% CI 49 to 67%) of the national gain came from finding affected systems: against random visits in the same systems, 2.1 (1.5 to 2.7) of the 5.0 percentage points for either compound remained (exploratory); only 814 of 10,228 systems had both flagged and unflagged sites. The gain within systems was also clear in California and, except for PFOA alone, in France, but not in the five states.

After a non-detect, the chance of a later exceedance was 0.8% (PFOS) and 0.6% (PFOA) when nothing else was found, and 5% and 9% when three or more other PFAS were (Supplementary Table 9, for use by hand).

UCMR 5 reports only to twice the federal trigger for PFOA and PFOS. We therefore tested the trigger levels on data from laboratories that report lower, where PFAS that were not measured counted as not detected (Supplementary Table 10). In California wells the trigger missed fewer later exceedances than the any-PFAS rule, by 4.1 percentage points for PFOS (95% CI 2.6 to 5.7) and 2.2 for PFOA (0.8 to 3.6), at almost the same workload (Table 2; planned as a description, not a test). In wells with all 13 PFAS measured, the interval for PFOA reached zero. Elsewhere the result was mixed (Supplementary Table 11): in the five states the trigger also missed fewer, but with more follow-up (42% of sites against 34%); 13 of 39 exceedances that it missed followed a non-detect with a limit above 2 ng/L or not stated. In France neither compound showed a clear difference; for either compound together it was clear only with results as reported (Supplementary Table 12).

Adding every other PFAS detection to the trigger did not pass its planned test. Against equal random additions, misses of PFOS and PFOA changed by −0.1 and −0.4 percentage points in California (adjusted p = 0.76 and 0.41) and by −2.1 and −0.8 in France (p = 0.06 and 0.76). For either compound, intervals excluded zero in France and in California wells with all 13 PFAS measured, but not after weighting, so the question is unresolved (exploratory). EPA has proposed to remove the trigger levels for all PFAS except PFOA and PFOS^40^. With those two triggers alone, misses of either compound rose by at most 0.3 percentage points in any of the three.

Of California wells first reported between 3 and 4 ng/L, 32% (PFOS) and 36% (PFOA) later exceeded the limit, against less than 1% with no detection (Fig. 2c). No concentration gave a safe lower cut-off (Supplementary Table 9).

**Table 2. Follow-up rules and the reporting limit they need.** Shares with 95% confidence intervals from resampling whole systems. Outcomes use results as reported (values below 4 ng/L as zero: Supplementary Tables 7 and 12); rules that need 3 ng/L or more use UCMR 5 limits. Random sites are added up to the workload of the next row. A PFAS that was not measured counts as not detected.

| Data | Followed up when | Reporting limit needed (ng/L) | Followed up (%) | PFOS exceedances missed (%) | PFOA exceedances missed (%) |
|------------------|----------------------------------|---------------|--------------|------------------|------------------|
| National | PFOA or PFOS above 4.0 ng/L | 4 | 9 | 16.3 (14.3–18.4) | 15.7 (13.6–17.8) |
| National | PFOA or PFOS detected | 4 | 9 | 15.1 (13.1–17.1) | 14.6 (12.5–16.5) |
| National | The same, plus random sites | 4 | 18 | 13.6 (11.8–15.3) | 13.0 (11.2–14.8) |
| National | Any PFAS detected | 3–5 | 18 | 9.9 (8.3–11.5) | 8.7 (7.3–10.3) |
| California wells | PFOA or PFOS detected | 4 | 17 | 10.1 (7.6–12.9) | 9.3 (6.9–11.9) |
| California wells | The same, plus random sites | 4 | 24 | 9.2 (7.0–11.8) | 8.5 (6.3–10.9) |
| California wells | Any PFAS detected | 3–5 | 24 | 7.4 (5.3–9.9) | 5.1 (3.4–6.9) |
| California wells | Federal trigger levels | 2 | 25 | 3.3 (2.0–5.0) | 2.9 (1.7–4.3) |
| California wells | Federal trigger or any PFAS detected | 2 or lower | 32 | 2.9 (1.7–4.5) | 2.3 (1.2–3.5) |

![**Fig. 2 Follow-up rules and low results.** a, b) Share of later exceedances missed against share of sites followed up in the national data. Symbols: fixed rules; cross: random sites added up to the workload of the any-PFAS rule; curves: models. c) California wells whose later mean exceeded 4.0 ng/L, by first result at the reporting limits used in the state. ND, not detected. Bars are 95% confidence intervals from resampling whole systems.](../figures/Figure_2.png){width=6.5in}

## The rule beat random follow-up in California and France, less clearly in five states

In California and France, the any-PFAS rule passed its planned tests against random follow-up (Fig. 3a, Supplementary Tables 13 and 14). Unlike in Table 2, later results were also censored at UCMR 5 limits, and random follow-up started from detections of the compound in question only, a weaker baseline. In the 6,252 untreated California wells, the share missed changed by −2.4 percentage points for PFOS (95% CI −3.7 to −1.4) and −5.9 for PFOA (−7.9 to −4.1; adjusted p = 0.002 for both), and at the 6,005 French sites by −8.9 (−12.2 to −5.8) and −6.0 (−9.5 to −3.0; adjusted p = 0.002 for both).

In both places sites were sampled again more often after a detection. Weighting for this kept the advantage but raised the misses (Supplementary Table 13), so unweighted rates probably understate the misses. Of 90 first results above the French limit for the sum of 20 PFAS, 60% were not confirmed.

EPA's compiled records from Massachusetts, New Jersey, Vermont, Michigan and Illinois, mostly from before 2022, covered 4,786 sites. EPA warns against comparisons between states, which sampled and reported differently^38^. The advantage was clear only in Massachusetts; three states had only 17 to 33 later exceedances each. Pooled, the differences favoured the rule (−2.3 percentage points, −3.7 to −1.2, and −1.1, −1.9 to −0.5).

![**Fig. 3 Tests in other monitoring programmes.** Later exceedances missed by a) the any-PFAS rule minus equal random follow-up and b) gradient boosting minus the any-PFAS rule at the same workload. The three national rows in b use all predictors, or only those also available in California or France. Values below zero favour the first method named. Bars: 95% confidence intervals from resampling whole systems, cut at the edge of the plot. Results censored at UCMR 5 limits.](../figures/Figure_3.png){width=6.5in}

## Results change between dates, together with other constituents

In California wells with a mean of at least 4 ng/L, results from one laboratory differed by more than 30% in 16% of pairs taken 1 to 45 days apart (averaged over wells; 9% of all pairs), against 1 to 3% of same-day pairs (exploratory; Supplementary Table 15). These changes came from a minority (5% of wells held 71% and 69% of the variance; the median well varied by 8 to 9% over weeks, against 6 to 8% within a day with two analysis dates and 3 to 5% with one), and 92% and 86% of same-day pairs with two analysis dates also used two methods, so date and method cannot be separated. Variation rose with time (Fig. 4a).

![**Fig. 4 Variation over time and what changes with it.** a) Standard deviation of a single result (100 times that of the logarithm), from pairs in California wells with a mean of at least 4 ng/L: averaged over wells (filled) and for the median well (open). Left of the line: same-day pairs from one laboratory; right: daily means from any laboratory, so the two parts are not one series. b) Rank correlation between sizes of changes in PFAS and in other constituents of a well. c) Sites where the mean of the most recent one to four sampled quarters and that of the next four gave different decisions, in California wells (filled) and five other states (open). Bars: 95% confidence intervals.](../figures/Figure_4.png){width=6.5in}

In a planned test of whether the water itself changes, larger changes in PFAS between consecutive samples went with larger changes in nitrate, with rank correlations of 0.29 (95% CI 0.22 to 0.34) for PFOS and 0.27 (0.19 to 0.34) for PFOA, and in electrical conductivity, with 0.22 (0.13 to 0.30) and 0.19 (0.10 to 0.26; all adjusted p ≤ 0.004; Fig. 4b, Supplementary Table 16). This fits changes in the water of some wells, although sampling errors and slower laboratory drift could contribute. More nitrate did not mean more PFOS (signed correlation 0.03, −0.06 to 0.11); the direction differed between wells by more than chance allows (p = 0.0005). A season common to all wells explained less than 0.1% of the variation within wells, and linear trends about a quarter (6% expected by chance). A change in nitrate was not confirmed as a prompt for testing again (planned test, adjusted p = 0.10 for both compounds).

In California wells, averaging more recent samples did not help: in the 1,614 with at least eight sampled quarters, the most recent quarter gave a different decision from the mean of the next four in 4.2% (PFOS) and 4.4% (PFOA), and the mean of four quarters in 4.3% and 4.6% (Fig. 4c, Supplementary Table 2).

Four samples instead of one multiplied the expected number of sites with any result of 12 ng/L or more, a trigger under one reading of a proposal by EPA^41^, by 1.8 (PFOS) and 1.9 (PFOA) nationally, but by only 1.16 and 1.33 in California wells (exploratory in wells; Supplementary Fig. 2).

## Models rank sites better but do not beat the rule elsewhere

We compared nine methods on held-out systems (Supplementary Fig. 3, Supplementary Tables 17 and 18). Average precision (1 is perfect, about 0.06 random) was 0.756 for PFOS and 0.703 for PFOA with the first result alone, and 0.817 and 0.793 for gradient boosting with all predictors. Our proposed method, boosting informed by a censored random-effects model, brought no improvement in its planned test against a random forest, the best other method (differences −0.0023 and 0.0011; adjusted p = 0.43 and 0.73). Exceedances after a non-detect remained hard to foresee (average precision 0.067 and 0.135).

At the workload of the any-PFAS rule, boosting missed 2.4 (PFOS) and 2.9 (PFOA) percentage points fewer exceedances nationally, and 1.8 to 2.6 fewer with only the predictors available in California or France (Supplementary Table 19). This gain was not confirmed elsewhere (Fig. 3b). In planned tests in California, boosting ranked wells better than the first result alone but missed no fewer exceedances than the rule (model minus rule 0.4 percentage points, −0.7 to 1.7, and 0.6, −0.7 to 2.0; adjusted p = 0.96 for both), and missed more for PFOS where all 13 PFAS were measured (2.7, 0.7 to 5.1; exploratory). In planned tests in France it ranked sites better for PFOS but not clearly for PFOA (adjusted p = 0.13), and did not clearly beat the rule (0.8, −1.6 to 3.6, and −1.9, −5.0 to 0.6; adjusted p = 0.62 and 0.49); for PFOA a gain of the national size remains possible. The five states showed no clear gain (Supplementary Tables 14 and 20). In a planned test in both places, the table for use by hand beat the first result alone for PFOS but not for PFOA (adjusted p = 0.82 and 0.68; Supplementary Table 21).

Conformal risk control^42^, which sets a follow-up threshold to keep the expected miss rate at or below a target, worked in national cross-validation and, on average, in a later period (Supplementary Tables 22 and 23). National thresholds failed in France for PFOS at all three targets (17.4% missed at 10%), narrowly in California wells for PFOS at 5% (5.4%), and on average across left-out states, where miss rates exceeded all three targets for both compounds (36% at 20% for PFOS). Local recalibration corrected this in France only on average, and raised follow-up from 22% to 51% of sites (Supplementary Table 24). Predictor groups, regions and robustness are in Supplementary Figs. 4, 5 and 6 and Supplementary Table 25.

# Discussion

First and later samples led to the same decision at 97% of national sites, mainly because most sites had no exceedance. This says little about a first exceedance: between a fifth and a quarter were not confirmed, and a similar share of later exceedances was missed. Averaging two samples cut unconfirmed exceedances but raised misses, so a programme must decide which error costs it more. In California wells over four quarters the share not confirmed was about 40% lower, and under a third as many were missed; higher first concentrations explain a large part of the first difference. Most contradicted California wells, over all later samples, stayed at levels that call for quarterly sampling, so reversals affect compliance more than the need to sample. In France first exceedances were contradicted more often than nationally, above all at equal concentrations; French results describe distributed water, whose supply can change.

Earlier reports of limited^1,14,15^ and of marked variation^16,17^ can both be right. The median California well varied by about 10% within 45 days and by 26 to 28% over more than four years (Fig. 4a). Averaged over wells (dominated by large changes), a single result varied by 24 to 27% within 4.5 months. Repeat samples within 120 days varied by 18–28% in Massachusetts and 37–43% in Wisconsin at 2 to 20 ng/L^29^. Such variation can cross a limit of 4 ng/L, but not explain falls from above 12 to below 4 ng/L (7% and 14% of such results with one later sample); unreported treatment, another source or a mix-up are possible.

In California, PFAS changed most when nitrate and dissolved salts, measured by separate methods, changed. Analytical error alone is thus unlikely to explain the pattern, but the correlations are modest, laboratory drift could contribute, and large changes came from a minority of wells. A plausible cause is that the mixture of water drawn by a well shifts, for example as pumping or water levels change. In Modesto, California, summer pumping drew shallow water with more nitrate and uranium^43^, although we found no season common to all wells. The varying direction of the relationship fits this, if nitrate-rich shallow water carries PFAS in some places only. We have no pumping or water-level records, and sampling the wrong tap would look the same. Regression to the mean^9^ explains why high first results fall back, not why PFAS changed with nitrate.

The best follow-up rule depends on how low the laboratory reports. PFAS occur together^23^, which has improved predictions in California groundwater^44^, and several have lower reporting limits than PFOS and PFOA in UCMR 5. Following up any detection doubled the workload, but missed fewer exceedances than equal random follow-up in all four data sets, though not clearly for single compounds in the five states. An estimated 58% of the national gain came from finding affected systems, so the rule serves state or national programmes first; only 8% of systems offered a choice among their own sites, where the five states showed no clear gain. The idea is not new: one regulated PFAS at its trigger level already starts quarterly monitoring of all of them^7^.

Where laboratories reported lower, the federal trigger levels missed fewer exceedances than the any-PFAS rule: in California at similar workload, and in the five states with more follow-up. In France the difference was unclear. Whether other PFAS add to them is unresolved: the planned test did not confirm a benefit, but some exploratory results point to a small one. In California, at similar workload, our results thus support the federal trigger levels and the low reporting limits that they need, which we did not price and which may cost more.

The any-PFAS rule does not fill a gap in the federal rule. All initial samples are required whatever the first one shows, and a site starts with quarterly sampling unless all its results are below the trigger levels, which 'less than 4 ng/L' does not show^7^. With such results, as in UCMR 5, the rule changes the order of sampling, not its cost: it can help a programme choose among systems, and a utility with other PFAS at only some sites choose where to sample sooner or pay first for a lower reporting limit. It can also help countries without a trigger near 2 ng/L.

In national cross-validation, gradient boosting beat the simple rule by two to three percentage points. Three separate monitoring programmes did not confirm this. National risk-control thresholds also failed for PFOS in France and on average across left-out states; local calibration corrected this in France only on average, by following up about half of all sites. Models must be retrained with our code, and the achieved miss rate checked, wherever used. In May 2026 EPA proposed interim measures for systems with results at or above 12 ng/L^41^. If any single result counts, more samples trigger more sites but also find more real peaks.

The outcome itself rests on few samples, for 74% of national sites on one. Treatment is as reported by the utilities, and changes of source or blending are not recorded. None of the data sets determines compliance, and California wells are sources, not entry points. State orders directed sampling to wells near airports, landfills and earlier detections (https://www.waterboards.ca.gov/pfas/drinking_water.html); wells already under suspicion may be contradicted less often. In California and France, sites with detections were sampled again more often; weighting raised the misses and corrects this only partly. The five states mix raw and treated water, which only Michigan labels. Results are unweighted unless stated and describe the sampled sites, not all supplies, in two high-income countries.

The evidence supports two practices. Treat a first result just above the limit as provisional: nationally, 38 to 40% of those up to 6 ng/L were not confirmed. Where affordable, obtain results down to 2 ng/L; otherwise, sample first where other PFAS listed in Methods were detected, above all among systems: after a non-detect, 4 to 9% then exceeded later, against under 1% without them.

# Methods

## Study design and protocols

Eleven protocols, written between 22 and 25 December 2026, fixed the analyses. Each was committed to version control before we ran the calculations it describes. The whole sequence thus took four days, and the protocols were not registered with an independent service, so only the version history shows their order. Supplementary Table 26 gives dates and commit identifiers, what was known when each was written, and which tests it planned. All planned tests come from the first five: on the national data (protocol 1), on California (2), on France and on nitrate and conductivity (3), on uses in practice (4) and on the federal trigger levels (5). The tests of protocols 4 and 5 are weaker evidence, because other outcomes of the same data were already known. Protocol 6, on treatment, is descriptive. Protocols 7 to 11 were written after all earlier results were known, following internal reviews by a language model; everything in them is exploratory and should not be read as a test. Protocol 11 covers the gain within systems, the federal average, the size of the falls and the time between samples.

## National data

UCMR 5 required all public water systems serving more than 3,300 people, and a representative sample of smaller ones, to test finished water for 29 PFAS and lithium^36^. We used the final data set, released in August 2026, in the file dated 15 October 2026, which holds 1,991,977 results from 10,313 systems collected between January 2023 and June 2026 (Supplementary Table 27 describes all data sets). EPA gives December 2025 as the end of sampling; 472 of 66,445 sampling events, at 413 sites, carry later dates. We kept them: without them, the shares not confirmed, missed and with the same decision changed by at most 0.2 percentage points. The site is the entry point, defined by system, facility and sampling point. History came from UCMR 3, the national programme of 2013 to 2015^45^, and populations served from the federal drinking water information system^46^. The data contain no information on individuals, and no ethical approval was needed.

## First sample, outcomes and exclusions

Samples at each site were ordered by date, because the order of event codes and of first collection dates disagreed at 722 sites. In 150 sampling events some PFAS had been collected on another date; results of different dates were kept apart, and repeated results of one date were averaged. Samples taken fewer than 30 days after the first were discarded, and sites without a remaining later sample were excluded (606 for PFOS and 609 for PFOA). For site $i$ with later results $c_{i1},\dots,c_{im_i}$, set to zero when below the reporting limit $L$, the primary outcome was

$$D_i=\mathbf{1}\left[\frac{1}{m_i}\sum_{j=1}^{m_i}c_{ij}\,\mathbf{1}(c_{ij}\ge L)\ \ge\ 4.05\ \text{ng/L}\right].$$

The value 4.05 ng/L reflects the two significant figures in which the limit is expressed, as in EPA's Data Finder for UCMR 5 (address in the Introduction), which counts averages from 4.05 ng/L as above the limit. The secondary outcome was any later result of at least 12 ng/L. Two decisions agree if both the first result and the later outcome are above the limit, or neither is.

The federal rule also sets a result below the practical quantitation level, 4.0 ng/L for PFOA and PFOS, to zero, but only to calculate the running annual average (40 CFR 141.903(f)(1)(iv)); sampling frequency depends on values as reported (141.902(a)(7)). That average starts with the sample that triggered quarterly sampling, which we left out to keep the outcome independent (with it: Supplementary Table 3).

## Data from other programmes

**California.** We used all results for 13 PFAS in the state's public files from 2019 to November 2026^37^. The primary set was wells whose sampling point name showed no treatment, blending or process position, so that treatment could not explain changes. Intakes, springs and treated sites were analysed separately ('other sites'). Results from the same day were averaged and non-detects set to zero. The first sample was the first with both PFOS and PFOA. Later samples were taken 30 days to 36 months afterwards; because sampling was irregular, they were averaged by calendar quarter and then over quarters, and compared with 4.05 ng/L. For the four-quarter outcome, wells needed results in each of the four calendar quarters after the first sample, and single results below 4.0 ng/L were set to zero.

**Five states.** The source was EPA's compilation of drinking water results from state agencies^38^. We kept states that reported non-detects and had at least 200 repeatedly sampled sites. In the New Jersey records every result without a concentration carries a reporting limit with a "less than" sign, so these were taken as non-detects; 35 Michigan results with neither were left out, as were 2,721 results without a single sampling point and 45 field blanks.

**France.** The files contain regulatory results with reporting limits of usually 1 to 2 ng/L^39^. The site was the upstream installation where one was given and otherwise the distribution network; management units served as systems. Text without a number was left out (33 traces and 75 blanks among single PFAS), but for the sum of 20 PFAS ‘\<SEUIL’ (below threshold) and ‘N.D.’ counted as zero; counting traces as non-detects changed no conclusion. The US limit was applied throughout.

**All three.** Definitions were the same as for California. Non-detects of PFOS or PFOA with a reporting limit above 4 ng/L were left out (1,034 in California, 1,609 in the five states and 2,462 in France); this moved the first sample of 256, 76 and 9 sites, with little effect (Supplementary Table 12). Most first non-detects had a limit of 2 ng/L or less (Supplementary Table 27); a higher or missing limit cannot show that a site was below the trigger. A PFAS that was not measured in the first sample counted as not detected in all rules, tables and models. This concerned four or more of the 13 in 36% of first samples from California and in 97% from the five states, but almost none in France, where 11 of the 13 are measured (Supplementary Table 10). Of the California wells and five-state sites, 57% and 43% belong to systems that are also in UCMR 5; leaving California out of the national data changed no share by a full percentage point.

## Follow-up rules and random baselines

The any-PFAS rule follows up a site if the first sample holds any of 13 PFAS at or above the UCMR 5 reporting limit: PFHxS, PFBS, PFHxA, PFPeA, PFHpA and PFDA (3 ng/L); PFOS, PFOA, PFNA and PFPeS (4 ng/L); PFBA, 6:2 FTS and HFPO-DA (5 ng/L). Lower results do not count, except where the rule is combined with the federal trigger. Two simpler rules follow up a first result above the limit, or any detection of PFOA or PFOS.

The federal trigger was met when PFOA or PFOS was at least 2.0 ng/L, when PFHxS, PFNA or HFPO-DA was at least 5 ng/L, or when the hazard index (HFPO-DA, PFHxS and PFNA divided by 10 ng/L and PFBS by 2,000 ng/L) was at least 0.5. HFPO-DA is not measured in France.

Random follow-up of equal size starts from a set of detections and adds sites drawn at random up to the workload of the rule; its miss rate is the exact expected value. In the planned tests it starts from detections of the compound in question. In the stronger, exploratory baseline of Table 2 it starts from detections of PFOA or PFOS. In the test of other PFAS on top of the federal trigger it starts from the sites that met the trigger. For the gain within systems, each system with $N$ sites without PFOA or PFOS, $F$ of them with another PFAS and $E$ with a later exceedance contributes $FE/N$ exceedances expected at random; a system whose sites are all flagged or all unflagged contributes nothing to this gain.

In Table 2 and Supplementary Table 11, results were used as reported by the laboratories, for the rules and for the outcome, as fixed in the fifth protocol, except for rules at UCMR 5 limits. In its national rows a first detection of either compound counts and a later result was needed for both, so shares can differ slightly from those in which each compound is judged by its own first result. The rows for PFOA or PFOS in both tables and all national rows were added after the fifth protocol. Laboratory costs are visits times EPA’s prices for Method 537.1 in 2022 dollars^25^: $309 per sample, one sample per visit serving both compounds, and $273 for a field blank, which is analysed when PFAS are detected. The lower costs have no blank; the higher ones assume one wherever the first sample held PFAS. Labour, travel, treatment and the first sample, which needs Method 533 for all 13 PFAS, are not priced.

## Weights and equal concentrations

In California and France, sites with detections were sampled again more often. The planned tests were therefore repeated with inverse-probability weights^47^ from a logistic model for being sampled again, given the first result, whether it was a detection, the sum and presence of other PFAS, system size (above or below 10,000 people) and year (capped at their 99th percentile and not re-estimated in the bootstrap; the model then followed up sites up to the summed weight of the rule). For the comparison with the trigger levels, the logistic model was re-estimated in each bootstrap sample and used results as reported: PFOS and PFOA in classes (not detected, below 2, 2 to 4.05, 4.05 to 12 and above 12 ng/L), presence, number and sum of other PFAS, whether all PFAS were measured, system size, year and the time available for later samples. To compare data sets at equal concentrations, shares not confirmed in five bands (4.05 to 5, 5 to 6, 6 to 8, 8 to 12, and 12 ng/L or more) were averaged with the band shares of the national first exceedances.

## Prediction models

Predictors formed seven groups: the first result; the other PFAS in the first sample (12 individual concentrations, number detected, maximum and sum); first results at other sites of the system dated on or before the first sample; context (source water type, system size, season, lithium); the utility questionnaire completed with the first sample; UCMR 3 history; and detection rates by state and three-digit postal area. The rates were computed from training data only, used first samples dated on or before the one being predicted, excluded its system and were shrunk towards broader averages. All splits kept systems whole, because sites of one system are related^48,49^.

We compared nine methods: three fixed rules (first result above the limit, detection of the compound, detection of any PFAS), logistic regression on the first result, logistic regression on all predictors, a random forest^50^, gradient boosting with LightGBM^51^, a censored random-effects model, and boosting informed by that model. Settings were fixed in advance; no test result was used to choose them. Boosting used 300 trees, a learning rate of 0.03, 15 leaves, at least 40 samples per leaf, 80% of the rows and 70% of the predictors per tree, and an L2 penalty of 5. The forest used 300 trees with at least 5 samples per leaf and the square root of the number of predictors at each split. Logistic regression used standardized predictors, with concentrations on a log scale, and an L2 penalty (C = 1). Predictor contributions are SHAP values^52^ for held-out systems, summed within groups before taking absolute values.

The censored random-effects (CRE) model describes the log concentration $z_{ij}$ of sample $j$ at site $i$ as

$$z_{ij}=\mathbf{x}_i^{\top}\boldsymbol\beta+\tau u_i+\sigma\varepsilon_{ij},\qquad u_i,\varepsilon_{ij}\sim N(0,1),$$

with $z_{ij}$ left-censored at $\log L$^53^. The vector $\mathbf{x}_i$ holds an intercept, groundwater source, large system, number and maximum of other PFAS detected, and the maximum first result at other sites of the system. The marginal likelihood, in which a non-detect contributes the probability of a value below $L$, was maximised with 32-point Gauss–Hermite quadrature over $u_i$, analytic gradients and a small ridge penalty (`code/src/cre.py`). Sites with no detections were subsampled to 3,000 and reweighted. The predicted probability of $D_i$ integrates over $u_i$ given the first result only, for the scheduled number of later samples (three, or one in groundwater; 40 CFR 141.40). CRE-informed boosting received the logit of this probability as an extra predictor.

## Evaluation in the national data

The main evaluation used five-fold cross-validation grouped by system and repeated with five seeds fixed in advance. The primary metric was average precision, which suits rare outcomes^54^; we also report the area under the receiver operating characteristic curve, the Brier score and the calibration slope (Supplementary Table 18, Supplementary Fig. 7). Predictions were averaged over seeds before comparison. To compare a rule with a model, the model followed up the same number of sites in order of predicted probability.

Ablations removed one or two predictor groups. Geographic transfer left out each EPA region, and separately each of ten groups of states. The chronological test used sites with all samples taken by 30 June 2024 for training and calibration and those first sampled later for testing; systems in the test set were removed from training. Robustness tests varied the number of training systems, added log-normal error to the concentrations in the first sample and raised the reporting limit at prediction time, for the site and earlier results at other sites of its system but not for location rates.

For treatment, a sample was counted as treated when the utility listed activated carbon or ion exchange, or listed these, nanofiltration, reverse osmosis or biologically active carbon as changes made after testing for PFAS. Sites were grouped by whether this applied to none, all or some of their samples.

For the 12 ng/L trigger we used sites with exactly four samples. For $k=1,\dots,4$ we computed the share of all $k$-sample subsets that met the trigger and summed over sites, which gives the expected number triggered with $k$ samples at random times.

## Risk control

For a score $s$ and threshold $t$, the loss of system $g$ is the share of its later exceedances with $s<t$. Among $n$ calibration systems with at least one later exceedance and mean loss $\hat R(t)$, we chose

$$\hat t=\max\left\{t:\frac{n\,\hat R(t)+1}{n+1}\le\alpha\right\},$$

which bounds the expected loss at $\alpha$ for an exchangeable new system^42^. In each repeat three folds were used for training, one for calibration and one for testing. For left-out states we also used states as the exchangeable units, following work on hierarchical data^55^, with cross-validated scores in place of a separate calibration set; that variant is approximate. For local calibration, thresholds were set on random draws of 10 to 80 local systems with a later exceedance and tested on the rest, 500 times.

## Planned tests in California and France

Three tests were specified for each place, with results censored at the UCMR 5 reporting limits: the any-PFAS rule misses fewer exceedances than random follow-up of equal size; gradient boosting has a higher average precision than logistic regression on the first result; and at the workload of the rule, boosting misses fewer exceedances than the rule. Boosting and logistic regression were trained on national data and applied unchanged. For California, the training data left out that state, and the predictors left out the questionnaire, lithium, UCMR 3 history and location rates, which California lacks. For France, source water, system size and two PFAS that are not measured there were left out as well. The restricted national models used the same predictors, with the folds and seeds of the main evaluation; for France the rule then used only the 11 PFAS measured there. The model for each of the five states was trained without California, that state and source water, which the records do not give.

The planned test for the trigger levels compared following up every other PFAS detection, in addition to the trigger, with adding the same number of sites at random. The table of first result and other PFAS (Supplementary Table 9) has twelve cells fixed in advance, with values (x + 0.5)/(n + 1) from x later exceedances among n national sites; California was left out when the table was tested there.

## Changes in other constituents

We took consecutive PFAS samples from California wells with a mean of at least 4 ng/L, 30 days to 24 months apart and with the compound detected in both, and matched nitrate, conductivity, chloride, sulfate and dissolved solids measured within 14 days of each. The absolute log ratios of the PFAS and of the other constituent were ranked, a linear dependence on the ranks of time between samples and mean concentration was removed, and the residuals were correlated. The four planned tests pair PFOS and PFOA with nitrate and conductivity. The comparison within wells and the test of direction, which shifts the nitrate changes of each well circularly in time, were added after the result was known.

For nitrate as a prompt, we predicted whether consecutive samples of a well fell on different sides of the limit, using logistic regression on the distance of the first result from the limit, its side and the time between samples, with and without the change in nitrate, in five-fold cross-validation by system.

## Variation, reporting limits and number of samples

Variation was estimated in California wells with a mean of at least 4 ng/L from pairs of detected results: for a pair with log ratio $r$, the variance of a single result is $r^2/2$. Values were averaged within wells and then over wells; we also report the median well. Same-day pairs with one or two analysis dates and pairs 1 to 45 days apart were compared within laboratories, without identical same-day results. PFOS and PFOA were paired by sampling time, analysis date, laboratory and method; each pair entered the correlation in both directions, because the order within a day is arbitrary.

The value of low reporting limits was measured by five-fold cross-validation within California, with the same outcome and with predictors either as reported or censored at national limits. Levels below which at most 5%, or above which at least 95%, of wells later exceed the limit were estimated on random halves of the systems and checked on the other half, 100 times. For the number of samples we used sites with at least eight sampled quarters, based decisions on the mean of the last one to four of the first four, and compared them with the mean of the next four.

## Statistics and reproducibility

The unit of analysis was the site, and the independent unit the water system (in France the management unit). Sample sizes were set by the available records.

All tests were two-sided with an alpha level of 0.05. Except for the test of direction, p values and 95% confidence intervals came from 2,000 bootstrap samples of whole systems^56^. The percentile interval was used, and the p value is twice the smaller share of bootstrap differences on either side of zero, with one added to numerator and denominator, so the smallest possible value before adjustment is 0.001. This needs many independent systems; the smallest planned test had 38. The test of direction used 2,000 random shifts. Intervals do not include variation from refitting the models. P values were adjusted by Holm's method^57^ within each planned test, over the two compounds and, where a test covers them, two places or two constituents; comparisons with CRE-informed boosting were adjusted over methods within each compound and outcome. Every planned test, with its sample size, estimate and adjusted p value, is listed in Supplementary Table 28; the comparisons of CRE-informed boosting with the other methods are in Supplementary Table 17.

The main counts for all four data sets were also recalculated from the original files with separate code. The same language model wrote both programs, so this can reveal coding errors but is not an independent check by a person.

## Departures from the protocols

Some analyses are in no protocol, or were added after related results were known, and are exploratory: in the national data, the comparisons at equal workload, with random follow-up, by subgroup and by source water at equal concentrations, and the checks on sample order and limit; elsewhere, the model comparison in the five states, the number of samples outside California, the 12 ng/L trigger in wells, the predictor contributions, the population estimates and the costs. The shares of sites with the same decision were added after the last internal review; they restate counts already saved. The check of sampling dates was added last.

Two errors in the national data were corrected and all national analyses repeated with the same seeds. The 150 events with several collection dates had been treated as single samples, which let some later results into the first sample. The number of later samples actually taken had been a predictor, and location rates had used first samples of any date; neither is known at the first sample. Our proposed model had been slightly worse than plain boosting for PFOS and was then level with it. Values before and after these and smaller corrections are in Supplementary Table 29, which also gives results named in the protocols that earlier versions of this paper had left out, among them season and trend in California wells.

## Use of a large language model

Claude (Anthropic), a large language model, was used in all steps of this work. It searched and summarised the literature, proposed the study design, drafted the protocols, wrote and ran all code, including the separate recalculation, and made the tables and figures. It interpreted the results, proposed and made the corrections, wrote the internal reviews that led to protocols 7 to 11 and the replies to them, and drafted the manuscript, the Supplementary Information and the cover letter. It is not an author.

[Authors to add: model versions and dates of use. Authors to complete truthfully, by initials: who checked which parts of the design, protocols, code, results, references and text, how, and what they decided or changed; and whether all authors take full responsibility for the work. See the verification record.]

# Data availability

UCMR 5 and UCMR 3 occurrence data are available from the US EPA at https://www.epa.gov/dwucmr. California results are available from the State Water Resources Control Board and the compiled state results from EPA's PFAS Analytic Tools. French results are on data.gouv.fr; addresses are in refs. 37–39. EPA, California and France replace their files from time to time; sizes, SHA-256 checksums and download dates of the files we used are listed in `code/data/input_files.csv`. The processed tables, source data for all figures and complete results are available at [repository, persistent link and licence to be added by the authors after deposit, if possible with the exact input files].

# Code availability

Code, tests and the eleven protocols with their version history are available at [persistent link and licence to be added by the authors after deposit]. The command `python run_all.py --mode full` regenerates every result, figure and table in about half an hour with three processes on four CPU cores, without a GPU; one boosting model trains in about a second. No trained models are deposited.

# Acknowledgements

[To be completed by the authors: "This study received no funding." Or: "This study was funded by [funder, grant number]. The funder played no role in study design, data collection, analysis and interpretation of data, or the writing of this manuscript.", if true.]

# Author contributions

[Initials of each author and their contributions.]

# Competing interests

[To be confirmed by every author: "All authors declare no financial or non-financial competing interests."]

# References

1\. Smalling, K. L. et al. Per- and polyfluoroalkyl substances (PFAS) in United States tapwater: Comparison of underserved private-well and public-supply exposures and associated health implications. *Environ. Int.* **178**, 108033 (2023). https://doi.org/10.1016/j.envint.2023.108033.

2\. Wee, S. Y. & Aris, A. Z. Revisiting the “forever chemicals”, PFOA and PFOS exposure in drinking water. *npj Clean Water* **6**, 57 (2023). https://doi.org/10.1038/s41545-023-00274-6.

3\. Hu, X. C. et al. Detection of Poly- and Perfluoroalkyl Substances (PFASs) in U.S. Drinking Water Linked to Industrial Sites, Military Fire Training Areas, and Wastewater Treatment Plants. *Environ. Sci. Technol. Lett.* **3**, 344–350 (2016). https://doi.org/10.1021/acs.estlett.6b00260.

4\. Liddie, J. M., Schaider, L. A. & Sunderland, E. M. Sociodemographic Factors Are Associated with the Abundance of PFAS Sources and Detection in U.S. Community Water Systems. *Environ. Sci. Technol.* **57**, 7902–7912 (2023). https://doi.org/10.1021/acs.est.2c07255.

5\. Maruzzo, A. J., Hernandez, A. B., Swartz, C. H., Liddie, J. M. & Schaider, L. A. Socioeconomic Disparities in Exposures to PFAS and Other Unregulated Industrial Drinking Water Contaminants in US Public Water Systems. *Environ. Health Perspect.* **133**, 017002 (2025). https://doi.org/10.1289/ehp14721.

6\. National Academies of Sciences, Engineering, and Medicine. *Guidance on PFAS Exposure, Testing, and Clinical Follow-Up* (National Academies Press, 2022). https://doi.org/10.17226/26156.

7\. US Environmental Protection Agency. PFAS National Primary Drinking Water Regulation. *Fed. Regist.* **89**, 32532–32757 (2024). https://www.federalregister.gov/documents/2024/04/26/2024-07773/pfas-national-primary-drinking-water-regulation.

8\. European Parliament and Council. Directive (EU) 2020/2184 on the quality of water intended for human consumption. *Off. J. Eur. Union* **L 435**, 1–62 (2020). https://eur-lex.europa.eu/eli/dir/2020/2184/oj.

9\. Barnett, A. G., van der Pols, J. C. & Dobson, A. J. Regression to the mean: what it is and how to deal with it. *Int. J. Epidemiol.* **34**, 215–220 (2005). https://doi.org/10.1093/ije/dyh299.

10\. Rizak, S. N. & Hrudey, S. E. Misinterpretation of Drinking Water Quality Monitoring Data with Implications for Risk Management. *Environ. Sci. Technol.* **40**, 5244–5250 (2006). https://doi.org/10.1021/es0520417.

11\. Mailloux, B. J. et al. Recommended Sampling Intervals for Arsenic in Private Wells. *Groundwater* **59**, 80–89 (2021). https://doi.org/10.1111/gwat.13020.

12\. Ayotte, J. D. et al. Factors affecting temporal variability of arsenic in groundwater used for drinking water supply in the United States. *Sci. Total Environ.* **505**, 1370–1379 (2015). https://doi.org/10.1016/j.scitotenv.2014.02.057.

13\. Schwetschenau, S. E., Small, M. J. & Vanbriesen, J. M. Using Compliance Data to Understand Uncertainty in Drinking Water Lead Levels in Southwestern Pennsylvania. *Environ. Sci. Technol.* **54**, 8857–8867 (2020). https://doi.org/10.1021/acs.est.9b07303.

14\. Bradley, P. M. et al. Tapwater exposures, residential risk, and mitigation in a PFAS-impacted-groundwater community. *Environ. Sci. Process. Impacts* **27**, 1368–1388 (2025). https://doi.org/10.1039/d5em00005j.

15\. Hu, X. C., Ge, B., Ruyle, B. J., Sun, J. & Sunderland, E. M. A Statistical Approach for Identifying Private Wells Susceptible to Perfluoroalkyl Substances (PFAS) Contamination. *Environ. Sci. Technol. Lett.* **8**, 596–602 (2021). https://doi.org/10.1021/acs.estlett.1c00264.

16\. Hall, S. M. et al. PFAS levels in paired drinking water and serum samples collected from an exposed community in Central North Carolina. *Sci. Total Environ.* **895**, 165091 (2023). https://doi.org/10.1016/j.scitotenv.2023.165091.

17\. Kosiarski, K. et al. Geospatial and socioeconomic factors of PFAS contamination in private drinking water wells: Insights for monitoring and management. *J. Environ. Manage.* **388**, 125863 (2025). https://doi.org/10.1016/j.jenvman.2025.125863.

18\. Weber, N. et al. How reliable are estimates of trace contaminants in rivers based on monthly grab samples? *Environ. Sci. Eur.* **38**, 37 (2026). https://doi.org/10.1186/s12302-025-01314-3.

19\. Steele, M., Griffith, C. & Duran, C. Monthly Variations in Perfluorinated Compound Concentrations in Groundwater. *Toxics* **6**, 56 (2018). https://doi.org/10.3390/toxics6030056.

20\. Tokranov, A. K. et al. Predictions of groundwater PFAS occurrence at drinking water supply depths in the United States. *Science* **386**, 748–755 (2024). https://doi.org/10.1126/science.ado6638.

21\. McMahon, P. B. et al. Perfluoroalkyl and Polyfluoroalkyl Substances in Groundwater Used as a Source of Drinking Water in the Eastern United States. *Environ. Sci. Technol.* **56**, 2279–2288 (2022). https://doi.org/10.1021/acs.est.1c04795.

22\. Barton, K. E. et al. A data-driven approach to identifying PFAS water sampling priorities in Colorado, United States. *J. Expo. Sci. Environ. Epidemiol.* **35**, 414–424 (2025). https://doi.org/10.1038/s41370-024-00705-7.

23\. Cadwallader, A. et al. A Bayesian hierarchical model for estimating national PFAS drinking water occurrence. *AWWA Water Sci.* **4**, e1284 (2022). https://doi.org/10.1002/aws2.1284.

24\. US Environmental Protection Agency. *Per- and Polyfluoroalkyl Substances (PFAS) Occurrence and Contaminant Background Support Document for the Final PFAS National Primary Drinking Water Regulation*. EPA 815-R-24-013 (2024). https://www.epa.gov/system/files/documents/2024-04/updated-technical-support-document-on-pfas-occurrence_final508.pdf.

25\. US Environmental Protection Agency. *Economic Analysis for the Final Per- and Polyfluoroalkyl Substances National Primary Drinking Water Regulation*. EPA-815-R-24-001 (2024). https://www.epa.gov/system/files/documents/2024-04/pfas-npdwr_final-rule_ea.pdf.

26\. Beutel-DePrano, I., Song, M. & Liu, H. Occurrence of PFAS chemicals in public drinking water systems in the United States: a comprehensive analysis of near-complete EPA UCMR5 database. *Environ. Sci. Water Res. Technol.* **12**, 3407–3412 (2026). https://doi.org/10.1039/d6ew00586a.

27\. Lin, H.-Y. When Nondetects Decide the Verdict: Left-Censored Data Handling and Compliance Decision Errors under Extreme Censoring. Preprint at https://doi.org/10.26434/chemrxiv.15012734/v1 (2026).

28\. Kharel, G., Kirilenko, A. P., Harvey, O. R. & Zou, C. B. Censoring-aware models quantify systematic underestimation of PFAS occurrence in US drinking-water monitoring. *Cell Rep. Sustain.* **3**, 100893 (2026). https://doi.org/10.1016/j.crsus.2026.100893.

29\. Ghassemi, S. A. & Hajizadegan, S. Hidden eligibility below a public reporting limit: PFOA/PFOS triennial monitoring and the censored UCMR 5 record (code and data). *Zenodo* https://doi.org/10.5281/zenodo.25014674 (2026).

30\. Yang, H. et al. PFAS Occurrence and Mixture Composition in U.S. Public Water Systems. *Toxics* **14**, 1126 (2026). https://doi.org/10.3390/toxics14121126.

31\. Singer, L., Sankary, N. & Pagilla, K. Monitoring limitations and challenges in implementation of drinking water PFAS standards in US public water systems. *Environ. Monit. Assess.* **198**, 871 (2026). https://doi.org/10.1007/s10661-026-15715-1.

32\. Jogiya, D. Analysis plan: purchased water, how sure a flag is, and agreement with state data (EPA UCMR 5 PFAS results). *Open Science Framework* https://doi.org/10.17605/osf.io/3kx7q (2026).

33\. Mashhout, H. O. Data and code for Similar counts, different sites: paired evaluation of PFAS monitoring designs across UCMR 3 and UCMR 5. Version 4.0.0. *Zenodo* https://doi.org/10.5281/zenodo.25413180 (2026).

34\. Jiang, S., Yang, Y., Zhang, K., Mao, Y. & Cheng, X. Operational evidence standards for machine learning in wastewater treatment. *npj Clean Water* **9**, 55 (2026). https://doi.org/10.1038/s41545-026-00610-6.

35\. Newton, T. J. AquaContam: machine-learning models of drinking-water contamination learn who is monitored as much as where contamination occurs. Preprint at https://doi.org/10.31223/x51v3g (2026).

36\. US Environmental Protection Agency. Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) occurrence data, final data set, released August 2026 (2026). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.

37\. California State Water Resources Control Board, Division of Drinking Water. Laboratory results for public water systems, 2019 to November 2026 (2026). https://www.waterboards.ca.gov/drinking_water/certlic/drinkingwater/EDTlibrary.html.

38\. US Environmental Protection Agency. PFAS Analytic Tools: drinking water (state) data (2026). https://awsedap.epa.gov/public/extensions/PFAS_Tools/PFAS_Tools.html; metadata of January 2026 at https://echo.epa.gov/system/files/PFAS_Analytic_Tools_Metadata_2026-01-15.pdf.

39\. Ministère chargé de la Santé, France. Résultats du contrôle sanitaire de l’eau distribuée commune par commune, 2021 to 2026 (2026). https://www.data.gouv.fr/datasets/resultats-du-controle-sanitaire-de-leau-distribuee-commune-par-commune.

40\. US Environmental Protection Agency. Rescission of Regulatory Determinations and Removal of Related Provisions for Four PFAS Substances (PFHxS, PFNA, HFPO-DA (GenX), and the Mixture of These Three PFAS Plus PFBS). *Fed. Regist.* **91**, 29413–29425 (2026). https://www.federalregister.gov/documents/2026/05/20/2026-10085/rescission-of-regulatory-determinations-and-removal-of-related-provisions-for-four-pfas-substances.

41\. US Environmental Protection Agency. Extending the Compliance Deadline for the PFOA and PFOS Maximum Contaminant Levels. *Fed. Regist.* **91**, 29425–29448 (2026). https://www.federalregister.gov/documents/2026/05/20/2026-10086/extending-the-compliance-deadline-for-the-pfoa-and-pfos-maximum-contaminant-levels.

42\. Angelopoulos, A. N., Bates, S., Fisch, A., Lei, L. & Schuster, T. Conformal risk control. In *International Conference on Learning Representations 2024* 55198–55218 (2024). https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html.

43\. Bexfield, L. M. & Jurgens, B. C. Effects of Seasonal Operation on the Quality of Water Produced by Public-Supply Wells. *Groundwater* **52** (S1), 10–24 (2014). https://doi.org/10.1111/gwat.12174.

44\. Dong, J., Tsai, G. & Olivares, C. I. Prediction of 35 Target Per- and Polyfluoroalkyl Substances (PFASs) in California Groundwater Using Multilabel Semisupervised Machine Learning. *ACS ES&T Water* **4**, 969–981 (2024). https://doi.org/10.1021/acsestwater.3c00134.

45\. US Environmental Protection Agency. Third Unregulated Contaminant Monitoring Rule (UCMR 3) occurrence data (2017). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.

46\. US Environmental Protection Agency. Safe Drinking Water Information System, public water system inventory, third quarter 2026 (2026). https://echo.epa.gov/tools/data-downloads.

47\. Seaman, S. R. & White, I. R. Review of inverse probability weighting for dealing with missing data. *Stat. Methods Med. Res.* **22**, 278–295 (2013). https://doi.org/10.1177/0962280210395740.

48\. Roberts, D. R. et al. Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography* **40**, 913–929 (2017). https://doi.org/10.1111/ecog.02881.

49\. Kapoor, S. & Narayanan, A. Leakage and the reproducibility crisis in machine-learning-based science. *Patterns* **4**, 100804 (2023). https://doi.org/10.1016/j.patter.2023.100804.

50\. Breiman, L. Random Forests. *Mach. Learn.* **45**, 5–32 (2001). https://doi.org/10.1023/A:1010933404324.

51\. Ke, G. et al. LightGBM: a highly efficient gradient boosting decision tree. *Adv. Neural Inf. Process. Syst.* **30** (2017). https://papers.nips.cc/paper/6907-lightgbm-a-highly-efficient-gradient-boosting-decision-tree.

52\. Lundberg, S. M. et al. From local explanations to global understanding with explainable AI for trees. *Nat. Mach. Intell.* **2**, 56–67 (2020). https://doi.org/10.1038/s42256-019-0138-9.

53\. Helsel, D. R. Less than obvious - statistical treatment of data below the detection limit. *Environ. Sci. Technol.* **24**, 1766–1774 (1990). https://doi.org/10.1021/es00082a001.

54\. Saito, T. & Rehmsmeier, M. The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets. *PLoS ONE* **10**, e0118432 (2015). https://doi.org/10.1371/journal.pone.0118432.

55\. Dunn, R., Wasserman, L. & Ramdas, A. Distribution-Free Prediction Sets for Two-Layer Hierarchical Models. *J. Am. Stat. Assoc.* **118**, 2491–2502 (2023). https://doi.org/10.1080/01621459.2022.2060112.

56\. Cameron, A. C., Gelbach, J. B. & Miller, D. L. Bootstrap-Based Improvements for Inference with Clustered Errors. *Rev. Econ. Stat.* **90**, 414–427 (2008). https://doi.org/10.1162/rest.90.3.414.

57\. Holm, S. A simple sequentially rejective multiple test procedure. *Scand. J. Stat.* **6**, 65–70 (1979).
