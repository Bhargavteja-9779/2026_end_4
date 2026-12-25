<!-- Round 10, associate editor role, 25 December 2026. AI-assisted internal review material, not peer review. -->

**Internal, AI-assisted editorial assessment. Not from the journal or any of its editors.**

## 1. Claim
In 26,098 US sites, 22–25% of first PFOS or PFOA exceedances are not confirmed later, and 20–22% of later exceedances are missed by the first sample. Where laboratories report only to 4 ng/L, following up any detected PFAS finds more missed exceedances than equal random effort. A 2 ng/L trigger does better in California, and a machine-learning gain does not transfer.

## Decisions
**Desk decision today:** returned without review. There are no authors, no repository and no demonstrable human responsibility (problem 1).

**Desk decision once that is met:** send to review, but it is borderline.
- *For:* clear scope fit (monitoring of regulated and emerging contaminants), a national data set, tests in other programmes, openly reported null results.
- *Against:* modest conceptual advance, a US-rule focus, and very dense text.

**Likely decision after review:** major revision, with a real risk of rejection. The strongest reasons for rejection would be:
1. **Expected finding.** Results near a limit cross it. The arsenic precedent (ref. 11) and a December 2026 deposit (ref. 32) overlap.
2. **Narrow use.** By the paper's own account, the rule "does not fill a gap in the federal rule". The existing trigger beats it in California, and only 814 of 10,228 systems could use it internally.
3. **Weak reference outcome.** 74% of sites have one later sample, so "missed" often means that two samples differ.

## 2. Comparison with accepted papers
- **No. 6, Electrostatic fog harvesting, cross-study prediction** ([link](https://www.nature.com/articles/s41545-026-00680-6)). Its abstract gives large cross-study errors and the limits of zero-shot transfer as a main result. So the failed transfer here is publishable. But that paper asks one question; this one asks about six.
- **No. 1, Inferring failure risk of on-site wastewater systems** ([link](https://www.nature.com/articles/s41545-024-00417-3)). One US state and one model with a gain. Per the profile it has no outside ground truth. US-only public data are therefore acceptable, and external testing here is stronger. Its message is easier to state.
- **No. 19, Phosphate soft sensing and data leakage** ([link](https://www.nature.com/articles/s41545-026-00647-7)). It turns model skill into alert burden. This paper's "one for every 14 visits, against 58 at random" is the same kind of result and deserves more prominence than average precision.
- **No. 12, Training caretakers to clean wells** ([link](https://www.nature.com/articles/s41545-024-00401-x)). One action with one cost-effectiveness result. Here the better option (reporting to 2 ng/L) is unpriced, which the paper admits.

## 3. Problems

**1. Human responsibility is not shown.**
- *Location:* Methods, "[Authors to add…]"; `author_verification.md`.
- *Evidence:* The "Agrees?" columns and sections B and C are blank. The log says an unnamed author read AI-run output for some items; no source or Methods reading is recorded. The saved AI policy requires that human judgement be "demonstrable" and prohibits delegated author responsibility.
- *Severity:* **fatal as it stands**; authors only.
- *Fix:* Named authors complete the record, change what they disagree with, and write the statement themselves. No rewording by an AI can cure this.

**2. The overall agreement rate is missing, so title, headings and practice 1 read too strongly.**
- *Location:* title; heading "First samples often disagree with later ones"; "A single PFAS result is an uncertain guide"; "treat a first result as provisional".
- *Evidence:* From Supplementary Table 3, first and later decisions differ at (375+322)/26,098 = 2.7% of sites for PFOS and (397+333)/26,095 = 2.8% for PFOA. About 97% agree. The main text gives no such national figure. A non-detect with no other PFAS is followed by an exceedance in 0.6–0.8% of cases.
- *Severity:* **major**, easily fixed.
- *Fix:*
  - State the 97% in the abstract, the first Results section and the Discussion.
  - Change the heading to "First exceedances are often not confirmed".
  - Change practice 1 to "treat a first result near the limit, or a non-detect accompanied by other PFAS, as provisional".

**3. The decision studied is not the one the US rule makes.**
- *Location:* abstract, "from few samples"; Introduction, "two or four initial samples"; Discussion, "All initial samples are required whatever the first one shows".
- *Evidence:* The headline rates concern one sample. The cover letter says decisions rest on "two to four samples". The two-sample result (not confirmed 35% to 23% for PFOS; missed 21% to 26%) is at the end of the third Results subsection after the rules, and absent from the Discussion.
- *Severity:* **major**.
- *Fix:* Say in one Introduction sentence who acts on one result (ordering, early action, places without a trigger). Move the two-sample result to the first Results section and discuss it. No new analysis is needed.

**4. Too many stories.**
- *Location:* all of Results; Methods; Supplement (28 tables, 7 figures).
- *Evidence:* Results cover disagreement, rules, external tests, chemistry, laboratory variation, nine models, risk control and the 12 ng/L trigger. The profile's own target for Results is 3,300 words, against about 4,200.
- *Severity:* **major** for an editor.
- *Fix:* see "What to cut".

**5. French disagreement is under-reported.**
- *Location:* Discussion, first paragraph.
- *Evidence:* It compares national, five-state and Californian rates but omits France, which is higher (33% and 30% not confirmed; 31% of PFOS missed; Table 1). At equal concentrations France is 18 percentage points above the national share for both compounds. That appears only in Supplementary Table 2, while the matching Californian comparison is in the main text.
- *Severity:* **moderate**.
- *Fix:* Add one sentence to Results and one to the Discussion, with the caveat on distributed water and changes in supply.

**6. "The rule holds in other monitoring programmes" is too broad.**
- *Evidence:* In the five states the gain was clear only in Massachusetts. There was no clear gain within systems, and single-compound intervals reach zero with values below 4 ng/L as zero (Supplementary Table 6). The planned tests used the weaker baseline.
- *Severity:* **moderate**.
- *Fix:* "The rule beat random follow-up in California and France, less clearly in five states".

**7. "Our results thus support the federal trigger levels" is broader than the evidence.**
- *Evidence:* Only California shows a clear gain at similar workload. The five states needed 42% follow-up against 34%, and France is unclear. The preceding sentences say so; the conclusion and practice 2 do not.
- *Severity:* **moderate**.
- *Fix:* "In California, at similar workload, our results support…". Add "where affordable; we did not price this" to practice 2.

**8. Practice 3 rests on little.**
- *Location:* "define triggers so that they do not depend on how often a system is sampled".
- *Evidence:* It rests on one short exploratory section and one of two readings of a proposal, and is not in the abstract. That an any-result trigger fires more often with more samples is arithmetic; only its size is new. "Penalises frequent sampling" is a value judgement, since extra samples also find real peaks.
- *Severity:* **moderate**.
- *Fix:* Drop it as a headline practice. Keep two sentences and Supplementary Fig. 6.

**9. The abstract is not readable outside the field.**
- *Evidence:* "PFOA or PFOS detections plus random sites to equal workload", "favoured this rule over weaker baselines" and "any gain from other PFAS is unresolved" need the paper to be understood. There is no closing implication.
- *Severity:* **moderate**.
- *Fix:*
  - Add the 97%.
  - Write "the same number of visits, partly at random, missed 13–14%".
  - Remove the "unresolved" clause (it stays in Results and Discussion).
  - End with the revised practice 1.
  - Keep the lower Californian rates and the failed transfer.

**10. "Protocols written in advance" will be challenged.**
- *Evidence:* Supplementary Table 25 dates all eleven protocols to 22–25 December 2026, four of them on 23 December. Methods admits there was no registration but not the four-day span.
- *Severity:* **moderate**.
- *Fix:* Give the dates in Methods. In the cover letter add "recorded in version control, not registered".

**11. The cover letter's importance claim is loose.**
- *Location:* "systems in which the first samples missed every later exceedance serve about 9 million people".
- *Evidence:* Supplementary Fig. 1 notes that an affected site may supply only part of a system. Most sites had one later sample.
- *Severity:* **minor**.
- *Fix:* Add both qualifiers, or use the 14-against-58 visits result.

**12. A peer-reviewed study of the same data is not cited.**
- *Evidence:* Beutel-DePrano, Song and Liu, [Occurrence of PFAS chemicals in public drinking water systems in the United States](https://escholarship.org/content/qt4379v4dm/qt4379v4dm.pdf) (2026, doi 10.1039/d6ew00586a). I read the article: it covers occurrence and geography, not repeat samples, so novelty is unaffected.
- *Severity:* **minor**.
- *Fix:* Cite it with refs. 26–30.

## What to cut (keep every planned null result in Supplementary Table 27)
- **Risk-control paragraph:** three sentences (worked nationally; failed for PFOS in France and across left-out states; local calibration raised follow-up to 51%).
- **Nine-model comparison:** one paragraph. Keep that the proposed model gave no gain. Replace the displayed likelihood by a sentence and the code link; do not move it to a Supplementary Methods section, which the journal does not allow.
- **Same-day laboratory pairs:** two sentences plus Supplementary Table 13.
- **Nitrate as a prompt, season and trend:** one sentence each.
- **Fig. 1a:** remove or simplify. "Compared on held-out systems, states and dates" is unexplained and concerns only the models.
- **Table 2:** keep National and California in the main text; move France and the five states to the Supplement, with their mixed result stated in the text.
- **Supplementary captions:** several (Tables 2, 10, 13, 25) carry results and methods. Shorten them.

## What blocks submission today

| Only the authors | Fixable in the manuscript |
|---|---|
| Problem 1: real checking, AI statement, model versions and dates | Problems 2–12 and the cuts |
| Names, affiliations, contributions, funding, competing interests | Cover letter wording |
| Repository, licences, persistent link, full commit history | |
| Rescue of input files: the guide says some exist only in a temporary folder | |
| Reading refs. 11 and 26–32; status of both EPA proposals on the day of submission | |
| Fee or waiver request at submission | |

## 4. Checked and not checked
**Sound:**
- Abstract numbers agree with Tables 1 and 2 and Supplementary Tables 2 and 6.
- "Gains came mostly from finding affected systems" fits 2.1 of 5.0 points remaining within systems.
- The Discussion's Californian ratios and the 7% and 14% falls from above 12 ng/L are correct.
- The failed transfer and the null results are reported honestly, and the cause is worded cautiously.
- Figures are legible and avoid red and green together.

**Not checked:**
- I did not run code or recompute from raw data.
- The [Zenodo page of ref. 32](https://zenodo.org/records/25413180) (19 December 2026) shows no results, so I could not confirm the 36% and 43%.
- My search found no final EPA rule, only the May 2026 proposals, but its results stop in mid-2026.
- I read comparison papers 1, 6, 12 and 19 only in part, and relied on the profile for the rest.

## 5. Recommendation
**Major revision.** The evidence is careful and largely honest, but the headline lacks its 97% context, the practical niche is narrow, the paper tells too many stories, and it cannot be submitted until named authors have verified it and taken responsibility.
