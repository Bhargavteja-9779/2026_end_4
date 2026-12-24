# Literature matrix and novelty map

Compiled on 22 December 2026, extended on 23 December 2026. "Basis" says what was read. Searches covered Crossref, OpenAlex, DataCite, OSF and the web. No patent search was made, and work that is not indexed could have been missed.

| Work | Data | What it does | Relation to this study | Basis |
|---|---|---|---|---|
| Tokranov et al. 2024, Science | US groundwater | Boosting model of PFAS occurrence at supply depth | Predicts places, not later results from a first result | Abstract |
| Dong et al. 2023, ACS ES&T Water | California wells | Predicts 35 PFAS; shows that compounds are correlated | Precedent for using co-occurrence | Abstract |
| Barton et al. 2024, JESEE | Colorado | Risk map to set sampling priorities | Prioritises unsampled places | Abstract |
| Wang et al. 2026, Environ. Pollut. | Groundwater records 2001 to 2019 | Compares tree ensembles for occurrence | Same model family, different question | Abstract |
| Khanal & Elbakidze 2024, PLOS ONE | UCMR 3 | Hot spots and correlates of PFAS | Explains occurrence | Abstract |
| Cadwallader et al. 2022, AWWA Water Sci. | UCMR 3 and state data | Hierarchical Bayesian national occurrence; correlated PFAS | Our random-effects model is not new; credited | Abstract |
| EPA technical support document 2024 | UCMR 3 and state data | Extends that model for the rule; within-system variation | Credited | Full text searched |
| Hall et al. 2023, STOTEN | Pittsboro, NC, n = 49 | Tap water changed between two sampling times | Local evidence of the problem | Abstract |
| Weber et al. 2026, Environ. Sci. Eur. | Two rivers | Monthly grab samples misjudge PFAS means | Same problem in rivers | Abstract |
| Lin 2026, ChemRxiv | Simulation and UCMR 5 | How substitution of non-detects changes the verdict | **Close.** Censoring angle left to this work | Abstract |
| Ghassemi & Hajizadegan 2026, Zenodo | UCMR 5 and SDWIS | Eligibility for triennial monitoring under censoring | **Close.** Same data, different decision | Registry record |
| Mashhout 2026, Zenodo | UCMR 3 and UCMR 5 | Sampling frequency, detection retention, site-level disagreement between designs | **Closest.** Describes designs; the record mentions no held-out prediction or risk control | Registry record |
| Jogiya 2026, OSF plan | UCMR 5, SDWIS, seven states | Question 6: how sure a flag is with 2 or 4 samples | **Close.** Planned; no results seen | Registry record |
| Singer, Sankary & Pagilla 2026, Environ. Monit. Assess. | UCMR 5 and earlier rounds, 10,777 systems | Counts exceedances and people served; says many exceedances stay undetected because of low sample quality and infrequent sampling | **Close.** States the problem; no repeat-sample test, follow-up rule or external data | Abstract |
| Gao et al. 2026, Water | California public supply wells | Occurrence model with spatial and temporal validation, aware of reporting limits | Same wells, different question (where PFAS occur) | Title and record |
| Smalling et al. 2023; Bradley et al. 2025 | US tap water; one island community | Report limited variation over time at the few sites revisited | Contrary evidence, cited and discussed | Abstract |
| Steele et al. 2018, Toxics | Two military sites | Wide monthly scatter in groundwater | Supports the variation result | Abstract |

## What is claimed as new, and what is not

| Element | Claimed as new? |
|---|---|
| Held-out test of whether the first sample predicts the later-sample decision, nationally | Yes, "to our knowledge" |
| Any-PFAS follow-up rule measured against equal random effort, then confirmed on independent data | Yes; exploratory nationally, confirmatory in California |
| Evidence that a model gain over a simple rule does not transfer | Yes, for this decision |
| Split between same-day and between-date variation at the scale of the limit | Yes, "to our knowledge"; wide scatter over time was already reported (Steele et al. 2018) |
| Conformal risk control applied to follow-up, checked in unseen states and later periods | Yes, as an application; the method is not ours |
| Size of the sampling-frequency effect on the proposed 12 ng/L trigger | Yes; its direction follows from the definition |
| Regression to the mean, PFAS co-occurrence, censored random effects, boosting | No |
| CRE-informed boosting | It gave no gain and is reported as a negative result |
