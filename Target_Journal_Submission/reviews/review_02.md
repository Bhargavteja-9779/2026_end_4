<!-- Round 2, novelty and prior work, 24 December 2026. AI-assisted internal review material, not peer review. -->

# Round 2 internal review: novelty and prior work

AI-assisted internal review, not a review by the journal. I read the journal profile, manuscript and supplement in full, plus `supplementary/literature_matrix.md`.

## 1. The paper's claim

A first PFAS result often disagrees with later ones at the same point (22–25% of first exceedances not confirmed, 20–22% of later ones missed nationally). Following up any PFAS detection beats random follow-up, but low reporting limits with the federal trigger levels do better, and a machine learning advantage does not transfer.

## 2. Comparison with accepted papers

Numbers are those in the profile. I read passages, not whole papers.

- **No. 6, Electrostatic fog harvesting, cross-study prediction.** Errors were 1.98–7.24 points within devices and 17.85–52.95 points across studies, and transfer failure is a stated finding. Our failed transfer is therefore publishable as a result here, and our external data are stronger.
- **No. 18, Evidence standards for ML.** Future-facing or external validation appears in 18.2% of 423 studies. Our three external sources and protocols put us in that minority. This is a stronger novelty argument than the any-PFAS rule.
- **No. 12, Training caretakers to clean wells.** Its introduction names the closest earlier pilot study and says what that study left open. Ours does not do this for its closest precedent (problem 1).
- **No. 17, AI in water regulation.** The 18% assurance figure is quoted correctly.

## 3. Problems

**1. The closest methodological precedent is missing. Major.**
- **Location:** Introduction, paragraphs 2–3: "For lead, compliance data have been used…" and "To our knowledge, none reports…".
- **Evidence:** I read pages 1–8 of [Mailloux et al. 2020, "Recommended Sampling Intervals for Arsenic in Private Wells"](https://www.ldeo.columbia.edu/~avangeen/publications/documents/Mailloux_GroundWater_2020.pdf) (doi 10.1111/gwat.13020).
  - It uses repeat samples from about 6,300 New Jersey wells, 2,174 USGS wells and 391 Bangladesh wells.
  - It estimates the probability of exceeding a limit given the current concentration, and sets a follow-up rule at half the limit with a 5% risk target.
  - It then checks that rule against observed below-to-above changes, although in the same New Jersey data.
  - It concludes that "one test result below an MCL is inadequate to ensure long-term compliance". It says the approach may suit other contaminants.
  - This is our question for another contaminant, and its half-limit rule matches the federal PFAS trigger ratio.
  - [Ayotte et al.](https://doi.org/10.1016/j.scitotenv.2014.02.057) (1,245 wells sampled twice) is also missing. It links arsenic change to pH, major ions, water levels and pumping, which is close to our nitrate argument.
- **Fix:**
  - Cite both in Introduction paragraph 2.
  - State what is new relative to Mailloux: PFAS, public supplies, errors in both directions, held-out systems, independent programmes and a comparison with random follow-up.
  - In the Discussion, note that a half-limit trigger was reached independently for arsenic.
  - Cite Ayotte beside ref. 43.

**2. EPA's model is used as support for change over time, which EPA's own text does not allow. Moderate.**
- **Location:** Discussion paragraph 2: "movement in the water, consistent with the within-system variability built into EPA's national model". Also Introduction: "represents variation within systems".
- **Evidence:** I read pages 4-26 to 4-27 of [EPA's Economic Analysis](https://www.epa.gov/system/files/documents/2024-04/pfas-npdwr_final-rule_ea.pdf), already our ref. 38. "The EPA assumed EP concentrations were constant." The fitting data "may have included multiple samples over time or EPs", but the "simulation strategy assumes that all within-system variability is across EPs". The term mixes place and time, and EPA assigned it to place.
- **Fix:** Delete the clause in the Discussion. In the Introduction write: "it pools variation between entry points and over time, and EPA's simulations treat entry-point concentrations as constant". This also strengthens our case.

**3. Steele et al. (ref. 11) is described one-sidedly. Moderate.**
- **Location:** Introduction: "scattered widely around any trend"; Discussion: "wide scatter^(10,11)".
- **Evidence:** In the [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6161085/) (passages extracted by the fetch tool), wells A, E and F exceeded the health advisory in one or two of eight measurements. The authors warn about relying on a single annual measurement. This is a direct small-scale precedent for our main finding. They also conclude that monthly sampling "would not be useful" and that PFAS "do not vary significantly on the scale of weeks or months". We report neither point.
- **Fix:** "At two contaminated military sites, three wells exceeded the advisory level in only one or two of eight monthly samples, although the authors judged monthly sampling of little use."

**4. Published estimates of PFAS variation over time are missing. Moderate.**
- **Location:** Introduction paragraph 2; Results, "24% for both compounds".
- **Evidence:**
  - [Hu et al. 2021, Supporting Information S1](https://sunderlandlab.org/assets/hu-2021-ez1c00264_si_001.pdf) (read): 790 New Hampshire wells sampled 2–48 times had a mean coefficient of variation below 25% for all PFAS, "suggesting relatively low temporal variability". Our 24% is almost the same size with the opposite emphasis.
  - [Kosiarski et al. 2025](https://doi.org/10.1016/j.jenvman.2025.125863): 13 re-sampled Pennsylvania wells varied significantly. I saw search summaries only (403), so read it before citing.
- **Fix:** Cite both, and compare our 24% with Hu's figure. Our contribution is what variation of that size does near a 4 ng/L limit, not the size itself.

**5. The any-PFAS rule is labelled "this study" without its regulatory precedents. Moderate.**
- **Location:** Table 2, "Any PFAS detected (this study)"; Discussion, "The rule needs no model".
- **Evidence:** I checked [40 CFR 141.24](https://www.law.cornell.edu/cfr/text/40/141.24) through the fetch tool; confirm the wording.
  - Detection of a listed organic contaminant in any sample starts quarterly monitoring ((h)(7)).
  - Detection of certain two-carbon solvents requires monitoring for vinyl chloride ((f)(11)(v)), so one compound already triggers testing for another.
  - Under [141.902](https://www.law.cornell.edu/cfr/text/40/141.902), one regulated PFAS at its trigger starts quarterly monitoring of all regulated PFAS.
  - Dong et al. 2023 ([doi](https://doi.org/10.1021/acsestwater.3c00134)) predicted each PFAS from others in California groundwater. The project's literature matrix calls it "Precedent for using co-occurrence", but the manuscript does not cite it.
- **Fix:** Add one sentence on these precedents, cite Dong et al., and claim only the measurement of the rule's benefit against equal-sized random follow-up. Remove "(this study)" from Table 2.

**6. The novelty sentence is tailored to our design and hides a mixed result. Moderate.**
- **Location:** Introduction: "or a follow-up rule whose miss rate is controlled and then checked on independent data".
- **Evidence:** The controlled rule is the model threshold, not the any-PFAS rule we recommend. The check partly failed: France gave 17.4% and 31.0% at PFOS targets of 10% and 20%, and left-out states exceeded the target in 5 of 6 cases. A reader will assume that the recommended rule is the controlled one and that control held.
- **Fix:** "To our knowledge, no study has measured nationally how often the first PFAS result at an entry point is contradicted, or tested follow-up rules against equal effort in independent programmes." Leave risk control for the Results, with its failures.

**7. "None reports" rests on records that were not read in full. Moderate.**
- **Location:** Introduction paragraph 3, refs. 22, 25–28.
- **Evidence:** The literature matrix gives "Registry record" as the basis for refs. 25–27 and "Abstract" for refs. 22 and 28. It calls ref. 26 the "Closest". That [Zenodo record](https://zenodo.org/records/25413179) lists sampling frequency, detection retention, site-level disagreement and regulatory screening outcomes, all near our question.
- **Fix:** Open the deposited code and data for refs. 25 and 26, and read refs. 22 and 28 in full. If that is not possible, add "as far as their public records show". Recheck all five just before submission.

**8. Yang et al. (ref. 24) is under-described. Minor.**
- **Location:** Introduction: "(71–73% of cases)".
- **Evidence:** The [article](https://www.mdpi.com/2305-6304/14/12/1126) also gives next-sample probabilities by the earlier result for PFHxA with PFPeA: 72.9% after both, 27–31% after one, and 1.9% after neither. This is a UCMR 5 precedent for our Supplementary Table 8. It does not analyse exceedances of the limit.
- **Fix:** Add "and that detection of one of a pair raises the chance of finding both in the next sample; exceedance of the limit was not examined".

**9. An unhedged claim of absence. Minor.**
- **Location:** Introduction: "national evidence… has been lacking".
- **Evidence:** I found no contrary study. However, EPA already publishes single results and location averages from UCMR 5 side by side ([Data Finder](https://www.epa.gov/dwucmr/fifth-unregulated-contaminant-monitoring-rule-data-finder)).
- **Fix:** "To our knowledge, no national study has measured how often…"; mention EPA's averages.

**10. Two small points. Minor.**
- Ref. 30 concerns *wastewater* treatment, but the text says "water treatment". Correct it.
- [Rizak & Hrudey 2006](https://doi.org/10.1021/es0520417) (search summary only seen) argues that false positives dominate when monitoring for rare hazards. Read it, then cite it beside ref. 8.

## 4. Checked and sound; not checked

**Sound**
- My searches found no published PFAS study that measures first-sample contradiction nationally, tests follow-up against equal random effort, or applies conformal risk control to drinking water. The core novelty for PFAS stands.
- Ref. 19 (Gao) used only first classifiable tests, so placing it with occurrence studies is right.
- Ref. 13 matches the summaries I found, and so does the Modesto part of ref. 43.
- Our trigger levels match 40 CFR 141.902.

**Not checked**
- Singer et al. (503), Lin (403), the Jogiya plan and Newton preprint (pages empty), and the full text of Cadwallader, Hall, Weber, Kharel and Mashhout.
- *Albuquerque:* summaries stress winter pumping and arsenic as well as idle wells. Check our sentence against the paper.
- Theses were searched only through general web queries.

## 5. Recommendation

**Major revision.** The PFAS findings appear new, but the closest precedent (Mailloux et al.) is absent and EPA's model and Steele et al. are not described accurately; all of this can be fixed in the text without new analysis.
