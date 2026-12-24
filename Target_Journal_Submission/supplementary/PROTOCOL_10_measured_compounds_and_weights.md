# Protocol 10: PFAS that were not measured, weights and concentration mix

Date: 24 December 2026. Committed before any calculation below was run. Everything here is exploratory. It follows from an internal, AI-assisted review that had already seen the results.

**Why.** In the external data, a PFAS that was not measured in the first sample had been counted as not detected. The paper did not say so. The comparison with the federal trigger levels was not weighted for who was sampled again. The review also asked about reporting limits, concentrations, raw and treated water, and overlap with the national data.

**Already seen.** All results of protocols 1 to 9, and from the review: California's unconfirmed shares standardized by hand in three bands (about 18% for PFOS, 25% for PFOA). Structure only, without any outcome:
- Among points with a later sample, PFBA, PFPeA, PFPeS and 6:2 FTS are missing from 36 to 37% of first samples in California (nearly all before 2023, and 24% in 2026) and from 97% in the five states. HFPO-DA is missing from 5% and 54%. In New Jersey half of the first samples have only PFOS, PFOA and PFNA. In France all 11 PFAS are measured in more than 99% of first samples.
- All 13 PFAS are measured in 6,348 of 9,533 first samples in California and in 67 of 11,332 in the five states, where 9,926 have the eight PFAS PFOS, PFOA, PFHxS, PFBS, PFHxA, PFHpA, PFNA and PFDA and 5,443 also HFPO-DA.
- Reporting limits: 97% of PFOS and PFOA non-detects in California have a limit of 2 ng/L or less; French limits are mostly 1 to 2 ng/L; Michigan gives no limits; New Jersey and France give none for detected results.
- Sample Type is empty in Massachusetts and New Jersey, holds only codes such as "RT" and "SP" in Vermont and Illinois, and separates raw from treated water only in Michigan, where 170 of 3,408 points have both.

Not seen: any result below. The planned test G1 of protocol 5 keeps its reported result. The new results stand beside it and are given as estimates with 95% intervals from 2,000 bootstrap samples of systems, without tests.

## A. First samples with all PFAS measured

- **Complete:** every PFAS of the panel has a result in the first sample. Panel: all 13 in California, 11 in France. In the five states: the eight listed above, and separately the nine with HFPO-DA.
- **Repeated on these points:** all rules of Table 2, the stronger baseline of Supplementary Table 6 and G1. All rules are compared on the same points. These points differ from the others (in California they were first sampled later), so differences between subsets are not effects of the missing PFAS alone.
- **To separate the two (California, complete points only):** G1 with all 13 PFAS, and again with the four PFAS above treated as if not measured.
- **Model (California, complete points):** tests C2 and C3 of protocol 2 repeated with the same national models.
- Protocol 5 calls G1 uninformative where the trigger alone misses fewer than 10 exceedances. The same applies here.

## B. Weights for the trigger comparison (California and France)

- **Population:** all points with a first sample, taken at least 30 days before the last date in the data.
- **Model for having a later sample:** logistic regression with the settings used before, on results as reported: for PFOS and PFOA each, the categories not detected (reference), below 2, 2 to below 4.05, 4.05 to 12 and above 12 ng/L; any other PFAS detected, the number detected and the logarithm of one plus their sum; whether the panel is complete; system above 10,000 people (California); year of the first sample; logarithm of the days available for a later sample, at most 1,095.
- **Weights:** inverse of the predicted chance, capped at the 99th percentile. The model, the cap and the weights are estimated anew in every bootstrap sample. Without the cap: sensitivity.
- **Reported:** misses of each rule, any PFAS at UCMR 5 limits minus trigger, and G1; for all points and for complete points.

## C. Shares not confirmed at equal concentrations

First results at or above 4.05 ng/L, results at UCMR 5 limits as in Table 1. Shares are computed in five bands (4.05 to 5, 5 to 6, 6 to 8, 8 to 12, 12 ng/L or more, as in the comparison of source waters) and averaged with the band shares of all national first exceedances. Data: national, national groundwater, California wells, five states, France. Difference from the national share: systems are resampled independently in the two data sets, and the national band shares in every sample. A band without points in a bootstrap sample is left out and the others are rescaled; the smallest band is reported.

## D. Reporting limits and records left out

- Shares of first non-detects of PFOS and PFOA with a limit of 2 ng/L or less, above 2, or not given.
- Of the later exceedances that the trigger missed: how many had a first non-detect of PFOS or PFOA with a limit above 2 ng/L or not given.
- Trigger rows without points whose first PFOS or PFOA was a non-detect with a limit above 2 ng/L or not given. This leaves out non-detects only, so misses can only fall for this reason; in California, also the rows for points where both limits are given and at most 2 ng/L whatever the result.
- Non-detects with limits above 4 ng/L had been left out: number of points where this moved the first sample, and Tables 1 and 2 without these points.

## E. Raw and treated water

Michigan only. Results marked raw and treated (any spelling) are kept apart, each point and type as its own point; other results are left out. Rows of Tables 1 and 2 for each type, and for the five states together with Michigan split in this way. Number of points and days where the two types had been mixed.

## F. Overlap with the national data

Number of systems and share of points in each US data set whose system is also in UCMR 5. National rows of Tables 1 and 2 without California, and without all six states.

## Wording, fixed now

1. **"Other PFAS added no confirmed benefit" on top of the trigger**, for each source and with the versions planned, weighted, complete, and complete with weights:
   - every interval for PFOS, PFOA and either compound includes zero: "no benefit detected", with the largest gain that the intervals allow;
   - at least one interval lies wholly below zero, but not all: "unresolved" for that source, and the paper says which analyses point to a benefit;
   - all lie wholly below zero: "a benefit that the planned test did not confirm";
   - the trigger misses fewer than 10 exceedances among complete points: the paper says that the complete points cannot settle the question.
   The five states are never used to claim that other PFAS add nothing, because most PFAS panels were incomplete.
2. **"The trigger missed fewer than any PFAS at UCMR 5 limits":** kept for a source and compound only where the interval excludes zero in all versions; otherwise the paper names the version in which it is unclear.
3. **Stronger baseline** (Supplementary Table 6): if an interval for complete points includes zero, the paper says so.
4. **Contradiction in California:** the explanation by groundwater is removed whatever the result. If the interval of the standardized difference from the national share excludes zero, the paper says that concentrations explain part of the gap for that compound; otherwise that they can explain it. The abstract says that Californian first exceedances were higher.
5. **Limits:** if a third or more of the trigger's misses had a first non-detect with a limit above 2 ng/L or not given, the main text says so; otherwise only the supplement.
6. **Sample type:** the Discussion says that only Michigan separates raw from treated water, with the result.
7. **Overlap:** "independent sources" becomes "separate monitoring programmes". If a national share changes by one percentage point or more without California, the main text says so.
8. **Model:** if the model beats the rule among complete points in California (C3 interval below zero), "did not transfer" is qualified in the abstract, Results and Discussion.
