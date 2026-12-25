<!-- Response to review 09, 25 December 2026. AI-assisted internal review material, not peer review. -->

# Response to review 9 (citations, guidelines, AI policy)

Paths are relative to `/home/user/2026_end_4/Target_Journal_Submission/`. No new analysis was run and no result changed. Nothing is committed.

## Point by point

**1. Human responsibility cannot be shown. Accepted; only the authors can resolve it.**
- No human check is stated or implied. Clearly marked placeholders remain in Methods and the cover letter.
- `manuscript/submission_guide.md` now says exactly what the verification record shows: an unnamed author read some check outputs and decided some wording.

**2. AI statement incomplete. Accepted.**
- Methods now lists every use: literature, design, protocols, all code including the separate recalculation, tables and figures, interpretation, corrections, internal reviews with their replies, text, and cover letter.
- Methods, the note to Supplementary Table 25, the README, the guide and `author_verification.md` say that the same language model wrote the separate code.

**3. Data and code links. Accepted; prepared as far as possible.**
- New `code/data/input_files.csv`: 14 source files with size, SHA-256, download date and address. `python -m src.inputs` checks them; the 12 files in the project folders match.
- Supplementary Table 25 gives commit identifiers for all 11 protocols, and a test checks them against git.
- Methods says the protocols were not registered with an independent service.
- The guide has a deposit checklist. No deposit was made and no licence chosen.
- The cover letter no longer says that material accompanies the submission.

**4. Variation not compared like for like. Accepted, with other bands.**
- Recomputed from `results/x_estimates.json`: averaged over wells, one result varies by 24 to 27% within 4.5 months. The median well (10% within 45 days, 26 to 28% over more than four years) is given separately.
- In the saved deposit files, Massachusetts is 18–28% and Wisconsin 37–43% at 2 to 20 ng/L. I cite both ranges, because our wells average at least 4 ng/L and the reviewer's 42% covers only 2–4 ng/L.
- New Hampshire is given as an average below 25%.

**5. Abstract misnames the baseline. Accepted.**
- It now reads "PFOA or PFOS detections plus random sites to equal workload missed 13–14%". The last sentence was cut; the abstract has 150 words.

**6. Ref. 19 one-sided. Accepted.**
- The authors' warning about a single annual measurement is added, and the view on monthly sampling is tied to the second base. The literature matrix is corrected.

**7. Citations carrying too much.**
- **Ref. 16: disagreed.** The full text is free (PMC10529814). Section 3.2 says "infrequent water sampling for PFAS may not be sufficient in detecting PFAS contamination". I read it through an automated page reader, so an author should confirm it. The clause stays.
- **Ref. 31: accepted.** Now "a registered plan".
- **Ref. 46: accepted.** Removed; ref. 33 (Jiang) alone supports the claim.
- **Ref. 7: accepted.** The 4.05 ng/L rule is now attributed to EPA's Data Finder, which I opened (≥0.00405 µg/L).

**8. Release date. Accepted.**
- Text: "final data set, released in August 2026, in the file dated 15 October 2026". The date inside the archive and EPA's page confirm this.
- Corrected in Methods, the UCMR 5 reference and the README. Protocol 1 has a dated note at its end; its original text is unchanged.

**9. Details outside Methods. Accepted.**
- Weight variables, the five bands, cost assumptions and model settings are now in Methods, and the table notes are shorter. Methods grew by about 330 words.

**10. References. Accepted.**
- Corrected: Barnett (three authors, 2005), Lin H.-Y., National Academies, ICLR 2024, both Zenodo version DOIs, an EPA report number, and Jiang as "a survey".
- Journal names are abbreviated. The two web pages moved into the text. The list now has 57 references; from old ref. 32 on, numbers shifted.

**11. Cover letter. Accepted.**
- One page, with the year 2021, the Massachusetts limit and AI use disclosed. Originality and approval are now in brackets for the authors to confirm.

**12. Format. Accepted.**
- Arial and Helvetica are not installed, so figures use Liberation Sans, which has the letter widths of Arial. The code takes Arial where present.
- All 11 figures were regenerated and viewed; every table except S25 is identical.
- Codes are defined in the legends of Supplementary Tables 3, 17, 21, 22 and 24. The journal's wording for funding and competing interests is in the placeholders.

## Reference check

**Checked in Crossref and Europe PMC, details agree:** 1, 3–5, 10–17, 20–22, 30, 43, 47, 49, 52, 54. Barnett (9) agreed only with Europe PMC and was corrected.

**No fully independent second source:**
- 2, 6, 18, 23, 26, 27, 29, 33–35, 44, 48, 50, 53, 55, 56: Crossref and OpenAlex, which partly copies Crossref
- 19: Europe PMC only; the Crossref lookup failed
- 28, 31, 32: DataCite and OpenAlex
- 7, 40, 41: Federal Register interface
- 24, 25: title pages
- 42: ICLR page
- 51: NeurIPS page and OpenAlex
- 57: OpenAlex and a web search
- 8: web search only; EUR-Lex returned an empty page
- 36, 45: EPA page only
- 37–39: details not rechecked
- 46: only the EPA download page

## Wording cut from the Discussion
- "as expected when single samples are compared"
- "so a longer average did not make up for its older samples"
- "or be unavailable from some laboratories"

Author-approved wording is unchanged.

## Files changed
- **Manuscript:** `manuscript.md`, `build.py`, `fetch_refs.py`, `references.json`, `cover_letter.md`, `submission_guide.md`, `author_verification.md` (new rows 17c–17f, author cells blank), `values.json` and built files
- **Code:** `src/figures.py`, `src/inputs.py` (new), `data/input_files.csv` (new), `tests/test_manuscript.py`, `README.md`
- **Other:** `supplementary/PROTOCOL.md` (note only), `supplementary/literature_matrix.md`, Supplementary Information, `tables/Table_S25.csv`, all figures

## Checks
- **Experiments:** none. `independent_check_us.py` was rerun and gives the values listed in `author_verification.md`.
- **Tests:** 63 passed, none skipped; seven are new. Three checked phrases changed with the text.
- **Build:** all three PDFs were made; I viewed selected pages.
- **Length:** Results 3,497 words, Discussion 1,062, references 57.

## Not resolved
- **Source files at risk:** the raw files for California, France and populations, and the original state export, exist only in `/tmp/claude-0/s/451418284574/scratchpad` (`code/data/raw` holds links to them). They may be lost and should be copied soon.
- **UCMR 5 file:** we do not know whether it changed between August and 15 October.
- **Commit history:** it contains links to AI sessions. The authors should read it before making it public.

## Only the authors can complete
1. Names, affiliations, corresponding author, ORCID, contributions
2. Funding and the funder's role; competing interests
3. Human checks in `author_verification.md`, with names and dates; what they decided or changed
4. Model versions and dates of use; the statement of full responsibility
5. Repository, deposit of input files and history, licence, persistent link
6. Approval by all authors, originality, related submissions, reviewers, date and signature of the letter
7. Fee waiver request, at submission
8. Whether both EPA proposals are still proposals on that day

## Added by the coordinator after checking

- Reference 16: the passage was confirmed in the open full text (PMC10529814): "infrequent water sampling for PFAS may not be sufficient in detecting PFAS contamination". The reviewer's point is therefore not valid and the clause stays.
- Barnett et al. (2005) and the August 2026 release date were confirmed at Europe PMC and on EPA's page.
- 63 tests pass; no result file changed.
