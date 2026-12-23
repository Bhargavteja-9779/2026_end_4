# Benchmark against papers in npj Clean Water

Date: 23 December 2026. About 20 full texts from the journal were read or measured, mainly data-driven and monitoring studies. Figure and reference counts were measured; words such as "common" are impressions, not counts. The comparison was made by the AI system that wrote the paper, so an independent reader should check it. No referee reports were available, so what referees asked for is not known.

| Feature | Comparable papers | This paper before | This paper now |
|---|---|---|---|
| Main figures | 3 to 9, mostly 5 to 8 | 5 | 8 |
| References | about 33 to 71, a few above 100 | 42 | 60 |
| Independent data from another programme | rare; 18% of 423 wastewater machine-learning studies had external or future-period validation (review by Jiang et al. 2026) | none | three sources: six US states and France |
| Protocol fixed before the external test | not noticed in the papers read | national part only | national, California, France and mechanism |
| Uncertainty intervals | 8.5% of the same 423 studies | yes | yes |
| Public code and data | 7.3% and 13.2% of those studies | yes | yes |
| Explanation of the model | common (SHAP or ablation) | ablation | ablation and SHAP |
| Map or geography | common | none | state map |
| People affected | sometimes | none | yes |
| Cost or effort | sometimes | workload only | visits and laboratory cost per exceedance found |
| Negative results stated | uncommon | yes | yes, including a model gain that did not transfer |

## Closest papers

| Paper | Strength | How this paper compares |
|---|---|---|
| Nathaniel et al. 2024, septic system failure in Georgia (npj Clean Water 7, 126) | Hierarchical model that shows drivers; 70% validation accuracy; no measured outcomes to test predictions in other states | Weaker on physical drivers (now partly addressed), stronger on independent testing |
| Ambel et al. 2023, drinking water quality in Ethiopia (6, 63) | Clear public health use; accuracy 88.5% | Similar in policy use; here with independent data |
| Wang et al. 2026, review of AI in water regulation (9, 33) | Finds that only 18% of studies address assurance | This paper supplies the kind of test the review asks for |
| Jiang et al. 2026, evidence standards (9, 55) | Sets out what good evidence looks like | Meets external validation, uncertainty, code and data |

## Where it is still weaker

- It shows that PFAS changes with nitrate and salts, which points to changing water, but it has no pumping or water-level data to prove the cause.
- The data come from two high-income countries.
- No laboratory or field work was done; everything comes from public records.
- The proposed statistical model gave no gain, so the technical novelty lies in the test and the rule, not in an algorithm.

Being stronger than many published papers on testing and openness does not ensure acceptance. Editors also judge novelty and breadth of interest.
