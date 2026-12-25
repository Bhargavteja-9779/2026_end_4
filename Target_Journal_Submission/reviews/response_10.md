<!-- Response to review 10, 25 December 2026. AI-assisted internal review material, not peer review. -->

# Response to review 10 (associate editor role)

Paths are relative to `/home/user/2026_end_4/Target_Journal_Submission/`. No new analysis and no new protocol. Nothing is committed.

## Point by point

**1. Human responsibility not shown. Accepted; only the authors can fix it.** All placeholders stay. Authors' cells in `manuscript/author_verification.md` are blank. No human check is implied.

**2. Overall agreement missing. Accepted.** The share was added after review 10. It restates counts that were already saved, and Methods says so. A separate recalculation from the raw EPA file gives the same national shares, though the same language model wrote both programs. All numbers are in `results/x_agreement.json`.

| Data | PFOS | PFOA |
|---|---|---|
| National | 97.3% (697 of 26,098 differ) | 97.2% (730 of 26,095) |
| California wells, all | 97.0% | 96.5% |
| California wells, four quarters | 94.2% | 94.0% |
| France | 96.0% | 98.1% |
| Five states | 94.3% | 93.4% |

- **Why it is high:** at 92% (PFOS) and 93% (PFOA) of national sites, neither result was above the limit, nearly always after a first non-detect. Calling every site below the limit would be right at 94%.
- **Where it matters:** among sites with an exceedance in either sample, 35% (PFOS) and 38% (PFOA) changed.
- The share and its reason are in the abstract, first Results section, Discussion and cover letter. It also has new columns in Table 1. Fig. 1a now shows the counts.
- Heading and practice 1 changed as proposed.
- **Title kept.** It speaks of exceedances, so it is not false. An alternative for the author: "First PFAS exceedances in drinking water are often not confirmed by later samples".

**3. Decision studied is not the one in the rule. Accepted.**
- The Introduction says why the first result matters. The cover letter no longer says "two to four samples".
- The two-sample result is now in the first Results section and the Discussion, including that it raised misses: not confirmed 35% to 23% (PFOS) and 33% to 25% (PFOA); missed 21% to 26% and 25% to 32% (`results/x_extra.json`; reproduced from the raw file).

**4. Too many stories. Accepted; the Results target is missed by about 5%.** Results went from 3,497 to about 3,155 words, counted the same way. The Discussion went from about 1,060 to 997, and the abstract has 150. Further cuts would have removed caveats or failed tests. See "Cut or moved".

**5. French disagreement. Accepted.** At equal concentrations, French first exceedances were contradicted more often than national ones, by 18 percentage points for both compounds (95% CI 10 to 25 for PFOS, 10 to 26 for PFOA; exploratory; `results/x_coverage.json`). This is in Results and the Discussion, with the caveat on distributed water. Results also notes the small concentration bands.

**6. "The rule holds" too broad. Accepted.** The heading now reads "The rule beat random follow-up in California and France, less clearly in five states". The text says the planned baseline is weaker.

**7. Support for the trigger levels too broad. Accepted.** It now reads "In California, at similar workload". Practice 2 begins "Where affordable", and the text still says we did not price lower limits.

**8. Practice 3. Accepted.** Dropped as a practice, and "penalises" is gone. The short result stays in Results with Supplementary Fig. 2, plus a sentence in the Discussion that more samples also find real peaks.

**9. Abstract. Accepted.** Rewritten in plain words, ending with practice 1. The failed transfer and the better Californian result with lower limits remain.

"Gains came mostly from finding affected systems" (added in round 8) left the abstract for space; it stays in Results and the Discussion.

**10. Protocol dates. Accepted.** Methods gives 22 to 25 December 2026 and says this took four days. The cover letter adds "recorded in version control, not registered".

**11. Cover letter claim. Accepted.** Replaced by one exceedance found per 14 visits, against 58 at random. The letter is one page.

**12. Uncited study. Accepted.** I read the full article and checked its Crossref record: *Environ. Sci. Water Res. Technol.* **12**, 3407–3412 (2026). It has no comparison of repeat samples. It is ref. 26. The systematic review on AI in water regulation was dropped. There are 57 references.

## Cut or moved
**Moved to the supplement**
- France and five-state rows of Table 2: new Supplementary Table 11. Their mixed result is in the text.
- Results from the legends of the old Supplementary Tables 2, 13 and 25, including values before corrections: Supplementary Table 29.
- Shares for California wells with later means of 2 to 8 ng/L, and the median-well differences: Supplementary Table 29.

**Cut from the text; already in the supplement**
- Miss rates behind the planned rule tests (13); the differences and p values stay.
- National gain over the weaker baseline, by subgroup (8).
- Nitrate-prompt estimates (28); the failure and p value stay.
- Shares of first exceedances at 12 ng/L or more (3).
- Ablation, region and reporting-limit statements (Figs. 4 to 6, Table 25).
- Thresholds for the mean of samples at 12 ng/L (Fig. 2).

**Shortened or removed**
- Risk control is three sentences; its state-level calibration is now only in Supplementary Fig. 5.
- Same-day laboratory pairs, season, trend and nitrate follow the reviewer's lengths approximately.
- Old Fig. 1a, the displayed likelihood (now a sentence with a code link), and the 71% and 69% of unconfirmed exceedances between 4 and 6 ng/L.
- The sentence giving the median time between samples (Supplementary Table 5 legend keeps it by source).

Every planned test is in Supplementary Table 28, and every failed planned test or transfer is still named in the main text. The author-approved wording keeps its meaning. "(usually one)" is now "usually by one sample".

## Files changed
- **New:** `code/experiments/agreement.py`, `results/x_agreement.json`, `results/experiment_logs/x15.json`, `tables/Table_S29.csv` (the numbering runs to 29).
- **Manuscript folder:** `manuscript.md`, `build.py`, `fetch_refs.py`, `cover_letter.md`, `submission_guide.md`, `author_verification.md` (new rows 1a and 1b, references updated), and the built files.
- **Code:** `experiments/suite.py`, `src/figures.py`, `independent_check_us.py`, `tests/test_manuscript.py`, `README.md`.
- **Other:** `supplementary/literature_matrix.md`, the Supplementary Information, all figures and tables, `results/statistics.json`.
- **Renumbered everywhere:** Supplementary Tables 2 to 29 and Figs. 2 to 6; refs. 26 to 34; the two EPA proposals swapped (40 removal, 41 deadline).

**Run:** stage x15 (a restatement) and `independent_check_us.py`.

**Tests:** 65 passed, including two new ones. I updated 13 existing tests to the new wording, numbering or location. The abstract is no longer tested for "unresolved", "weaker baselines" or "affected systems"; those checks now read Results or the Discussion.

**PDFs:** built; the article has 26 pages. I viewed every page as thumbnails, and pages 4 and 5 larger. Page 9 still has a small gap (roughly an eighth of the page) before Fig. 4.

## Not resolved
- Problem 1, author details, repository, licences and links.
- Rescue of the input files that `submission_guide.md` lists as existing only in a temporary folder.
- Authors' reading of refs. 11 and 26 to 33.
- Status of both EPA proposals on the day of submission.
- The narrow practical use and modest conceptual advance remain; the text states the narrow use openly.

## Added by the coordinator after checking

- The main text was read once from start to end and pages 3 to 10 were viewed. In the abstract, "with higher exceedances" became "with higher concentrations".
- The 97% was confirmed twice: from the saved counts and by the separate recalculation from the raw EPA file (written by the same language model).
