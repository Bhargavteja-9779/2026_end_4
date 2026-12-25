# Literature matrix and novelty map

Compiled on 22 December 2026, extended on 23, 24 and 25 December 2026. "Basis" says what was read. Searches covered Crossref, OpenAlex, DataCite, OSF and the web. No patent search was made, and work that is not indexed could have been missed.

| Work | Data | What it does | Relation to this study | Basis |
|---|---|---|---|---|
| Mailloux et al. 2021, Groundwater | Arsenic, repeat samples of 6,273 New Jersey, 2,174 USGS and 391 Bangladesh wells | Chance of later exceeding a limit from the current concentration; yearly tests above half the limit | **Closest precedent in method.** Other contaminant, one direction of change, rule checked on part of the same data, no comparison with random follow-up | Full text |
| Ayotte et al. 2015, STOTEN | Arsenic, 1,245 wells sampled twice | Relates change to redox and major ions, and possibly to water levels and pumping | Precedent for the nitrate argument | Abstract |
| Rizak & Hrudey 2006, ES&T | Survey of professionals | Overconfidence in single monitoring results | Background | Abstract |
| Hu et al. 2021, ES&T Letters | New Hampshire private wells, 790 sampled more than once | Mean coefficient of variation below 25%, read as low variability | Same size of variation as ours; opposite emphasis | Supporting Information |
| Kosiarski et al. 2025, J. Environ. Manage. | Pennsylvania, 13 wells re-sampled | Concentrations changed significantly between samplings | Local evidence of the problem | Abstract |
| Yang et al. 2026, Toxics | UCMR 5 | Next-sample detection of pairs: 73% after both, 27 to 31% after one, 2% after neither (PFHxA and PFPeA) | Precedent for our table of first result and other PFAS; exceedances not examined | Full text searched |
| Tokranov et al. 2024, Science | US groundwater | Boosting model of PFAS occurrence at supply depth | Predicts places, not later results from a first result | Abstract |
| Dong et al. 2023, ACS ES&T Water | California wells | Predicts 35 PFAS; correlations between compounds improve the prediction | Precedent for using co-occurrence; cited | Abstract |
| Barton et al. 2024, JESEE | Colorado | Risk map to set sampling priorities | Prioritises unsampled places | Abstract |
| Wang et al. 2026, Environ. Pollut. | Groundwater records 2001 to 2019 | Compares tree ensembles for occurrence | Same model family, different question | Abstract |
| Khanal & Elbakidze 2024, PLOS ONE | UCMR 3 | Hot spots and correlates of PFAS | Explains occurrence | Abstract |
| Cadwallader et al. 2022, AWWA Water Sci. | UCMR 3 and state data | Hierarchical Bayesian national occurrence; correlated PFAS | Our random-effects model is not new; credited | Abstract |
| EPA technical support document 2024 | UCMR 3 and state data | Extends that model for the rule; within-system variation | Credited | Full text searched |
| Hall et al. 2023, STOTEN | Pittsboro, NC, n = 49 | Tap water changed between two sampling times; authors warn that infrequent sampling may not be enough to detect contamination (section 3.2) | Local evidence of the problem | Abstract; passages of the full text (PMC10529814), read through an automated page reader |
| Weber et al. 2026, Environ. Sci. Eur. | Two rivers | Monthly grab samples misjudge PFAS means | Same problem in rivers | Abstract |
| Lin 2026, ChemRxiv | Simulation and UCMR 5 | How substitution of non-detects changes the verdict | **Close.** Censoring angle left to this work | Abstract |
| Ghassemi & Hajizadegan 2026, Zenodo | UCMR 5 and SDWIS | Eligibility for triennial monitoring under censoring; variation between repeat samples at most 120 days apart (log-scale standard deviation at 2 to 20 ng/L: Massachusetts 0.18 to 0.28, Wisconsin 0.37 to 0.43) | **Close.** Same data, different decision; no test of first samples against later ones or of follow-up rules | Manuscript in the deposit read in full, supplement searched |
| Mashhout 2026, Zenodo | UCMR 3 and UCMR 5 | Sampling frequency, detection retention, site-level disagreement between designs | **Closest, and overlaps with our first question.** Reports the share of points at or above 4 ng/L in any round that the first round missed (four rounds: PFOS 36%, PFOA 43%; two rounds, groundwater: 17% each). Counts the first round within the outcome; no result on contradicted first exceedances, follow-up rules or random effort | Main code, README and result tables read; the deposit holds no manuscript |
| Jiang et al. 2026, npj Clean Water | 423 studies of machine learning in water treatment; six plants | Comment with an evidence map: validation on future or external data in 18.2% | Supports the need for external tests | Full text searched |
| Jogiya 2026, OSF plan | UCMR 5, SDWIS, seven states | Question 6: how sure a flag is with 2 or 4 samples | **Close.** Planned; no results seen | Registry record |
| Beutel-DePrano, Song & Liu 2026, Environ. Sci. Water Res. Technol. | UCMR 5 as of January 2026, 10,297 systems | Occurrence, concentrations, geography and source water; averages of the samples of a facility | Background. No repeat-sample comparison | Full text (added after review 10) |
| Singer, Sankary & Pagilla 2026, Environ. Monit. Assess. | UCMR 5 and earlier rounds, 10,777 systems | Counts exceedances and people served; says many exceedances stay undetected because of low sample quality and infrequent sampling | **Close.** States the problem; no repeat-sample test, follow-up rule or external data | Abstract |
| Gao et al. 2026, Water | California public supply wells | Occurrence model with spatial and temporal validation, aware of reporting limits | Same wells, different question (where PFAS occur) | Title and record |
| Smalling et al. 2023; Bradley et al. 2025 | US tap water; one island community | Report limited variation over time at the few sites revisited | Contrary evidence, cited and discussed | Abstract |
| Steele et al. 2018, Toxics | Two military sites | Three wells at one site above the advisory level in one or two of eight months; for these wells the authors warn about random variation in a single annual measurement; from the data of the other site (Pease) they judged monthly sampling not useful | Small-scale precedent that supports our question; the view on monthly sampling rests on the other site | Full text searched |

## What is claimed as new, and what is not

| Element | Claimed as new? |
|---|---|
| How often a first exceedance is contradicted by later samples, nationally | Yes, "to our knowledge" |
| How often a first sample misses points that reach 4 ng/L | Only in part: Mashhout 2026 reports a closely related share. Ours is judged by later samples alone and against the limit |
| Any-PFAS follow-up rule measured against equal random effort, then confirmed on independent data | Yes; exploratory nationally, confirmatory in California |
| Evidence that a model gain over a simple rule does not transfer | Yes, for this decision |
| Split between same-day and between-date variation at the scale of the limit | Yes, "to our knowledge"; wide scatter over time was already reported (Steele et al. 2018) |
| Conformal risk control applied to follow-up, checked in unseen states and later periods | Yes, as an application; the method is not ours |
| Size of the sampling-frequency effect on the proposed 12 ng/L trigger | Yes; its direction follows from the definition |
| Asking how far one test can be trusted, or a trigger at half the limit | No: Mailloux et al. 2021 did both for arsenic |
| Letting one detection prompt wider testing | No: 40 CFR 141.24 and 141.902 already do |
| Size of variation between repeat PFAS samples | No: similar values in Hu et al. 2021 and Ghassemi & Hajizadegan 2026 |
| Regression to the mean, PFAS co-occurrence, censored random effects, boosting | No |
| CRE-informed boosting | It gave no gain and is reported as a negative result |
