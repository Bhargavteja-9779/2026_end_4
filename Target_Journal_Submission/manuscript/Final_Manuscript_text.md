# First PFAS samples are uncertain guides to later drinking water exceedances {.title}

[Author One]^1^, [Author Two]^1^

^1^ [Department, Institution, City, Country]

Corresponding author: [name, e-mail]

# Abstract

Utilities often judge per- and polyfluoroalkyl substances (PFAS) from few samples. In 26,098 US entry points, 22% (PFOS) and 25% (PFOA) of first results above 4 ng/L were contradicted by later samples (usually one), and 20% and 22% of later exceedances were missed. In California wells, with higher first exceedances, shares were 9–10% and 6–11% over four quarters. With results reported only to 4 ng/L, following up any PFAS detection instead of exceedances cut misses from 16% to 9–10% but doubled the workload; equal-sized random follow-up left 13–14%. Preplanned Californian and French tests favoured the rule over a weaker random baseline. Where California laboratories reported lower, federal 2 ng/L trigger levels missed fewer; gains from other PFAS remain unresolved. Machine learning’s small advantage did not transfer. In California, larger PFAS changes accompanied larger nitrate changes (rank correlation 0.27–0.29), consistent with changing water. First results are provisional; low reporting limits matter.

# Introduction

Per- and polyfluoroalkyl substances (PFAS) are found in drinking water across the United States and elsewhere^1,2^. Occurrence is linked to industrial sites, military fire-training areas and wastewater plants^3,4^, and exposure is unevenly distributed^4,5^. Human exposure to these compounds is associated with several health outcomes^6^. In 2024 the US Environmental Protection Agency (EPA) set maximum contaminant levels (MCLs) of 4.0 ng/L for perfluorooctanoic acid (PFOA) and perfluorooctane sulfonic acid (PFOS)^7^. Compliance rests on a running annual average at each entry point to the distribution system. Before that average exists, utilities and regulators decide from a handful of samples. Initial monitoring takes two samples in groundwater systems serving 10,000 people or fewer and four in most others, whatever the first one shows^7^. From April 2027, a sampling point must then be sampled quarterly if any regulated PFAS reached a trigger level, which is 2.0 ng/L for PFOA and PFOS. States may accept earlier results reported only down to the MCL as initial monitoring, but monitoring may start at one sample in three years only where all samples were below the trigger levels^7^. A result of ‘less than 4 ng/L’ does not show that, so such a point starts with quarterly sampling. The rule leaves open where to sample first or sooner, and where to pay first for a lower reporting limit.

Decisions made from so few samples can be wrong in two ways. A high first result can fall back below the limit, as expected from regression to the mean^8^, and a low one can precede an exceedance. In one survey, most environmental professionals placed far too much confidence in a hypothetical positive result^9^. The closest precedent concerns arsenic. From repeat samples of about 8,800 wells, one study estimated the chance of later exceeding a limit given the current concentration, recommended yearly tests above half the limit, and concluded that one result below the limit is not enough^10^. Another related changes in arsenic to redox conditions and major ions, and possibly to water levels and pumping^11^. For lead, compliance data have shown how uncertain a system's status can be^12^.

For PFAS the evidence is mixed. Variation over time was limited at the few locations revisited in a national tap-water survey^1^, in a community supplied by a contaminated aquifer^13^ and in 790 private wells in New Hampshire, where the mean coefficient of variation was below 25%^14^. Concentrations did change between sampling times in a North Carolina community, whose authors warned that infrequent sampling may miss contamination^15^, and in 13 wells in Pennsylvania^16^. Monthly grab samples failed to represent PFAS in two rivers^17^. At a contaminated military site, three wells exceeded the advisory level in only one or two of eight monthly samples, although the authors judged monthly sampling of little use^18^.

National and state studies predict or explain where PFAS occur^19–22^. EPA's hierarchical Bayesian model of national occurrence pools variation between entry points and over time, and EPA's simulations treat entry-point concentrations as constant^23–25^. EPA also publishes location averages beside the single results of the Fifth Unregulated Contaminant Monitoring Rule (UCMR 5)^26^. Recent work on these data examines how non-detects are handled^27,28^, eligibility for reduced monitoring under censored reporting^29^, and pairs of PFAS: finding one or both raises the chance of finding both in the next sample, but exceedances were not examined^30^. A registered plan will ask how certain each UCMR 5 flag is^31^, and a recent assessment concluded that many exceedances remain undetected because of low sample quality and infrequent sampling^32^. One data deposit overlaps directly with our first question: the first of four rounds missed 36% (PFOS) and 43% (PFOA) of the points that reached 4 ng/L in any round, and the first of two rounds in groundwater missed 17% of each^33^. The deposit counts the first round within the outcome, and does not separate first exceedances that were contradicted.

To our knowledge, and as far as the public records of unpublished work show, no study has measured nationally how often a first PFAS result above the limit is contradicted, counted missed exceedances from later samples alone, or tested follow-up rules against equal random effort in other programmes. The arsenic study considered only changes from below to above a limit and checked its rule on part of the data used to derive it.

Models for water quality are rarely tested where they would be used. A review of studies on artificial intelligence in water regulation found that only 18% addressed assurance, such as explainability or trustworthiness^34^, and a review of machine learning in water treatment, which asks for validation on future or external data, found it in only 18% of 423 studies^35^. A recent preprint found that models of US drinking water contamination lost skill in regions left out of training^36^.

In May 2026 EPA proposed a two-year exemption from the PFOA and PFOS deadline, with interim control measures for systems that have results at or above 12 ng/L^37^. A trigger that responds to any single high result may depend on how many samples a system happens to take.

Here we use the repeat samples in UCMR 5^38^ and three separate sets of monitoring data, from California, five other states and France^39–41^, to answer five questions. How often does the first sample disagree with later ones? Which follow-up rule finds the exceedances it misses, and how much does that depend on the reporting limit? Do the findings hold in data from other programmes? Why do results change, and would more samples or a model help? How strongly does a single-result trigger depend on sampling frequency? The national, California and French tests each followed a protocol written in advance.

# Results

## First samples often disagree with later ones

UCMR 5 contained 26,098 entry points in 10,228 systems with a PFOS result and at least one later sample taken 30 days or more afterwards. The first sample is called the index sample. The outcome is whether the mean of the later samples exceeds 4.0 ng/L, with non-detects counted as zero as in the federal rule (Fig. 1a).

For PFOS, 1,678 entry points were above the MCL in the index sample. In 22% of these (95% confidence interval (CI) 20 to 25%) the next sample or samples contradicted the first: their mean did not exceed the limit. We call these 'not confirmed'. For PFOA the share was 25% (22 to 28%) of 1,596. In the other direction, the index sample missed 20% (18 to 22%) of the 1,625 later PFOS exceedances and 22% (19 to 24%) of the 1,532 PFOA exceedances. In 217 of the 1,229 systems with a later exceedance, the first samples had missed it everywhere (Supplementary Fig. 1). These systems serve 9.2 of 58 million people, although an affected entry point may supply only part of a system.

Most entry points (74%) had only one later sample. For these, 'not confirmed' means that two samples disagreed, not that the first was wrong. The rate depended on where and how the outcome was measured (Table 1). Where three or more later samples were available, mostly in surface water, 38% and 34% of first PFOS and PFOA exceedances were not confirmed (Supplementary Table 1). The closest match to a compliance average was the California wells sampled in each of the next four quarters. There 9% and 10% of first exceedances were not confirmed and 6% and 11% of later ones were missed. All California wells gave similar shares (Supplementary Table 2), so the yearly average does not explain the lower error. Higher concentrations partly do: 52% of first PFOS exceedances in California reached 12 ng/L, against 23% nationally (33% and 14% for PFOA). At the national mix of concentrations (exploratory), 18% and 23% would not have been confirmed, still less than nationally for PFOS (−4.6 points, 95% CI −8.6 to −0.6) but not clearly for PFOA (−1.6, −5.9 to 2.8).

**Table 1. Contradicted and missed exceedances by outcome and data set.** Not confirmed: share of first results above 4.0 ng/L not followed by a later mean above it. Missed: share of later exceedances that the first result did not show. Values in brackets are 95% confidence intervals from resampling whole systems. The last row starts from the latest of four quarters, not the first sample. Results at UCMR 5 reporting limits, except in the last two rows, which use results as reported. Points are those for PFOS; numbers for PFOA differ slightly. State and French shares are unweighted and probably understate misses.

| Data and outcome | Points | PFOS not confirmed (%) | PFOS missed (%) | PFOA not confirmed (%) | PFOA missed (%) |
|----------------------------------|-----------|---------------|------------|---------------|------------|
| National, all entry points | 26,098 | 22 (20–25) | 20 (18–22) | 25 (22–28) | 22 (19–24) |
| National, one later sample | 19,297 | 18 (15–20) | 20 (18–23) | 22 (19–25) | 22 (19–25) |
| National, three or more later samples | 6,390 | 38 (32–43) | 18 (14–23) | 34 (29–39) | 19 (15–24) |
| Five states, all later samples | 4,786 | 22 (18–26) | 9 (7–12) | 17 (15–20) | 9 (7–11) |
| France, all later samples | 6,005 | 33 (28–38) | 31 (27–37) | 30 (24–37) | 22 (16–28) |
| California wells, all later samples | 6,252 | 11 (8–14) | 10 (8–13) | 17 (14–21) | 13 (10–16) |
| California wells, each of the next four quarters | 778 | 9 (5–13) | 6 (4–9) | 10 (6–15) | 11 (7–16) |
| California wells, latest of four quarters against the next four | 1,614 | 5 (3–7) | 6 (4–9) | 6 (4–9) | 9 (6–12) |

Disagreement was greatest near the limit (Fig. 1b). Index results above 4 and up to 6 ng/L were followed by an exceedance in 60% of cases for PFOS and 62% for PFOA. Even above 12 ng/L, 7% and 13% were not confirmed. After a non-detect only 1.2% exceeded later, but non-detects are so common that they preceded 294 PFOS and 304 PFOA exceedances. Among unconfirmed exceedances with two or more later samples, 36% (95% CI 28 to 43%) for PFOS and 27% (20 to 35%) for PFOA had no later reportable result.

Source water mattered. In surface water, 35% and 34% of first exceedances were not confirmed, against 17% and 22% in groundwater (Supplementary Tables 3 and 4). With one later sample and the same index concentrations, the difference shrank to 7.2 percentage points for PFOS (95% CI 3.2 to 11.1) and 1.6 for PFOA (−2.8 to 5.9). Treatment did not explain the disagreement. Where the utility never reported treatment that removes PFAS, 21% (95% CI 19 to 23%) and 23% (20 to 25%) were not confirmed, close to the shares for all entry points (Supplementary Table 5). The pattern also persisted whichever of four samples came first (34–39% and 34–43% not confirmed) and when the limit was moved to 5, 6, 8 or 12 ng/L (20–28% and 25–36%).

![**Fig. 1 Index samples and later outcomes.** a) Decision tested. Only information dated on or before the index sample is used to clear an entry point or to follow it up; the outcome comes from later samples alone. b) Share of entry points whose later mean exceeded 4.0 ng/L, by index concentration, with 95% confidence intervals from resampling whole systems. Not detected means below the reporting limit of 4 ng/L; 4.0 includes results below 4.05 ng/L.](../figures/Figure_1.png){width=6.5in}

## Other PFAS help when reporting limits are high, and low limits help more

We first compared rules for results that stop at about 4 ng/L, as in UCMR 5 (Table 2, Fig. 2). Following up PFOA or PFOS above the limit covered 9% of entry points and missed 16% of later exceedances of each compound. Following up *any* PFAS detection cut misses to 10% (95% CI 8 to 12%) and 9% (7 to 10%), but doubled the workload to 18%. Part of that gain comes from more sampling alone: PFOA or PFOS detected, plus random points up to the same workload, would have missed 14% and 13%. The other PFAS thus account for 3.7 (95% CI 2.8 to 4.7) and 4.3 (3.3 to 5.5) percentage points. In this exploratory comparison the gain was 0.7 to 8.6 points in California, France and five other states, with every interval excluding zero (Supplementary Table 6). In the five states, the intervals for single compounds included zero among points with eight PFAS measured.

The tests fixed in advance, reported in the next section, used a weaker baseline: detection of the compound in question alone, plus random points. Against it the national gain was 6.0 (95% CI 4.8 to 7.2) and 8.4 (7.0 to 9.9) points, and it was present in every subgroup examined (Supplementary Table 7). The chance of an exceedance after a non-detect was 0.8% and 0.6% when nothing else was found, and 5% and 9% when three or more other PFAS were (Supplementary Table 8).

Compared with acting on exceedances (2,273 entry points), the any-PFAS rule added 2,533 visits and flagged 180 further entry points that later exceeded the limit: one for every 14 visits (95% CI 12 to 16), against one for every 58 chosen at random. At EPA’s laboratory cost of $309 per sample^25^ and one sample per visit, this is about $4,300 instead of $17,800 per entry point flagged that later exceeded. That is a best case, because one sample is often contradicted.

The federal trigger levels are a stronger competitor. UCMR 5 cannot test them, because its reporting limit for PFOA and PFOS is twice the trigger level, so we compared the rules where laboratories report lower. They did not always measure every PFAS, and those not measured counted as not detected: four or more of the 13 in 36% of first samples from California and in 97% from the five states (Supplementary Table 9). In California wells the federal trigger missed 3.3% of later PFOS and 2.9% of PFOA exceedances, against 7.4% and 5.1% for the any-PFAS rule at UCMR 5 limits. The differences were 4.1 (95% CI 2.6 to 5.7) and 2.2 (0.8 to 3.6) percentage points at almost the same workload; in the 3,968 wells with all 13 PFAS measured, the interval for PFOA reached zero (Supplementary Table 10). In the five states the trigger also missed fewer, at a higher workload; 13 of 39 exceedances that it missed followed a non-detect with a limit above 2 ng/L or not stated. In France the differences pointed the same way but were not clear. Weighted for resampling, the trigger missed more, 4.6% and 3.8% in California and 19.3% and 14.3% in France; its advantage over the any-PFAS rule held in California but not in France.

Following up every other PFAS detection in addition to the trigger did not pass its planned test. Against the same number of random points, misses changed by −0.1 (95% CI −0.6 to 0.2) and −0.4 (−1.0 to 0.1) points in California (adjusted p = 0.76 and 0.41) and by −2.1 (−3.9 to −0.4) and −0.8 (−2.6 to 0.9) points in France (adjusted p = 0.06 and 0.76). Descriptive and exploratory results leave the question unresolved in both places (Supplementary Table 10). For either compound, misses changed by −2.1 points in France (−3.9 to −0.5; one exceedance found per 49 extra points), but with weights the interval included zero (−2.7, −6.6 to 0.3). In California they changed by −0.3 (−0.8 to 0.1; one per 62), and by −0.96 (−2.06 to −0.01) in wells with all 13 PFAS measured, but weights again made the interval include zero. Ignoring four of these PFAS gave the same change, so the choice of wells, not the missing PFAS, explains it. EPA has proposed to remove the trigger levels for all PFAS except PFOA and PFOS^42^. With those two triggers alone, misses of either compound rose by at most 0.3 percentage points in any of the three data sets.

Low values carry the information (Fig. 2c). California wells first reported between 3 and 4 ng/L later exceeded the limit in 32% (PFOS) and 36% (PFOA) of cases, compared with less than 1% of wells with no detection. When a model chose a fifth of wells for follow-up, these values cut misses from 9.7% to 5.4% (PFOS) and from 7.5% to 3.9% (PFOA); with a tenth of wells it made no difference. No concentration gave a safe lower cut-off. A level below which at most 5% of wells later exceed the limit could be set in only 44% (PFOS) and 61% (PFOA) of random halves of the systems, and in the other halves 9% and 8% exceeded it. High results were more dependable: from 5.25 ng/L (PFOS) and 5.75 ng/L (PFOA) upwards, 95% exceeded the limit later.

**Table 2. Follow-up rules and the reporting limit they need.** Share of points followed up and of later exceedances missed, with 95% confidence intervals from resampling whole systems. Outcomes use results as reported by the laboratories; for rules that need 3 ng/L or more, results below UCMR 5 limits were treated as not detected. Random points: expected value when points are added at random up to the workload of the next row. A PFAS that was not measured counts as not detected. Four or more of the 13 were missing from 36% of first samples in California and 97% in the five states, and two in France (Supplementary Table 9). State and French shares are unweighted (weighted: Supplementary Table 10).

| Data | Followed up when | Reporting limit needed (ng/L) | Followed up (%) | PFOS exceedances missed (%) | PFOA exceedances missed (%) |
|------------------|----------------------------------|---------------|--------------|------------------|------------------|
| National | PFOA or PFOS above 4.0 ng/L | 4 | 9 | 16.3 (14.3–18.4) | 15.7 (13.6–17.8) |
| National | PFOA or PFOS detected | 4 | 9 | 15.1 (13.1–17.1) | 14.6 (12.5–16.5) |
| National | The same, plus random points | 4 | 18 | 13.6 (11.8–15.3) | 13.0 (11.2–14.8) |
| National | Any PFAS detected | 3–5 | 18 | 9.9 (8.3–11.5) | 8.7 (7.3–10.3) |
| California wells | PFOA or PFOS detected | 4 | 17 | 10.1 (7.6–12.9) | 9.3 (6.9–11.9) |
| California wells | The same, plus random points | 4 | 24 | 9.2 (7.0–11.8) | 8.5 (6.3–10.9) |
| California wells | Any PFAS detected | 3–5 | 24 | 7.4 (5.3–9.9) | 5.1 (3.4–6.9) |
| California wells | Federal trigger levels | 2 | 25 | 3.3 (2.0–5.0) | 2.9 (1.7–4.3) |
| California wells | Federal trigger or any PFAS detected | 2 or lower | 32 | 2.9 (1.7–4.5) | 2.3 (1.2–3.5) |
| France | PFOA or PFOS detected | 4 | 9 | 24.1 (19.3–29.1) | 13.1 (7.9–18.8) |
| France | The same, plus random points | 4 | 17 | 21.9 (17.6–26.5) | 12.0 (7.2–17.2) |
| France | Any PFAS detected | 3–5 | 17 | 13.3 (9.8–16.8) | 9.4 (5.1–14.2) |
| France | Federal trigger levels | 2 | 16 | 11.3 (8.2–14.4) | 7.0 (3.5–11.3) |
| France | Federal trigger or any PFAS detected | 2 or lower | 34 | 6.8 (4.4–9.4) | 4.7 (1.7–8.5) |
| Five states | PFOA or PFOS detected | 4 | 29 | 6.5 (4.8–8.5) | 8.5 (6.8–10.4) |
| Five states | The same, plus random points | 4 | 34 | 6.1 (4.5–8.0) | 8.0 (6.4–9.8) |
| Five states | Any PFAS detected | 3–5 | 34 | 5.3 (3.8–7.0) | 7.3 (5.8–9.0) |
| Five states | Federal trigger levels | 2 | 42 | 2.6 (1.6–3.9) | 2.2 (1.2–3.4) |
| Five states | Federal trigger or any PFAS detected | 2 or lower | 53 | 2.2 (1.2–3.3) | 1.6 (0.8–2.6) |

![**Fig. 2 Follow-up rules and low results.** a, b) Share of later exceedances missed against share of entry points followed up in the national data. Symbols are fixed rules; the cross is the expected result of random additions to detections of PFOA or PFOS. Curves are models ranked by predicted probability. c) Share of California wells whose later mean exceeded 4.0 ng/L, by first result at the reporting limits used in the state. ND, not detected. Bars are 95% confidence intervals from resampling whole systems.](../figures/Figure_2.png){width=6.5in}

## The rule holds in other monitoring programmes

For California and France, the comparison of the any-PFAS rule with random follow-up was fixed in advance, with results censored at the national reporting limits (Fig. 3a, Supplementary Tables 11 and 12). In the 6,252 untreated California wells, in 2,079 systems, the rule passed its test: it missed 6.0% of later PFOS exceedances and 4.6% of PFOA exceedances, against 8.5% and 10.6% for random follow-up of the same size. The differences were −2.4 percentage points (95% CI −3.7 to −1.4) and −5.9 (−7.9 to −4.1; adjusted p = 0.002 for both), smaller than in the national data. Wells were sampled again in 85% of cases after a detection of PFOS and in 62% when nothing was detected. Weighting for this kept the advantage but raised the misses, to 8.5% and 6.0% for the rule and 11.1% and 12.2% for random follow-up.

The French data^41^ describe distributed water, with 6,005 sampling points in 2,821 management units. The rule passed again: it missed 13.1% and 8.2%, against 22.0% and 14.3% for random follow-up, with differences of −8.9 points (−12.2 to −5.8) and −6.0 points (−9.5 to −3.0; adjusted p = 0.002 for both). Only 28% of points with nothing detected were sampled again, against 50% after a detection of PFOS. Weighted, the rule missed 22.1% and 16.0% and random follow-up 34.8% and 24.7%: the advantage held, but unweighted rates probably understate the misses among all points. The limit that applies in France is 100 ng/L for the sum of 20 PFAS^43^. Of 90 first results above it, 60% were not confirmed later, although later treatment or a change of source may explain part of this.

Records compiled by EPA from Massachusetts, New Jersey, Vermont, Michigan and Illinois, mostly from before 2022, covered 4,786 sampling points. EPA warns against comparisons between states, which sampled and reported differently^40^, so single states come first. The advantage was clear only in Massachusetts. In New Jersey it was small, and in Vermont, Illinois and Michigan, with 17 to 33 later exceedances each, the intervals were too wide. Pooled, the differences favoured the rule (−2.3 points, −3.7 to −1.2, for PFOS and −1.1, −1.9 to −0.5, for PFOA).

![**Fig. 3 External validation.** a) Later exceedances missed by the any-PFAS rule minus those missed by random follow-up of the same size. b) Later exceedances missed by gradient boosting minus those missed by the any-PFAS rule at the same workload (nationally, also with only the predictors shared with California or France). Values below zero favour the first method named; bars are 95% confidence intervals and are cut at the edge of the plot. The shaded row is the US national analysis. All results were censored at the national reporting limits. c) Miss rate achieved in California wells against the target, with thresholds calibrated on national systems or on a random half of California systems.](../figures/Figure_3.png){width=6.5in}

## Results change between dates, together with other constituents

In California wells with a mean of at least 4 ng/L, large changes were rarer within a day than over weeks (exploratory; Supplementary Table 13). Averaged over wells, two results from one laboratory differed by more than 30% in 16% of pairs taken 1 to 45 days apart for both compounds, against 1% (PFOS) and 3% (PFOA) of same-day pairs with two analysis dates and 3% and 2% with one. These changes came from a minority: 5% of wells held 71% and 69% of the variance within 45 days. For PFOS the typical (median) well varied no more over weeks than between same-day results with two analysis dates (standard deviation of a result 8.4% and 7.7%; difference 0.8 points, 95% CI −0.3 to 2.9); for PFOA it varied slightly more (8.6% and 6.4%; 2.2, 0.8 to 4.2). With one analysis date it varied less (4.5% and 3.3%). But 92% and 86% of the pairs with two dates also used two methods, so date and method cannot be separated. With one method (41 and 45 pairs), the typical well varied by 4%, against 8% over weeks. Variation rose with time, to 26% and 28% after more than four years (Fig. 4a).

If the water itself changes, other constituents measured by other methods should change at the same time. In a test fixed in advance, larger changes in PFAS between consecutive samples from a well went with larger changes in nitrate, with rank correlations of 0.29 (95% CI 0.22 to 0.34) for PFOS and 0.27 (0.19 to 0.34) for PFOA, and in electrical conductivity, with 0.22 (0.13 to 0.30) and 0.19 (0.10 to 0.26; all adjusted p ≤ 0.004; Fig. 4b, Supplementary Table 14). Chloride, sulfate, dissolved solids and comparisons within wells gave similar results. PFOS and PFOA also rose and fell together over time (correlation 0.64), but so did same-day results (0.31 with one analysis date, 0.58 with two), so this says nothing about the cause. Taken together, the results are consistent with changes in the water of some wells, although sampling errors and slower laboratory drift could contribute.

The direction differed between wells, and overall more nitrate did not mean more PFOS (signed correlation 0.03, −0.06 to 0.11). In 183 wells with at least eight pairs, the correlation differed more between wells than chance allows (p = 0.0005), with 9% of wells above and 4% below the central 95% of chance values. PFOA was similar. A change in nitrate was not confirmed as a prompt for testing again: adding it to the distance from the limit raised the average precision for a reversed decision by 0.060 (−0.004 to 0.118) for PFOS and 0.050 (0.001 to 0.093) for PFOA (adjusted p = 0.10 for both).

Averaging more recent samples did not help. In 1,614 wells with at least eight sampled quarters, decisions based on the most recent quarter disagreed with the mean of the next four sampled quarters (median span 12 months, range 12 to 81) in 4.2% (PFOS) and 4.4% (PFOA) of wells; with the mean of four quarters the shares were 4.3% and 4.6% (Fig. 4c, Supplementary Table 15). The five other states gave the same picture with more errors. In national entry points with four samples, using two instead of one reduced wrong decisions slightly, from 3.3% to 2.5% for PFOS and from 3.3% to 3.0% for PFOA (interval barely excluding zero), but missed more exceedances.

![**Fig. 4 Why decisions change.** a) Standard deviation of a single result on the log scale, estimated from pairs of results in California wells with a mean of at least 4 ng/L: from the variance averaged over wells (filled) and for the median well (open). Day 0: same-day pairs from one laboratory with one (A) or two (B) analysis dates, the latter mostly by two methods; later points are daily means. b) Rank correlation between the size of the change in PFAS and the size of the change in other constituents of the same well between consecutive samples, adjusted for time between samples and mean concentration. c) Share of points where the mean of the most recent one to four sampled quarters gave a different decision from the mean of the next four sampled quarters. Filled symbols, California wells; open symbols, five other states. Bars are 95% confidence intervals.](../figures/Figure_4.png){width=6.5in}

## Models rank points better but do not beat the rule elsewhere

We compared nine methods on held-out national systems (Supplementary Fig. 2, Supplementary Tables 16 and 17). Average precision was 0.756 (PFOS) and 0.703 (PFOA) with the index result alone, and 0.817 and 0.793 with gradient boosting, which adds the other PFAS, earlier results at sibling entry points, location and system characteristics. When the target was not detected, other PFAS and other entry points supplied 52% and 59% of the prediction in the version used for the external tests^44^. The method we had proposed, boosting informed by a censored random-effects (CRE) model, brought no improvement: it was level with the best other method, a random forest (difference −0.0023, 95% CI −0.0076 to 0.0027, for PFOS and 0.0011, −0.0051 to 0.0079, for PFOA). Leaving out earlier monitoring (UCMR 3) or the utility questionnaire had no clear effect after adjustment (Supplementary Fig. 3).

At the workload of the any-PFAS rule, boosting missed 2.4 (95% CI 1.3 to 3.6) and 2.9 (1.7 to 4.1) percentage points fewer exceedances in the national data, and at the workload of the MCL rule little or none (Fig. 2, Supplementary Table 18). The external tests used restricted versions, because some predictors do not exist elsewhere. In the national data these kept most of the gain: 1.9 (0.8 to 3.1) and 2.6 (1.4 to 3.8) points with the predictors shared with California, and 1.8 (0.7 to 3.0) and 2.2 (0.9 to 3.5) with those shared with France. This gain did not transfer (Fig. 3b). Applied unchanged, the restricted model, trained on national data, ranked California wells better than the index result alone (adjusted p = 0.002 and 0.020), but it missed no fewer exceedances than the rule: the differences were 0.4 points (−0.7 to 1.7) and 0.6 points (−0.7 to 2.0), intervals that exclude the national gains. Missing PFAS do not explain this: in wells with all 13 measured, the model missed more than the rule (2.7, 0.7 to 5.1, and 1.6, 0.0 to 3.6; exploratory). In France it ranked points better for PFOS (adjusted p = 0.002) but not clearly for PFOA (p = 0.13), and was not reliably better than the rule (0.8 points, −1.6 to 3.6; −1.9 points, −5.0 to 0.6), although for PFOA a gain of the national size remains possible. In the five states it was again no better than the rule, and at other California points not clearly better than the index result (Supplementary Table 19). The table for use by hand (Supplementary Table 8) ranked points worse than the model, and better than the first result alone for PFOS (adjusted p = 0.016 and 0.021) but not for PFOA (p = 0.82 and 0.68; Supplementary Table 20).

Conformal risk control^45^ sets a follow-up threshold whose expected miss rate stays at or below a target for new systems like those used for calibration. In national cross-validation it met targets of 5, 10 and 20%, at workloads of 42, 21 and 7% of entry points for PFOS and 39, 19 and 8% for PFOA (Supplementary Fig. 4, Supplementary Table 21). It also held on average in a later period, although single calibrations varied (at a 10% target, 6–9% for PFOS and 4–12% for PFOA; Supplementary Table 22), and was close to or below the target in California wells (5.4, 9.3 and 15.5% for PFOS at the three targets), where a 10% target meant following up 31% and 29% of them (Fig. 3c). Averaged over left-out states, miss rates exceeded the target in 6 of 6 cases, reaching 36% at a 20% target, although pooled over all exceedances they stayed below it. With states as the units of calibration they met the targets, but the workload for PFOS at a 10% target rose from 21% to 57%. In France the targets of 10 and 20% gave 17.4 and 31.0% for PFOS. Recalibration on 20 French units corrected the mean (9.4% at a 10% target), but single draws ranged from 1 to 21% (Supplementary Table 23).

Exceedances after a non-detect remained hard to foresee. There boosting reached an average precision of only 0.067 for PFOS and 0.135 for PFOA, against a base rate near 1%. Skill varied between left-out EPA regions (average precision 0.41 to 0.88; Supplementary Table 24) and fell most with a higher reporting limit (Supplementary Fig. 5).

## Single-result triggers depend on sampling frequency

By definition, a trigger based on any result at or above 12 ng/L catches more points the more often they are sampled. Four samples instead of one multiplied the expected number of triggered points by 1.8 (95% CI 1.6 to 2.0) for PFOS and 1.9 (1.7 to 2.2) for PFOA in national entry points, mostly surface water, but by only 1.16 (1.12 to 1.21) and 1.33 (1.25 to 1.44) in California wells (Supplementary Fig. 6). A trigger based on the mean did not rise nationally (0.91, 0.79 to 1.03, and 0.86, 0.65 to 1.05).

# Discussion

A single PFAS result is an uncertain guide to the decision that later samples will support. Nationally, between a fifth and a quarter of first exceedances were not confirmed, and a similar share of later ones was missed. Five other states gave broadly similar rates, French supplies were no steadier, and in California wells the shares were about half as large or smaller, to a large part because first exceedances there were higher. At equal concentrations, French first exceedances were contradicted more often than national ones (Supplementary Table 2). The earlier reports of limited^1,13,14^ and of marked variation over time^15,16^ can both be right. The typical California well varied by 8.4% over weeks and 26% over more than four years, similar in size to the variation called low in New Hampshire wells^14^ and to that between repeat samples in Massachusetts (18–28%)^29^. This is large enough to cross a limit of 4 ng/L.

In California, PFAS changed most when nitrate and dissolved salts changed, which are measured by separate methods. Analytical error alone is thus unlikely to explain the pattern, but the correlations are modest and slow laboratory drift could contribute. Large changes were also rarer within a day than over weeks, but they came from a minority of wells, and the typical well changed little within weeks. A plausible cause is that the mixture of water drawn by a well shifts, for example as pumping or water levels change. Elsewhere such shifts are documented: in public supply wells in Modesto, California, summer pumping drew shallow water with more nitrate and uranium; in Albuquerque, winter water held more arsenic, mainly because idle wells let water move between layers^46^. The varying direction of the relationship fits this, if nitrate-rich shallow water carries PFAS in some places only. We have no pumping or water-level records to test this, and a sample from the wrong tap would leave the same signature. Regression to the mean^8^ explains why high first results fall back, but not why PFAS changed together with nitrate.

In regularly monitored wells, averaging recent samples predicted the next four sampled quarters no better than the latest result, so continued sampling matters more than a long average. The evidence is not yet strong enough to use nitrate as a prompt for new PFAS tests.

For utilities, the best follow-up rule depends on how low the laboratory reports. PFAS are known to occur together^23^, which has improved the prediction of single compounds in California groundwater^47^, and several have lower reporting limits than PFOS and PFOA in UCMR 5. A detection of any of them is thus a warning even when the regulated compounds are not reported. Following up on it doubled the entry points revisited and cut misses nationally by six to seven percentage points, about four of them credited to the other PFAS and the rest to more sampling. The rule outperformed random follow-up in all four data sets, by about one to nine percentage points. The idea is not new. In groundwater systems, detecting certain solvents starts quarterly testing for vinyl chloride (40 CFR 141.24), and one regulated PFAS at its trigger level starts quarterly monitoring of all of them^7^. We add a measurement of the benefit against random follow-up of equal size. Per entry point flagged that later exceeded the limit, its laboratory cost was about a quarter of that of random follow-up, before staff time and treatment.

Where laboratories reported lower, the trigger levels of the federal rule missed fewer exceedances in California and the five states. Whether other PFAS add to them is unresolved: the planned test did not confirm a benefit, but some exploratory results in France and California point to a small one. Our results thus support the federal trigger levels, which are half the limit for PFOA and PFOS, and the low reporting limits that they need. The any-PFAS rule does not fill a gap in the federal rule. All initial samples are required whatever the first one shows, and a point whose results are reported only as below 4 ng/L starts with quarterly sampling whatever the other PFAS show. The rule can help in three situations: a utility with such results, which include all of UCMR 5, must choose where to sample first or sooner; a system must choose where to pay first for a lower reporting limit; or a monitoring programme, for example in another country, has no trigger near 2 ng/L.

In national cross-validation, gradient boosting beat the simple rule by two to three percentage points, with confidence intervals that excluded zero, even when limited to predictors that exist elsewhere. Three separate monitoring programmes did not confirm that advantage, although the model usually still ranked points better than the first result alone. Internal validation would have led us to recommend a model that offers most users nothing beyond a simple rule. This supports calls for external tests^35,48^.

Models remain useful where an agency must choose a miss rate and plan the workload. Thresholds set on national data came close to the intended miss rates in California wells but not for PFOS in France. The guarantee covers only similar systems: it failed on average across left-out states unless states were the units, at a much higher workload. Local calibration corrected this on average in France, but with a wide margin, so agencies should check the achieved miss rate.

The findings on the 12 ng/L trigger bear on a current proposal^37^. A rule that responds to any single result penalises frequent sampling, in national entry points more than in California wells. A trigger based on an average, or on a stated number of samples, would avoid this effect. The proposal refers in different passages to "any" result and to the "most recent" results; our analysis applies to the first reading. An any-result trigger also catches short-lived peaks, so the choice is also a value judgement.

Several limits apply. The outcome is itself measured from few samples; 74% of national entry points had only one later sample, and disagreement between two single samples does not show which of them was closer to the annual mean. Treatment in the national data is as reported by the utilities, and changes of source or blending are not recorded. None of the data sets determines compliance. California wells are sources, not entry points. In California and France, points with detections were resampled more often; weighting raised the misses and corrects this only as far as the measured variables explain it. The records from the five states mix raw and treated water, which only Michigan labels (with too few exceedances for a comparison; Supplementary Table 2), and French results describe distributed water, so changes in treatment or supply may add to disagreement there. Results are unweighted and describe the sampled points, not all US supplies. The data come from two high-income countries with established monitoring.

The evidence supports three practices: treat a first result as provisional; obtain results down to 2 ng/L and, where these are lacking, use every PFAS in the laboratory report when choosing where to sample first; and define triggers so that they do not depend on how often a system is sampled.

# Methods

## Data

UCMR 5 required all public water systems serving more than 3,300 people, and a representative sample of smaller ones, to test finished water for 29 PFAS and lithium^38^. We used the occurrence file released in October 2026, which holds 1,991,977 results from 10,313 systems collected between January 2023 and June 2026. The unit of analysis is the entry point, defined by system, facility and sampling point. Reporting limits were 4 ng/L for PFOS and PFOA and 3 to 5 ng/L for the other PFAS used as predictors. History came from UCMR 3^49^. Populations served came from the federal drinking water information system^50^. The data contain no information on individuals, and no ethical approval was needed.

## Index sample, outcomes and exclusions

Samples at each entry point were ordered by date, because the order of event codes and of first collection dates disagreed at 722 entry points. In 150 sampling events some PFAS had been collected on another date; results of different dates were kept apart, and repeated results of one date were averaged. The first was the index sample. Later samples taken fewer than 30 days after it were discarded, and entry points without a remaining later sample were excluded (606 for PFOS and 609 for PFOA). For entry point $i$ with later results $c_{i1},\dots,c_{im_i}$, set to zero when below the reporting limit $L$, the primary outcome was

$$D_i=\mathbf{1}\left[\frac{1}{m_i}\sum_{j=1}^{m_i}c_{ij}\,\mathbf{1}(c_{ij}\ge L)\ \ge\ 4.05\ \text{ng/L}\right].$$

The value 4.05 ng/L reflects the two significant figures in which the MCL is expressed, as in EPA's own analysis^7^. The secondary outcome was any later result of at least 12 ng/L.

## Predictors and safeguards against leakage

Predictors formed seven groups: the index result; the other PFAS in the index sample (12 individual concentrations, number detected, maximum and sum); index results at sibling entry points dated on or before the index date; context (source water type, system size, season, lithium); the utility questionnaire completed with the index sample; UCMR 3 history; and detection rates by state and three-digit postal area. The rates were computed from training data only, used first samples dated on or before the one being predicted, excluded its system and were shrunk towards broader averages. All splits kept systems whole, because entry points of one system are related^51,52^.

## Methods compared

Three fixed rules flagged an index result above the MCL, any detection of the target, or any PFAS detection. Statistical methods were logistic regression on the index result, logistic regression on all predictors, a random forest^53^ and gradient boosting with LightGBM^54^. Settings were fixed in advance and are listed in the repository; no test result was used to choose them.

The censored random-effects model describes the log concentration $z_{ij}$ of sample $j$ at entry point $i$ as

$$z_{ij}=\mathbf{x}_i^{\top}\boldsymbol\beta+\tau u_i+\sigma\varepsilon_{ij},\qquad u_i,\varepsilon_{ij}\sim N(0,1),$$

with $z_{ij}$ left-censored at $\log L$^55^. The vector $\mathbf{x}_i$ holds an intercept, groundwater source, large system, number and maximum of other PFAS detected, and maximum sibling result. The marginal likelihood

$$\ell(\boldsymbol\beta,\tau,\sigma)=\sum_i\log\int\phi(u)\prod_{j}\left[\frac{1}{\sigma}\phi\!\left(\frac{z_{ij}-\eta_i(u)}{\sigma}\right)\right]^{1-\delta_{ij}}\Phi\!\left(\frac{\log L-\eta_i(u)}{\sigma}\right)^{\delta_{ij}}du,\quad \eta_i(u)=\mathbf{x}_i^{\top}\boldsymbol\beta+\tau u,$$

where $\delta_{ij}=1$ for non-detects, was maximised with 32-point Gauss–Hermite quadrature, analytic gradients and a small ridge penalty. Entry points with no detections were subsampled to 3,000 and reweighted. The predicted probability of $D_i$ integrates over $u_i$ given the index result only, for the scheduled number of later samples (three, or one in groundwater; 40 CFR 141.40). CRE-informed boosting received the logit of this probability as an extra predictor.

## Treatment

Utilities report treatment with every UCMR 5 sample. A sample was counted as treated when activated carbon or ion exchange was listed, or when these, nanofiltration, reverse osmosis or biologically active carbon were listed as changes made after testing for PFAS. Entry points were grouped by whether this applied to none, all or some of their samples. A sixth protocol fixed this before the result was seen, but after the analyses of the first five.

## Evaluation

The main evaluation used five-fold cross-validation grouped by system and repeated with five seeds fixed in advance. The primary metric was average precision, which suits rare outcomes^56^; we also report the area under the receiver operating characteristic curve, the Brier score and the calibration slope (Supplementary Table 17, Supplementary Fig. 7). Predictions were averaged over seeds before comparison. Confidence intervals and p values came from bootstrap samples of whole systems^57^. P values for the comparisons with CRE-informed boosting were adjusted by Holm's method^58^ within each compound and outcome, but not across them. The intervals describe sampling of systems and do not include variation from refitting the models.

Ablations removed one or two predictor groups. Geographic transfer left out each EPA region, and separately each of ten groups of states. The chronological test used entry points with all samples taken by 30 June 2024 for training and calibration and those first sampled later for testing; systems in the test set were removed from training. Robustness tests varied the number of training systems, added log-normal error to the concentrations in the index sample and raised the reporting limit at prediction time, for the entry point and earlier results at its siblings but not for location rates.

## Risk control

For a score $s$ and threshold $t$, the loss of system $g$ is the share of its later exceedances with $s<t$. Among $n$ calibration systems with at least one later exceedance and mean loss $\hat R(t)$, we chose

$$\hat t=\max\left\{t:\frac{n\,\hat R(t)+1}{n+1}\le\alpha\right\},$$

which bounds the expected loss at $\alpha$ for an exchangeable new system^45^. In each repeat three folds were used for training, one for calibration and one for testing. For left-out states we also used states as the exchangeable units, following work on hierarchical data^59^, with cross-validated scores in place of a separate calibration set; that variant is approximate.

## Workload comparison and trigger analysis

Each rule was compared with the model by following up the same number of entry points in order of predicted probability. Differences in miss rate were bootstrapped by system. The versions restricted to the predictors shared with California or France were run with the same folds and seeds; for France the rule also used only the 11 PFAS measured there. The random comparison followed up every detection of the target plus the same number of other entry points as the any-PFAS rule, drawn at random; its miss rate is the exact expected value.

A seventh protocol, written after all other results were known, is exploratory. It added the stronger baseline (points with PFOA or PFOS detected, plus others drawn at random up to the workload of the rule) and counted later non-detects by number of later samples. In the national rows of Table 2 a first detection of either compound counts, and a later result was needed for both, so shares can differ slightly from those of the comparison above. Laboratory costs are the number of visits times EPA’s cost per sample, without any discount for shared travel or staff.

For the trigger analysis we used entry points with exactly four samples. For $k=1,\dots,4$ we computed the share of all $k$-sample subsets that met the trigger and summed over entry points, which gives the expected number triggered with $k$ samples at random times.

## External validation

The protocol for this part was committed to the repository before any California concentration, detection rate or outcome had been tabulated. We used all laboratory results for the same 13 PFAS in the state's public files from 2019 to November 2026^39^. The primary set was wells whose sampling point name showed no treatment, blending or process position, so that treatment could not explain changes. Results from the same day were averaged and non-detects set to zero. Non-detects of PFOS or PFOA with a reporting limit above 4 ng/L were left out (1,034 in California, 1,609 in the five states and 2,462 in France); this moved the first sample of 256, 76 and 9 points, with little effect (Supplementary Table 10). A PFAS that was not measured in the first sample counted as not detected in all rules, tables and models. The index sample was the first with both PFOS and PFOA. Later samples were taken 30 days to 36 months afterwards; they were averaged by calendar quarter and then over quarters, because sampling was irregular, and compared with 4.05 ng/L.

Three confirmatory tests were specified, each adjusted by Holm's method over the two compounds: the any-PFAS rule misses fewer exceedances than random follow-up of equal size; gradient boosting has a higher average precision than logistic regression on the index result; and at the workload of the rule, boosting misses fewer exceedances than the rule. Results were first censored at the UCMR 5 reporting limits. Both models were trained on national data without California and applied unchanged. Predictors that California lacks were left out: the questionnaire, lithium, UCMR 3 history and location rates. The tests were repeated with inverse-probability weights^60^ from a logistic model for being resampled, given the index results, system size and year (capped at their 99th percentile and not re-estimated in the bootstrap; the model then followed up points up to the summed weight of the rule), and on intakes, springs and treated points.

The second source was EPA's compilation of drinking water results from state agencies^40^. We kept states that reported non-detects and had at least 200 repeatedly sampled points. In the New Jersey records every result without a concentration carries a reporting limit with a "less than" sign, so these were taken as non-detects; 35 Michigan results with neither were left out, as were 2,721 results without a single sampling point and 45 field blanks. Of the California wells and five-state points, 57% and 43% belong to systems that are also in UCMR 5; leaving California out of the national data changed no share by a full point. The definitions were as above, and the model for each state was trained without California, that state and source water, which the records do not give.

The French tests followed a third protocol, committed before any French result had been tabulated. The files contain regulatory results with reporting limits of usually 1 to 2 ng/L^41^. The sampling point was the upstream installation where one was given and otherwise the distribution network; management units served as systems. Text without a number was left out (33 traces and 75 blanks among single PFAS), but for the sum of 20 PFAS ‘\<SEUIL’ (below threshold) and ‘N.D.’ counted as zero; counting traces as non-detects changed no conclusion. Samples and outcomes were defined as for California and the same three tests were used, with models trained on all US national data. Source water, system size and two PFAS that are not measured in France were left out of the model. The US limit was applied so that the same decision was tested everywhere.

## Comparison with federal trigger levels

A fifth protocol was committed with knowledge of the results above but before any result for the trigger levels. The federal trigger was met when PFOA or PFOS was at least 2.0 ng/L, when PFHxS, PFNA or HFPO-DA was at least 5 ng/L, or when the hazard index (HFPO-DA, PFHxS and PFNA divided by 10 ng/L and PFBS by 2,000 ng/L) was at least 0.5. HFPO-DA is not measured in France. Results were used as reported by the laboratories, for the rules and for the outcome, except for the two rules at UCMR 5 limits. The planned test compared following up every other PFAS detection, in addition to the trigger, with adding the same number of points at random; it was adjusted by Holm's method over two compounds and two places. In Table 2, the rows for PFOA or PFOS and all national rows were added later.

A tenth protocol, written after an internal, AI-assisted review of these results, is exploratory. It repeated the comparisons, with all rules on the same points, where every PFAS had been measured in the first sample; these wells were mostly first sampled after 2022. It weighted California and France by the inverse chance of a later sample, from a logistic model of first results as reported (with a category for 2 to 4 ng/L), year, time available and system size, capped at the 99th percentile and re-estimated in each bootstrap sample. Shares not confirmed were standardized to the national first exceedances in five concentration bands. Most first non-detects of PFOS and PFOA had a limit of 2 ng/L or less (Supplementary Table 25); a higher or missing limit cannot show that a point was below the trigger.

## Use in practice

A fourth protocol fixed these analyses before they were run, but after the California and French outcomes had been used above, so they are weaker evidence. The table of first result and other PFAS (Supplementary Table 8) has twelve cells fixed in advance, with values (x + 0.5)/(n + 1) from x later exceedances among n national entry points; California was left out when the table was tested there. For local calibration, thresholds were set on random draws of 10 to 80 local systems with a later exceedance and tested on the rest, 500 times. For nitrate, we predicted whether consecutive samples of a well fell on different sides of the limit, using logistic regression on the distance of the first result from the limit, its side and the time between samples, with and without the change in nitrate, in five-fold cross-validation by system.

## Changes in other constituents

This test was also fixed in the third protocol. We took consecutive PFAS samples from California wells with a mean of at least 4 ng/L, 30 days to 24 months apart and with the compound detected in both, and matched nitrate, conductivity, chloride, sulfate and dissolved solids measured within 14 days of each. The absolute log ratios of the PFAS and of the other constituent were ranked, a linear dependence on the ranks of time between samples and mean concentration was removed, and the residuals were correlated. The four tests (two PFAS with nitrate and conductivity) were adjusted by Holm's method. The comparison within wells and the test of direction were added after the result was known; the latter shifts the nitrate changes of each well circularly in time.

## Variation, reporting limits and number of samples

Variation was estimated in California wells with a mean of at least 4 ng/L from pairs of detected results: for a pair with log ratio $r$, the variance of a single result is $r^2/2$. Values were averaged within wells and then over wells. An eighth protocol, written after all other results were known and so exploratory, fixed the restricted national models above and the use of analysis dates. Same-day pairs with one or two analysis dates and pairs 1 to 45 days apart were compared within laboratories, without identical same-day results. A ninth protocol added the median well, the variance held by the most variable 5% of wells and the share of pairs differing by more than 30%, after an internal, AI-assisted review had computed most of them. PFOS and PFOA were paired by sampling time, analysis date, laboratory and method; each pair entered the correlation in both directions, because the order within a day is arbitrary. The value of low reporting limits was measured by five-fold cross-validation within California, with the same outcome and with predictors either as reported or censored at national limits. For the number of samples we used points with at least eight sampled quarters, based decisions on the mean of the last one to four of the first four, and compared them with the mean of the next four. Decision bands were estimated on random halves of the systems and checked on the other half, 100 times.

Predictor contributions are SHAP values for trees^44^, computed for held-out systems and summed within groups before taking absolute values.

## Statistics and reproducibility

The unit of analysis was the entry point, well or sampling point, and the independent unit was the water system (in France the management unit). Sample sizes were set by the available records. Supplementary Table 25 describes each data set.

All tests were two-sided with an alpha level of 0.05. Except for the test of direction, p values and 95% confidence intervals came from 2,000 bootstrap samples of whole systems. The percentile interval was used, and the p value is twice the smaller share of bootstrap differences on either side of zero, with one added to numerator and denominator, so the smallest possible value before adjustment is 0.001. This needs many independent systems; the smallest planned test had 38. The test of direction used 2,000 random shifts. Every planned test, with its sample size, estimate and adjusted p value, is listed in Supplementary Table 26. Exploratory comparisons should not be read as tests of hypotheses.

Seeds were fixed. The main counts for all four data sets were also recalculated from the original files with separate code.

## Departures from the protocols

The first protocol was committed to the repository before any model was fitted. It states what had been seen by then: counts of agreement between the first sample and the four-sample mean. The matched-workload, random follow-up, subgroup and adjusted source water comparisons and the checks on sample order and limit were added later and are exploratory. In the external part, the second protocol specified only the first test and the disagreement rates for the five states; the model comparison there, the number of samples outside California, the trigger analysis in wells, the predictor contributions, the population estimates and the costs were added after the California results were known.

After the analysis was complete, we corrected two errors in the national data and repeated all national analyses with the same seeds. First, a recalculation with separate code showed that the 150 events with several collection dates had been treated as single samples, which let some later results into the first sample; the two calculations then agreed exactly. Second, an internal, AI-assisted review showed that the number of later samples actually taken had been a predictor and that location rates had used first samples of any date. Neither is known at the first sample. Removing the number and dating the rates changed the average precision of boosting from 0.819 to 0.817 (PFOS) and from 0.794 to 0.793 (PFOA), and its gain over the rule from 2.6 to 2.4 and from 3.1 to 2.9 points. Our proposed model had been slightly worse than plain boosting for PFOS and was then level with it.

Outside the national data, the tests of the model against the index result, and some intervals, had used 1,000 bootstrap samples, not the 2,000 planned; no conclusion changed. Same-day results of PFOS and PFOA had been paired by file order, which hid their correlation (0.05 before).

A further review led to the corrections in the ninth protocol. The third protocol left out all French text without a number; counting ‘\<SEUIL’ as zero changed first results above the French limit from 88 to 90 and the unconfirmed share from 59% to 60%. The planned French tests use single PFAS and did not change. The weighted comparison of model and rule had matched the number of points, not their weight (PFOS in France: −0.8 points before, 2.1 now; no interval excludes zero), and the test of direction had ignored that consecutive changes share a sample.

## Use of a large language model

A large language model (Claude, Anthropic) was used extensively in this work: to search the literature, propose the study design, write and run the analysis code, and draft the manuscript. [To be completed truthfully by the authors before submission: who checked which parts of the design, code, results, references and text, what they changed, and that they take full responsibility for the work. See the verification record supplied with this manuscript.]

# Data availability

UCMR 5 and UCMR 3 occurrence data are available from the US EPA at https://www.epa.gov/dwucmr. California results are available from the State Water Resources Control Board and the compiled state results from EPA's PFAS Analytic Tools. French results are on data.gouv.fr; addresses are in refs. 39–41. The processed tables, source data for all figures and complete results are in the project repository [repository URL and archived DOI to be added].

# Code availability

Code, tests and the ten protocols are in the same repository [URL and DOI to be added]. The command `python run_all.py --mode full` regenerates every result, figure and table.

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

9\. Rizak, S. N. & Hrudey, S. E. Misinterpretation of Drinking Water Quality Monitoring Data with Implications for Risk Management. *Environmental Science & Technology* **40**, 5244–5250 (2006). https://doi.org/10.1021/es0520417.

10\. Mailloux, B. J. et al. Recommended Sampling Intervals for Arsenic in Private Wells. *Groundwater* **59**, 80–89 (2021). https://doi.org/10.1111/gwat.13020.

11\. Ayotte, J. D. et al. Factors affecting temporal variability of arsenic in groundwater used for drinking water supply in the United States. *Science of The Total Environment* **505**, 1370–1379 (2015). https://doi.org/10.1016/j.scitotenv.2014.02.057.

12\. Schwetschenau, S. E., Small, M. J. & Vanbriesen, J. M. Using Compliance Data to Understand Uncertainty in Drinking Water Lead Levels in Southwestern Pennsylvania. *Environmental Science & Technology* **54**, 8857–8867 (2020). https://doi.org/10.1021/acs.est.9b07303.

13\. Bradley, P. M. et al. Tapwater exposures, residential risk, and mitigation in a PFAS-impacted-groundwater community. *Environmental Science: Processes & Impacts* **27**, 1368–1388 (2025). https://doi.org/10.1039/d5em00005j.

14\. Hu, X. C., Ge, B., Ruyle, B. J., Sun, J. & Sunderland, E. M. A Statistical Approach for Identifying Private Wells Susceptible to Perfluoroalkyl Substances (PFAS) Contamination. *Environmental Science & Technology Letters* **8**, 596–602 (2021). https://doi.org/10.1021/acs.estlett.1c00264.

15\. Hall, S. M. et al. PFAS levels in paired drinking water and serum samples collected from an exposed community in Central North Carolina. *Science of The Total Environment* **895**, 165091 (2023). https://doi.org/10.1016/j.scitotenv.2023.165091.

16\. Kosiarski, K. et al. Geospatial and socioeconomic factors of PFAS contamination in private drinking water wells: Insights for monitoring and management. *Journal of Environmental Management* **388**, 125863 (2025). https://doi.org/10.1016/j.jenvman.2025.125863.

17\. Weber, N. et al. How reliable are estimates of trace contaminants in rivers based on monthly grab samples? *Environmental Sciences Europe* **38**, 37 (2026). https://doi.org/10.1186/s12302-025-01314-3.

18\. Steele, M., Griffith, C. & Duran, C. Monthly Variations in Perfluorinated Compound Concentrations in Groundwater. *Toxics* **6**, 56 (2018). https://doi.org/10.3390/toxics6030056.

19\. Tokranov, A. K. et al. Predictions of groundwater PFAS occurrence at drinking water supply depths in the United States. *Science* **386**, 748–755 (2024). https://doi.org/10.1126/science.ado6638.

20\. McMahon, P. B. et al. Perfluoroalkyl and Polyfluoroalkyl Substances in Groundwater Used as a Source of Drinking Water in the Eastern United States. *Environmental Science & Technology* **56**, 2279–2288 (2022). https://doi.org/10.1021/acs.est.1c04795.

21\. Barton, K. E. et al. A data-driven approach to identifying PFAS water sampling priorities in Colorado, United States. *Journal of Exposure Science & Environmental Epidemiology* **35**, 414–424 (2025). https://doi.org/10.1038/s41370-024-00705-7.

22\. Gao, S., Jia, T., Xu, Q., Tian, X. & Gang, S. Environmental Susceptibility to PFAS Occurrence in California Public Supply Groundwater Wells: Reporting-Limit-Aware Machine Learning with Spatial and Temporal Validation. *Water* **18**, 2723 (2026). https://doi.org/10.3390/w18212723.

23\. Cadwallader, A. et al. A Bayesian hierarchical model for estimating national PFAS drinking water occurrence. *AWWA Water Science* **4**, e1284 (2022). https://doi.org/10.1002/aws2.1284.

24\. US Environmental Protection Agency. *Per- and Polyfluoroalkyl Substances (PFAS) Occurrence and Contaminant Background Support Document for the Final PFAS National Primary Drinking Water Regulation* (2024). https://www.epa.gov/system/files/documents/2024-04/updated-technical-support-document-on-pfas-occurrence_final508.pdf.

25\. US Environmental Protection Agency. *Economic Analysis for the Final Per- and Polyfluoroalkyl Substances National Primary Drinking Water Regulation*. EPA-815-R-24-001 (2024). https://www.epa.gov/system/files/documents/2024-04/pfas-npdwr_final-rule_ea.pdf.

26\. US Environmental Protection Agency. Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) Data Finder (2026). https://www.epa.gov/dwucmr/fifth-unregulated-contaminant-monitoring-rule-data-finder.

27\. Lin, H. Y. When Nondetects Decide the Verdict: Left-Censored Data Handling and Compliance Decision Errors under Extreme Censoring. Preprint at https://doi.org/10.26434/chemrxiv.15012734/v1 (2026).

28\. Kharel, G., Kirilenko, A. P., Harvey, O. R. & Zou, C. B. Censoring-aware models quantify systematic underestimation of PFAS occurrence in US drinking-water monitoring. *Cell Reports Sustainability* **3**, 100893 (2026). https://doi.org/10.1016/j.crsus.2026.100893.

29\. Ghassemi, S. A. & Hajizadegan, S. Hidden eligibility below a public reporting limit: PFOA/PFOS triennial monitoring and the censored UCMR 5 record (code and data). *Zenodo* https://doi.org/10.5281/zenodo.25014673 (2026).

30\. Yang, H. et al. PFAS Occurrence and Mixture Composition in U.S. Public Water Systems. *Toxics* **14**, 1126 (2026). https://doi.org/10.3390/toxics14121126.

31\. Jogiya, D. Analysis plan: purchased water, how sure a flag is, and agreement with state data (EPA UCMR 5 PFAS results). *Open Science Framework* https://doi.org/10.17605/osf.io/3kx7q (2026).

32\. Singer, L., Sankary, N. & Pagilla, K. Monitoring limitations and challenges in implementation of drinking water PFAS standards in US public water systems. *Environmental Monitoring and Assessment* **198**, 871 (2026). https://doi.org/10.1007/s10661-026-15715-1.

33\. Mashhout, H. O. Data and code for Similar counts, different sites: paired evaluation of PFAS monitoring designs across UCMR 3 and UCMR 5. *Zenodo* https://doi.org/10.5281/zenodo.25413179 (2026).

34\. Wang, Y., Wilchek, M. & Batarseh, F. A. From data to policy: a systematic review of AI in water regulations and compliance. *npj Clean Water* **9**, 33 (2026). https://doi.org/10.1038/s41545-026-00555-w.

35\. Jiang, S., Yang, Y., Zhang, K., Mao, Y. & Cheng, X. Operational evidence standards for machine learning in wastewater treatment. *npj Clean Water* **9**, 55 (2026). https://doi.org/10.1038/s41545-026-00610-6.

36\. Newton, T. J. AquaContam: machine-learning models of drinking-water contamination learn who is monitored as much as where contamination occurs. Preprint at https://doi.org/10.31223/x51v3g (2026).

37\. US Environmental Protection Agency. Extending the Compliance Deadline for the PFOA and PFOS Maximum Contaminant Levels. *Fed. Regist.* **91**, 29425–29448 (2026). https://www.federalregister.gov/documents/2026/05/20/2026-10086/extending-the-compliance-deadline-for-the-pfoa-and-pfos-maximum-contaminant-levels.

38\. US Environmental Protection Agency. Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) occurrence data, October 2026 release (2026). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.

39\. California State Water Resources Control Board, Division of Drinking Water. Laboratory results for public water systems, 2019 to November 2026 (2026). https://www.waterboards.ca.gov/drinking_water/certlic/drinkingwater/EDTlibrary.html.

40\. US Environmental Protection Agency. PFAS Analytic Tools: drinking water (state) data (2026). https://awsedap.epa.gov/public/extensions/PFAS_Tools/PFAS_Tools.html; metadata of January 2026 at https://echo.epa.gov/system/files/PFAS_Analytic_Tools_Metadata_2026-01-15.pdf.

41\. Ministère chargé de la Santé, France. Résultats du contrôle sanitaire de l’eau distribuée commune par commune, 2021 to 2026 (2026). https://www.data.gouv.fr/datasets/resultats-du-controle-sanitaire-de-leau-distribuee-commune-par-commune.

42\. US Environmental Protection Agency. Rescission of Regulatory Determinations and Removal of Related Provisions for Four PFAS Substances (PFHxS, PFNA, HFPO-DA (GenX), and the Mixture of These Three PFAS Plus PFBS). *Fed. Regist.* **91**, 29413–29425 (2026). https://www.federalregister.gov/documents/2026/05/20/2026-10085/rescission-of-regulatory-determinations-and-removal-of-related-provisions-for-four-pfas-substances.

43\. European Parliament and Council. Directive (EU) 2020/2184 on the quality of water intended for human consumption. *Off. J. Eur. Union* **L 435**, 1–62 (2020). https://eur-lex.europa.eu/eli/dir/2020/2184/oj.

44\. Lundberg, S. M. et al. From local explanations to global understanding with explainable AI for trees. *Nature Machine Intelligence* **2**, 56–67 (2020). https://doi.org/10.1038/s42256-019-0138-9.

45\. Angelopoulos, A. N., Bates, S., Fisch, A., Lei, L. & Schuster, T. Conformal risk control. Preprint at https://arxiv.org/abs/2208.02814 (2022).

46\. Bexfield, L. M. & Jurgens, B. C. Effects of Seasonal Operation on the Quality of Water Produced by Public-Supply Wells. *Groundwater* **52**, 10–24 (2014). https://doi.org/10.1111/gwat.12174.

47\. Dong, J., Tsai, G. & Olivares, C. I. Prediction of 35 Target Per- and Polyfluoroalkyl Substances (PFASs) in California Groundwater Using Multilabel Semisupervised Machine Learning. *ACS ES&T Water* **4**, 969–981 (2024). https://doi.org/10.1021/acsestwater.3c00134.

48\. Liu, C., Balasubramanian, P., Zhang, P., Sun, X. & Li, F. Machine learning phosphate soft sensing from full-scale wastewater SCADA: data leakage, predictor availability and alert burden. *npj Clean Water* (2026). https://doi.org/10.1038/s41545-026-00647-7.

49\. US Environmental Protection Agency. Third Unregulated Contaminant Monitoring Rule (UCMR 3) occurrence data (2017). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.

50\. US Environmental Protection Agency. Safe Drinking Water Information System, public water system inventory, third quarter 2026 (2026). https://echo.epa.gov/tools/data-downloads.

51\. Roberts, D. R. et al. Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography* **40**, 913–929 (2017). https://doi.org/10.1111/ecog.02881.

52\. Kapoor, S. & Narayanan, A. Leakage and the reproducibility crisis in machine-learning-based science. *Patterns* **4**, 100804 (2023). https://doi.org/10.1016/j.patter.2023.100804.

53\. Breiman, L. Random Forests. *Machine Learning* **45**, 5–32 (2001). https://doi.org/10.1023/A:1010933404324.

54\. Ke, G. et al. LightGBM: a highly efficient gradient boosting decision tree. *Advances in Neural Information Processing Systems* **30** (2017). https://papers.nips.cc/paper/6907-lightgbm-a-highly-efficient-gradient-boosting-decision-tree.

55\. Helsel, D. R. Less than obvious - statistical treatment of data below the detection limit. *Environmental Science & Technology* **24**, 1766–1774 (1990). https://doi.org/10.1021/es00082a001.

56\. Saito, T. & Rehmsmeier, M. The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets. *PLOS ONE* **10**, e0118432 (2015). https://doi.org/10.1371/journal.pone.0118432.

57\. Cameron, A. C., Gelbach, J. B. & Miller, D. L. Bootstrap-Based Improvements for Inference with Clustered Errors. *Review of Economics and Statistics* **90**, 414–427 (2008). https://doi.org/10.1162/rest.90.3.414.

58\. Holm, S. A simple sequentially rejective multiple test procedure. *Scand. J. Stat.* **6**, 65–70 (1979).

59\. Dunn, R., Wasserman, L. & Ramdas, A. Distribution-Free Prediction Sets for Two-Layer Hierarchical Models. *Journal of the American Statistical Association* **118**, 2491–2502 (2023). https://doi.org/10.1080/01621459.2022.2060112.

60\. Seaman, S. R. & White, I. R. Review of inverse probability weighting for dealing with missing data. *Statistical Methods in Medical Research* **22**, 278–295 (2013). https://doi.org/10.1177/0962280210395740.
