<!-- Response to review 07, 25 December 2026. AI-assisted internal review material, not peer review. -->

**Response to internal review 7** (paths under /home/user/2026_end_4/Target_Journal_Submission/)

No new analysis was run. Every number still comes from saved results through placeholders. Nothing is committed.

**1. Crowded paragraphs. Accepted; the length targets were not fully met.**
- Results fell from 4,216 to 3,497 words with captions and tables (about 3,300 asked). Discussion fell from 1,221 to 1,063 (about 1,000), Introduction from 933 to 740 and Methods from 3,250 to 3,092.
- I stopped there to keep the failed planned tests, the limits and wording fixed by protocol 10.
- Texts A–E were used as a base, with these corrections:
  - **E, "failed elsewhere" is not right.** National thresholds met all three targets for PFOA in France and failed only for PFOS (17.4% at a 10% target). They also failed on average across left-out states.
  - **E, "came close in California wells"** now reads: met all targets except PFOS at 5% (5.4%) (`x_risk_transport.csv`, `x_france_risk.csv`).
  - **E, "single draws ranged from 1 to 21%"** is the 5th–95th percentile, so it now reads "the middle 90% of random draws".
  - **C, "varied little more"** was true for PFOA only. For PFOS the text says "no more".

**2. Two sets of rates for one rule. Accepted.** The third Results section now opens with the two reasons. I dropped "slightly", because random follow-up for PFOA in California differs by two points (8.5 against 10.6%).

**3. Trigger qualifier. Accepted.** Discussion, section heading and cover letter are corrected.

**4. Two series joined as one. Accepted.** Both ends now come from Fig. 4a: about 10% within 45 days, and 26–28% after more than four years (`x_estimates.json`). Fig. 4a is in %.

**5. Abstract and title. Partly accepted.**
- The abstract is rewritten and has 150 words by the build's count. It says which shares were contradicted and which were missed.
- The approved "(usually one)" is now "usually by one sample". This holds for 222 of 375 PFOS and 261 of 397 PFOA contradictions (`x_baseline.json`) and is asserted in the build.
- Title kept: "uncertain guides to later exceedances" covers both a first exceedance that is not followed by one and an exceedance that is missed.

**6. Terms. Accepted.** "Site" is defined at the end of the Introduction. "First sample" and "percentage points" are used throughout, and a new test checks this.

**7. Figures. Accepted.**
- All 11 figures are redrawn. The plotting code now stops if any text is below about 6 pt at placed size.
- Models are black and grey, the sibling symbol is gone, and Fig. 4 has the new title and axis labels.
- Fig. 3c is now Supplementary Fig. 4e. Code names are replaced by words.
- I viewed the figures at print size and fixed overlapping labels in Supplementary Figs 2, 3, 5 and 6.

**8. Introduction. Accepted.** It has fewer rule details, the European limit is included, and preprints and deposits are summarised.

**9. Methods. Accepted.** New Supplementary Table 25 lists the ten protocols: what was known, tests planned and status. Data sets are now Table 26 and planned tests Table 27. The two data errors stay in Methods; smaller corrections, with old and new values, are in the note to Table 25.

**10. 12 ng/L trigger. Accepted.** Shortened. The proposal is now described as a two-year exemption with interim control measures, checked against the saved Federal Register text.

**11. Placeholders.** Left for the authors.

**Out-of-date journal profile.** Correct, but I did not edit it.

**Errors I found in our own earlier text, now corrected**
- "Five other states gave broadly similar rates" was wrong. Not confirmed was similar for PFOS (22%) but lower for PFOA (17 against 25%), and missed was 9% against 20–22%.
- "All California wells gave similar shares" holds only for the share not confirmed.
- The review of 423 studies (reference 35) covers wastewater treatment, not water treatment.
- "Elsewhere" before the Modesto example was dropped, because Modesto is in California.
- The cover letter now limits "protocols fixed before we looked" to California and France, and calls the any-result trigger one reading of EPA's proposal.

**Removed from the main text, and where it is now**

| Item | Now in |
|---|---|
| Last row of Table 1; national one- against two-sample values; median span | Supp. Table 15 |
| No later reportable result (36%, 27%) | Note, Supp. Table 1 |
| Weighted percentages | Supp. Tables 10, 11 |
| Shares sampled again (85/62%, 50/28%) | Note, Supp. Table 11 |
| Either-compound results, sites found per extra site | Supp. Table 10 |
| Value of low limits (9.7 to 5.4% and others) | Note, Supp. Table 19 |
| Cut-off results in random halves | Note, Supp. Table 8 |
| Median-well and one-method values | Supp. Table 13 |
| Direction shares (9%, 4%) | Note, Supp. Table 14 |
| Model in wells with all 13 PFAS | Supp. Table 12 |
| Restricted-model estimates by data set | Supp. Table 18 |
| Threshold results for California (5.4, 9.3, 15.5%) and France at 20% (31.0%) | Note, Supp. Table 23 |
| Workloads at 5 and 20% targets | Supp. Table 21, Supp. Fig. 4 |
| Predictor contributions (52%, 59%) | Legend, Supp. Fig. 2 |
| Range by region | Supp. Table 24 |
| French contradictions at equal concentrations | Note, Supp. Table 2 |
| Share with four or more PFAS not measured (36%, 97%) | Methods |
| Superseded values | Note, Supp. Table 25 |

**Dropped entirely:**
- the Albuquerque example
- the vinyl chloride precedent (40 CFR 141.24)
- details of single preprints and some details of the federal rule
- the Discussion sentence that nitrate is not yet a prompt for testing (the failed test stays in Results)
- nitrate in the abstract

**Files changed**
- `manuscript/`: `manuscript.md`, `build.py`, `cover_letter.md`, `submission_guide.md`, `author_verification.md` (reference numbers, pointers and wording of terms; author log and decisions untouched), and the built files
- `code/`: `src/figures.py`, `tests/test_manuscript.py`, `README.md`
- All of `figures/`; most of `tables/`, with new `Table_S27.csv`; the built supplement

**Experiments:** none. Only figures, tables and documents were rebuilt.

**Tests:** 52 passed. Three are new: terms and labels, the explanation of the two sets of rates, and the protocol table. Several older checks were changed on purpose, because their facts were reworded or moved to the supplement. The checks for the vinyl chloride rule and for nitrate in the abstract went with that text. The manuscript (25 pages), supplement and cover letter PDFs were made.

**For the coordinator:** author-approved wording changed in one place, "usually by one sample" (point 5). "A plausible cause is" and the sentences on EPA's proposal to remove trigger levels are kept.

**Not resolved**
- Results is about 200 words and Discussion about 60 words over target.
- The authors' placeholders are still open.
- The journal profile still has old counts.

## Added by the coordinator after checking

- Reference 35: the wording "machine learning in water treatment" was restored. The title says "wastewater treatment", but its authors write that records "were screened for water-treatment ML relevance".
- The journal profile now shows the current length and numbers of figures.
- The whole main text was read once from start to end, and the pages with figures and tables were viewed.
