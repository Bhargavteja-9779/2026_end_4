<!-- Final check, cycle 1, associate editor role, 25 December 2026. AI-assisted internal review material, not peer review. -->

**Internal, AI-assisted editorial assessment. Not a review by the journal.**

## 1. Claim
At 97% of 26,098 US sites, first and later PFAS samples lead to the same decision. However, 22–25% of first PFOS or PFOA exceedances are not confirmed and 20–22% of later ones are missed. Where laboratories report only to 4 ng/L, following up any detected PFAS finds more later exceedances than equal random effort; where they report to 2 ng/L, the federal trigger does better in California, and a machine-learning gain does not transfer.

## 2. Comparison with accepted papers
I searched passages of these papers; I did not read them in full.

- **No. 6, Electrostatic fog harvesting, cross-study prediction** ([link](https://www.nature.com/articles/s41545-026-00680-6)). It presents "quantifying when cross-study transfer fails" as part of its value. Our negative model result is therefore publishable in kind, but here it is a side result.
- **No. 1, Failure risk of on-site wastewater systems** ([link](https://www.nature.com/articles/s41545-024-00417-3)). It rests on one US state, 70% validation accuracy and one clear message. Our testing is much stronger; our message is harder to state.
- **No. 12, Training caretakers to clean wells** ([link](https://www.nature.com/articles/s41545-024-00401-x)). It ends with a decision and a price (US$29 per DALY). We give visits and laboratory cost, but concede that the rule "does not fill a gap in the federal rule". Decision relevance is our weak side.
- **No. 19, Phosphate soft sensing and data leakage** ([link](https://www.nature.com/articles/s41545-026-00647-7)). It uses leakage-aware evaluation and reports alert burden. Our evaluation meets that standard.

**Editorial view.** The paper is in scope (monitoring of regulated parameters). Technical quality is above the profile's norm; conceptual advance is modest. As delivered, I would return it unreviewed because of the placeholders and the missing human verification. With those resolved, I would send it for review, as a borderline case.

## 3. Problems

### A. Fixable in the manuscript
I found no fatal or major problem that text changes alone can fix.

**1. Sensitivity results understated. Moderate; fix before the authors read it.**
- *Location:* Results, second section: "for single compounds in the five states, intervals reached zero in two sensitivity analyses". Also Discussion: "missed fewer exceedances than equal random follow-up in all four data sets".
- *Evidence:* `tables/Table_S7.csv`, column "Any PFAS minus random". Five states, PFOS, reaches zero in **three** analyses: below 4 as zero (−1.3 to 0.0), eight PFAS (−1.7 to 0.1), nine PFAS (−3.2 to 0.1). PFOA reaches zero in two. **France, PFOA**, also reaches zero with values below 4 as zero (−4.0 to 0.0), and the text does not say so.
- *Fix (Results):* "In sensitivity analyses, intervals reached zero for PFOS (three analyses) and PFOA (two) in the five states, and for PFOA in France with values below 4 ng/L as zero (Supplementary Table 7)."
- *Fix (Discussion):* after "all four data sets", add "though for single compounds in the five states, and for PFOA in France, not in every sensitivity analysis".

**2. Ambiguous cost sentence. Moderate.**
- *Location:* Results: "each site flagged costs $4,300 to $8,200".
- *Evidence:* the text gives 14 visits per later exceedance at $309 each, about $4,300. So the figure is per later exceedance found. One flagged site costs $309, or $582 with a blank. Read literally, the sentence is wrong by a factor of 14.
- *Fix:* "each later exceedance flagged costs $4,300 to $8,200 in laboratory fees".

**3. Abstract omits the weakest external result. Moderate.**
- *Location:* "This rule also beat random visits in California and France."
- *Evidence:* the section heading and the cover letter both add the five states ("less clearly", "clear only in Massachusetts"). The abstract does not.
- *Fix:* "This rule also beat random visits in California and France, less clearly in five states."
- *Word count:* the abstract has 150 words by my count, so five must go:
  - drop "Yet";
  - "every site" to "sites";
  - "accompanied by" to "with";
  - "Where laboratories report only to 4 ng/L" to "Where reports stop at 4 ng/L";
  - "from few samples" to "from few" is not advisable, so drop "also" instead.

**4. "Provisional" lacks its size. Moderate.**
- *Location:* last Discussion paragraph: "or a non-detect accompanied by other PFAS, as provisional".
- *Evidence:* in Supplementary Table 9, only 4–9% of such national sites later exceeded. After a first result of 4 to 6 ng/L, about 40% were not confirmed. The sentence treats the two as equal.
- *Fix:* "Treat a first result just above the limit (about 40% not confirmed up to 6 ng/L) as provisional, and a non-detect accompanied by other PFAS as a reason to sample sooner (4–9% later exceeded, against under 1% without)."

**5. UCMR 5 collection period differs from EPA's page. Moderate.**
- *Location:* Methods: "collected between January 2023 and June 2026".
- *Evidence:* EPA's [data page](https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule) gives sample collection as January 2023 through December 2025. `results/x_describe.json` has first samples up to 31 March 2026. A reviewer may suspect a date error.
- *Fix:* add "EPA gives December 2025 as the end of sampling; the file also holds [n] results with later dates, which we kept." Insert the count, and state whether leaving them out changes the main shares.

**6. "The median well varied little more over weeks than within a day". Minor to moderate.**
- *Evidence:* Supplementary Table 15. This holds only against same-day pairs with two analysis dates (8.4 against 7.7%; 8.6 against 6.4%). Against pairs with one date, variation about doubles or more (8.4 against 4.5%; 8.6 against 3.3%). For PFOA even the two-date difference excludes zero (2.2 points, 0.8 to 4.2; Supplementary Table 29).
- *Fix:* "the median well varied by 8 to 9% over weeks, against 6 to 8% within a day when analysed on two dates and 3 to 5% when analysed on one".

**7. One unfavourable model result appears only in the supplement. Minor.**
- *Evidence:* Supplementary Table 14. In California wells with all 13 PFAS measured, the model missed **more** PFOS exceedances than the rule (2.7 points, 0.7 to 5.1).
- *Fix:* add after "missed no fewer exceedances than the rule": "and missed more for PFOS where all 13 PFAS were measured (2.7, 0.7 to 5.1; exploratory)".

**8. Density. Moderate.**
- *Evidence:* the second Results section holds four rules, three programmes, costs, within-system gains, trigger tests and cut-offs. Many sentences carry four or more numbers.
- *Fix:* cut the 12 ng/L paragraph to one sentence with Supplementary Fig. 2. Cut the last sentence of the risk-control paragraph to a pointer. Keep every negative result.

**9. Minor points.**
- PFOS and PFOA use different symbols in Fig. 1b but only colour in Figs 2c, 3 and 4. Use circles and squares throughout.
- About half of PDF page 9 is blank before Fig. 4.
- Cover letter: "finds one later exceedance for every 14 visits" should say "one further later exceedance", because sites already above the limit are not counted.

### B. Only the authors can fix

**10. Human responsibility. Fatal if unresolved.**
- *Evidence:* Methods say the language model proposed the design, wrote and ran all code, interpreted results and drafted the text. `author_verification.md` records only that an unnamed author read some outputs and chose some wording. No source is recorded as read, and no check as run by a person. The saved publisher policy lists as "Not permitted" cases where "Author, reviewer or editorial responsibility has been delegated to AI". Disclosure does not cure this.
- *Fix:* complete the record, rerun the checks, read references 11, 14–19, 26–33, 40 and 41, change what they disagree with, then write a true statement by initials.

**11. Deposit. Major.** Data and code links and licences are missing. The protocol-order claim rests only on the commit history, so that must be deposited too. Save the raw input files first: the submission guide says some exist only in temporary storage.

**12. Declarations.** Authors, affiliations, funding, contributions, competing interests, originality statement and any fee-waiver request.

**13. Currency.** On the day of submission, check whether both EPA proposals of May 2026 are still proposals, and search again for overlapping work on UCMR 5.

## 4. Checked
**Sound:**
- Recomputed from the published counts: 97% and 94%; 35% and 38%; visits per exceedance and cost range; the falls from above 12 to below 4 ng/L; "about 40% lower" and "under a third".
- Text agrees with Tables 1 and 2 and Supplementary Tables 1–9, 11–16, 19, 24 and 28 at the places I compared, except as listed above.
- Trigger levels, use of values as reported, and quarterly sampling unless all results are below the trigger agree with [40 CFR 141.902](https://www.law.cornell.edu/cfr/text/40/141.902).
- The August 2026 release date agrees with EPA.
- Title (11 words), abstract length, Discussion without subheadings and number of references (57) fit the guidelines.
- The cover letter is candid about the overlapping deposit and the negative results.

**Not checked:** raw data and code were not run; the cited papers, including the overlapping Zenodo deposit, were not opened. One quick web search found no published study of first against later UCMR 5 samples; one possibly relevant thesis page ([link](https://escholarship.org/uc/item/4379v4dm)) returned an error.

**Independence:** two broad searches returned file names from `reviews/`, and one showed a single line of an earlier review about an EPA data definition. I did not open or use it.

## 5. Verdict
**Ready for the authors' own review:** yes, after fixes 1 to 5, which are short. **Ready to submit:** no, until items 10 to 12 are done.

**Points that decide the outcome:**
- whether "first samples are often contradicted" counts as an advance over regression to the mean and the arsenic precedent;
- whether the rule changes any real decision;
- whether named people can answer for the work.

**Rejection risks that no revision can remove:**
1. **Modest conceptual advance.** Disagreement near a limit is expected, and a public deposit already overlaps with part of the first finding.
2. **Narrow use.** Under the federal rule the any-PFAS rule only changes the order of sampling. Where reporting limits are low, the existing trigger does better in California.
3. **Weak outcome.** 74% of national sites have one later sample, so "not confirmed" often means that two samples disagree.
4. **No direct evidence of cause.** Correlations of 0.19–0.29, and no pumping or water-level records.
5. **Process.** Eleven protocols in four days, unregistered, with almost all the work done by a language model. Some editors or reviewers may decline on that ground even with full disclosure.

**Recommendation: major revision** (the decision I would expect if reports were in, with a real chance of rejection for limited conceptual advance). The analysis is careful and candid, but its novelty and practical consequence are limited, and human responsibility is not yet shown.
