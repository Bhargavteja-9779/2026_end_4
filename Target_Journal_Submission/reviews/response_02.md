<!-- Response to review 02, 24 December 2026. AI-assisted internal review material, not peer review. -->

**Response to review 02 (novelty and prior work)**

All ten points are accepted or partly accepted. Paths are relative to `/home/user/2026_end_4/Target_Journal_Submission/`. Text changes are in `manuscript/manuscript.md` unless stated. No experiment was rerun, no result changed and no protocol was added. Nothing is committed or pushed.

**Needs your attention: part of our first finding is already public.** The Mashhout deposit (now ref. 33, Zenodo, 19 December 2026) uses the same UCMR 5 data. Its `results.csv` gives the share of points at or above 4 ng/L in any round that the first round missed:

| Points | PFOS | PFOA |
|---|---|---|
| Four rounds (not groundwater) | 36% | 43% |
| Two rounds, groundwater | 17% | 17% |

- This is close to our "missed" share (20% and 22%).
- It counts the first round within the outcome. I found nothing on contradicted first exceedances, follow-up rules or random effort.
- A quick check on EPA's raw file, with looser inclusion rules, gave 36% and 42%, and 16% and 17%. It is not saved in `results/`.
- The Introduction and cover letter now state the overlap, and the novelty claim is narrower.

**1. Closest precedent missing. Accepted.**
- I read Mailloux et al. in full and the Ayotte et al. abstract. Both are in Introduction ¶2.
- The text says what Mailloux did: estimated the chance of later exceeding a limit from the current concentration, recommended yearly tests above half the limit, and found one low result insufficient.
- It also says that study covered only changes from below to above the limit, and checked its rule on part of the same data.
- The Discussion notes that half the limit was reached independently for arsenic, and cites Ayotte beside Bexfield.

**2. EPA's model used as support for change over time. Accepted.**
- EPA's Economic Analysis (pp. 4-26 to 4-27) reads as the reviewer quotes. The technical support document (p. 248) also assigns the variability to entry points "rather than temporal variations".
- The Discussion clause is deleted. The Introduction says the model pools both kinds of variation and that EPA's simulations treat entry-point concentrations as constant.

**3. Steele et al. one-sided. Accepted, with a correction.**
- I read the relevant passages on the publisher's page. The three wells are all at one site (Alaska), not at both, as the suggested wording implies.
- The text gives the one or two of eight months and the authors' view that monthly sampling was of little use.

**4. Published variation estimates missing. Accepted.**
- I read the passage in Hu et al.'s Supporting Information and the Kosiarski abstract. Both are cited.
- The Discussion says our 24% is similar in size to Hu's "below 25%" and to repeat samples in Massachusetts (18–28%, Ghassemi deposit). It says the point is what such variation does near 4 ng/L.

**5. Any-PFAS rule lacks regulatory precedents. Accepted.**
- I confirmed 40 CFR 141.24(f)(11)(v) and (h)(7), and 141.902.
- The Discussion says "The idea is not new", names the vinyl chloride and trigger-level precedents, and claims only the measured benefit against random follow-up.
- "(this study)" is gone from Table 2.
- Dong et al. (abstract read) is cited for what it shows: correlations between compounds improved prediction. It did not simply predict each PFAS from the others.

**6. Novelty sentence tailored and hides a mixed result. Accepted.**
- Risk control is gone from the claim. Its failures stay in the Results.
- New claim: no study has "measured nationally how often a first PFAS result above the limit is contradicted, counted missed exceedances from later samples alone, or tested follow-up rules against equal random effort in independent programmes".

**7. "None reports" rests on unread records. Partly accepted; some could not be read.**
- Mashhout: I read the README, main code and result tables. The deposit holds no manuscript.
- Ghassemi: I read the deposited manuscript and searched its supplement. It covers eligibility for reduced monitoring and variation between repeats, with no test of first against later samples.
- I ran no downloaded code.
- Lin and Singer: abstracts only.
- Jogiya's plan: the OSF interface refused access, so it was not read.
- The claim therefore says "as far as the public records of unpublished work show". `supplementary/literature_matrix.md` records what was read.

**8. Yang et al. under-described. Accepted.**
- The text says that finding one or both of a pair raises the chance of finding both next time, and that exceedances were not examined.
- The percentages are now only in the literature matrix, to save space.

**9. Unhedged claim of absence. Accepted.**
- The sentence is replaced by the "To our knowledge" claim. EPA's Data Finder averages are mentioned and cited.

**10. Two small points. Partly accepted.**
- Jiang et al.: disagreed, wording kept, following your check. The saved copy had no counter-evidence, and Crossref confirms the title in our reference list.
- Rizak & Hrudey: accepted. I read the abstract and cite it as a survey showing overconfidence in a positive result.

**Albuquerque sentence.** I checked it against passages of the full text. It now says winter water was older and held more arsenic, mainly because idle wells let water move between layers.

**References**
- There are 60.
- **Added:** Mailloux, Ayotte, Hu 2021, Kosiarski, Rizak, Dong, EPA Data Finder.
- **Dropped:** George, Wang (occurrence model), Zheng, Grinsztajn, TRIPOD+AI, Brier, Tobin. The clauses that relied on Zheng, Grinsztajn and TRIPOD+AI were cut.

**Length**
- The Introduction grew from 828 to about 980 words and the Discussion by about 100.
- The paper is about 240 words longer (2.5%), so I did not meet the "keep or shorten" rule. The added prior work and the overlap account for it.

**Checks**
- All 30 tests pass, including a new one for the prior-work statements. The abstract is 150 words.
- All three PDFs were rebuilt. I viewed pages 1–12 of the manuscript (26 pages) at reduced size, and did not open the DOCX files.

**Files changed**
- **Manuscript folder:** `manuscript.md`, `build.py`, `fetch_refs.py`, `references.json`, `cover_letter.md`, `submission_guide.md`, `author_verification.md` (reference numbers only)
- **Code:** `code/src/figures.py` (Table 2 label), `code/tests/test_manuscript.py`
- **Other:** `supplementary/literature_matrix.md`, `tables/Table_2.csv`
- **Rebuilt:** manuscript, cover letter and supplement
- `reviews/journal_profile.md` was already modified before I started; I did not touch it.

**Author-approved wording.** All four approved items keep their meaning. The deleted EPA clause was in the same Discussion paragraph as "A plausible cause is". Please tell the authors about that and about the Mashhout overlap.

**Not resolved**
- Lin, Singer and Jogiya should be read in full by an author, and all 2026 works rechecked just before submission.
- `author_verification.md` has no row for the Mailloux precedent. I suggest adding one for ref. 10.
- The Mashhout deposit is five days old and may be followed by a paper.

## Added by the coordinator after checking

- The four Mashhout percentages were confirmed in the downloaded `results.csv` (35.7 and 43.5; 16.9 and 17.1). The deposit's `frequency.csv` also shows that 475 of 1,534 two-round groundwater points with PFOS or PFOA at 4 ng/L reached it in only one round. The Introduction now says so.
- Five references (dong, barton, dunn, seaman, mailloux) carried the online year instead of the year of the volume. Corrected, and `fetch_refs.py` now uses the print year.
- 30 of 30 tests pass after the rebuild.
