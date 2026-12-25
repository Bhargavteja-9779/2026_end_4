<!-- Round 9, citations, guidelines and AI policy, 25 December 2026. AI-assisted internal review material, not peer review. -->

# Round 9 review: citations, author guidelines, AI-use policy

Internal, AI-assisted review. It is not a review by or for the journal. I opened no earlier review, response or progress file.

## 1. The paper's claim

A single PFAS result is an uncertain guide. Nationally, 22–25% of first PFOS/PFOA exceedances were contradicted later and 20–22% of later ones were missed. Where results stop at 4 ng/L, following up any detected PFAS misses fewer exceedances than equal random effort, but the federal 2 ng/L triggers do better where laboratories report that low (unclear in France), and the machine-learning gain did not transfer.

## 2. Comparison with accepted papers

- **No. 18, Operational evidence standards for ML in wastewater treatment** ([link](https://www.nature.com/articles/s41545-026-00610-6); saved text searched). It states that a language model did the coding, "followed by validation and manual checks". Its extraction prompts, benchmark summaries and manual-review records are on Zenodo. Our paper used a model far more widely, but names no human check and has no repository link.
- **No. 19, Phosphate soft sensing and data leakage** ([link](https://www.nature.com/articles/s41545-026-00647-7); abstract only). Random splitting raised test R² from 0.688 to 0.834. This supports testing in time order at one plant. It does not support testing in other programmes (problem 7).
- **No. 6, Electrostatic fog harvesting, cross-study prediction** ([link](https://www.nature.com/articles/s41545-026-00680-6); from the profile). Failed transfer was published as a main result, so our negative model result needs no softening.
- **No. 1, On-site wastewater failure risk** ([link](https://www.nature.com/articles/s41545-024-00417-3); from the profile). It has 39 references; we have 60, the journal's soft limit. Any addition needs a removal.

## 3. Problems

**1. Human responsibility for the work cannot be shown. Major; blocks submission.**
- Location: Methods, "Use of a large language model": "[To be completed truthfully by the authors…]".
- Evidence:
  - The [AI policy](https://www.nature.com/nature-portfolio/editorial-policies/ai) (saved copy) requires that "Human judgement and accountability must be demonstrable". It forbids work where responsibility "has been delegated to AI".
  - `author_verification.md` records only that an unnamed author read outputs of checks that the AI ran.
  - Section C (sources) is empty. All sign-off columns are blank.
- Fix: a named author reruns the checks, opens the sources in section C, and signs. Only then complete the statement. No wording can replace this.

**2. The AI statement is honest but incomplete. Major.**
- Location: same section: "to search the literature, propose the study design, write and run the analysis code, and draft the manuscript".
- Evidence: these uses are missing or appear only elsewhere:
  - drafting the protocols;
  - the internal AI reviews that led to protocols 7 to 11 (Methods mentions them under study design only);
  - interpreting results and choosing corrections;
  - making figures, tables and the cover letter;
  - the check described as "recalculated from the original files with separate code". The verification record says the AI ran it, so readers will wrongly assume human independence.
  - Model version and dates are also absent.
- Fix, if the authors confirm it is true: "Claude (Anthropic; [versions, dates]) searched and summarised the literature, proposed the design, drafted the protocols, wrote and ran the code, including the separate recalculation, made the figures, interpreted results, reviewed drafts (reviews that led to protocols 7–11) and drafted the text. [Initials] [checks actually done]. All authors take full responsibility."

**3. Data and code statements lack links, and exact inputs may disappear. Major until fixed.**
- Location: "[repository URL and archived DOI to be added]". The cover letter says protocols, code and data "accompany the submission".
- Evidence:
  - The journal requires a persistent link.
  - I found no licence file in the project.
  - The code README says EPA replaces the UCMR 5 file "from time to time". The French file is updated [monthly](https://www.data.gouv.fr/api/1/datasets/resultats-du-controle-sanitaire-de-leau-distribuee-commune-par-commune/).
  - "Committed to version control before" can only be checked if the commit history is public. All protocols date from 22–25 December 2026, and neither the manuscript nor the protocols mention an outside time stamp.
- Fix:
  - Deposit the exact input files with checksums, code, licence and full commit history.
  - Give commit identifiers in Supplementary Table 25.
  - Add to Methods: "The protocols were not registered with an independent service", if true.

**4. The comparison with earlier variability is not like for like. Moderate.**
- Location: Discussion: "26 to 28% over more than four years (Fig. 4a), similar to that called low in New Hampshire wells¹⁵ and found in Massachusetts (18–28%)²⁸".
- Evidence:
  - The deposit behind ref. 28 gives log-scale SDs of 0.28 (2–4 ng/L) and 0.18 (4–8 ng/L) for pairs **at most 120 days** apart. These are not values for a median well.
  - It also gives 0.42 for Wisconsin, which we omit.
  - Ref. 15's Supporting Information gives a **mean** coefficient of variation **below 25%**.
  - In Fig. 4a the matching values are the well-averaged ones, about 24–27% within 4.5 months. The median well over the same time is about 10–14%.
- Fix: "Averaged over wells, a single result varied by about 24–27% within 4.5 months, close to repeat samples within 120 days in Massachusetts (18–28%, by concentration) and below the 42% in Wisconsin (2–4 ng/L)²⁸. New Hampshire wells had a mean coefficient of variation below 25%¹⁵." Give the median-well values separately.

**5. The abstract misnames the baseline. Moderate.**
- Location: "equal-sized random follow-up missed 13–14%".
- Evidence: Table 2 shows this baseline is all PFOA or PFOS detections **plus** random sites. Purely random follow-up of 18% of sites would miss about 82%.
- Fix: "PFOA or PFOS detections plus random sites to equal workload missed 13–14%". The abstract is at 150 words by my count, so cut elsewhere, for example "Low reporting limits matter."

**6. Ref. 19 is cited one-sidedly. Moderate.**
- Location: Introduction: "although the authors judged monthly sampling of little use".
- Evidence (saved text):
  - That judgement rests on the Pease data ("the Pease results have no practical importance and monthly sampling would not be useful"). The three wells were at the Alaska base.
  - For those wells the authors wrote that a single annual measurement "should consider the possibility for random variation in the reading that could affect future EPA compliance". This supports our question and is left out.
- Fix: "…in one or two of eight monthly samples, and the authors warned about random variation in a single annual measurement, although data from a second base led them to judge monthly sampling not useful¹⁹." Correct the row "opposite conclusion" in the literature matrix.

**7. Some citations carry more than their source. Moderate.**
- **Ref. 16**, "whose authors warned that infrequent sampling may miss contamination". The matrix says only the abstract was read. The abstract, checked through three services, reports temporal variability of PFHxA but no such warning. I could not open the full text. Fix: find the passage or delete the clause.
- **Ref. 31**, "Other recent work… concerns… the certainty of single results". It is a [registered plan](https://api.datacite.org/dois/10.17605/osf.io/3kx7q) without results. Fix: "and a registered plan on the certainty of single results³¹".
- **Ref. 46**, "supports calls for external tests^(34,46)". The abstract supports chronological testing at one plant. Fix: cite 34 only, or write "external and chronological tests".
- **Ref. 7**, "4.05 ng/L… as in EPA's own analysis⁷". EPA's [Data Finder](https://www.epa.gov/dwucmr/fifth-unregulated-contaminant-monitoring-rule-data-finder) (ref. 30) states the ≥0.00405 µg/L rule. I could not find it in the part of ref. 7 that I could read. Fix: cite 30.

**8. The date of the national data does not match EPA's page. Moderate.**
- Location: Methods: "released in October 2026"; ref. 37: "October 2026 release".
- Evidence: [EPA](https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule) says "The final UCMR 5 dataset was released in August 2026". 15 October is the page's update date, and another deposit gives it as the file date.
- Fix: "final data set (released August 2026; file dated [date]; SHA-256 […])". Correct ref. 37, protocol 1 (as a dated note) and the README.

**9. Methods details sit outside the Methods. Moderate at acceptance.**
- Evidence: the [guidelines](https://www.nature.com/npjcleanwater/for-authors-and-referees/submission-guidelines) do "not permit Supplementary Methods". Yet:
  - weight variables are "in Supplementary Table 10";
  - the "five concentration bands" are defined only in Supplementary Table 2;
  - cost assumptions are in the note to Supplementary Table 7;
  - model settings are "listed in the repository".
- Fix: move these into Methods. For the models one sentence is enough, for example boosting with 300 trees, learning rate 0.03, 15 leaves and at least 40 samples per leaf; forest with 300 trees and at least 5 samples per leaf (`default.json`).

**10. Reference details are wrong. Minor.**
- **Ref. 9:** three authors and 2005, not one author and 2004: Barnett, A. G., van der Pols, J. C. & Dobson, A. J. *Int. J. Epidemiol.* **34**, 215–220 (2005) ([Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1093/ije/dyh299&format=json&resultType=core)). Crossref's record is incomplete, so other script-made entries deserve a look.
- **Ref. 43:** published at [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html); cite that, not the preprint.
- **Refs 28 and 33:** the DOIs cover all versions. Cite those read: 10.5281/zenodo.25014674 and [10.5281/zenodo.25413180](https://api.datacite.org/dois/10.5281/zenodo.25413180) (v4.0.0).
- **Ref. 6:** the author should be National Academies of Sciences, Engineering, and Medicine, with the publisher.
- **Ref. 26:** Lin, H.-Y.
- **Ref. 34:** it is a Comment with an evidence map, not "a review".
- **Style:** journal names are mostly unabbreviated. Web pages (30, 47) belong in the text, not in the list.

**11. Cover letter. Minor.**
- Evidence: the guidelines ask authors to avoid repeating the abstract; two long paragraphs do. The letter dates Mailloux 2020, the reference list 2021. "It did so in five other states combined" omits that the advantage was clear only in Massachusetts.
- Fix: cut to one page, align the year, add the Massachusetts limit, and disclose AI use in one full sentence.

**12. Format items for acceptance. Minor.**
- Figures use DejaVu Sans (`figures.py`); the journal asks for Arial or Helvetica.
- Supplementary Tables 3, 17, 21, 22 and 24 use codes explained only after the last table. Define them in each legend.
- Use the journal's wording on "financial or non-financial competing interests", and state the funder's role if there was funding.

### Rules check

| Rule | Manuscript | Supplement / letter |
|---|---|---|
| Title ≤15 words, no punctuation | Met (11) | Same title |
| Abstract ≤150 words, unstructured | Met (150) | – |
| No subheadings or limitations section in Discussion | Met | – |
| Methods with subheadings; statistics section, n, exact p, two-sided, alpha | Met | Supplementary Table 27 lists all planned tests |
| Legends ≤350 words, error bars explained | Met | Met |
| No red-green contrast | Met in the figures I opened (1, 2, 4, S2) | – |
| References in order, ≤60 | Met (60) | – |
| No Supplementary Methods | – | Not met (problem 9) |
| Data and code links | Not met (3) | Letter claims they are supplied |
| AI use in Methods | Incomplete (1, 2) | Mentioned |
| Authors, contributions, interests, funding | Placeholders | Placeholders |
| Contact details in letter | – | Placeholder |

### Only the authors can complete

Names, affiliations, corresponding author and ORCID; contributions; funding; competing interests; human checks and the final AI statement; repository, licence and DOI; approval by all authors; related submissions; the letter's date and signature; the waiver request, if needed, at submission; whether both EPA proposals are still proposals on that day.

## 4. References

Basis: F, full or long text; A, abstract or official record; P, press release or web page; M, metadata only. "Not opened": existence and details checked where possible, content not read.

| No. | Exists | Details right | Supports claim |
|---|---|---|---|
| 1 Smalling | yes | yes | yes (F; 3 sites revisited) |
| 2 Wee | yes | yes | not opened (M) |
| 3 Hu 2016 | yes | yes | not opened (M; title fits) |
| 4 Liddie | yes | yes | not opened (M; title fits) |
| 5 Maruzzo | yes | yes | not opened (M; title fits) |
| 6 National Academies | yes | no, author | not opened (M) |
| 7 EPA rule | yes | yes | yes for limits and triggers (A, CFR text); 4.05 not confirmed |
| 8 EU directive | page came back empty | not checked | not opened |
| 9 Barnett | yes | **no**, authors and year | yes (A) |
| 10 Rizak | yes | yes | yes (A) |
| 11 Mailloux | yes | yes | yes (F; 8,838 wells) |
| 12 Ayotte | yes | yes | yes (A) |
| 13 Schwetschenau | yes | yes | yes (A) |
| 14 Bradley | yes | yes | yes (A) |
| 15 Hu 2021 | yes | yes | yes in Introduction (SI); partly in Discussion |
| 16 Hall | yes | yes | partly (A); warning not found |
| 17 Kosiarski | yes | yes | yes (A) |
| 18 Weber | yes | yes | yes (A) |
| 19 Steele | yes | yes | partly (F) |
| 20 Tokranov | yes | yes | yes (A) |
| 21 McMahon | yes | yes | yes (A) |
| 22 Barton | yes | yes | yes (A) |
| 23 Cadwallader | yes | yes | yes for occurring together (A); constant concentrations is EPA's use of it, stated in 25 |
| 24 EPA support document | not checked | not checked | not opened |
| 25 EPA economic analysis | yes | yes | yes (F; $309, $273, constant concentrations) |
| 26 Lin | yes | initials | yes (A) |
| 27 Kharel | yes | yes | yes (P) |
| 28 Ghassemi | yes | version DOI | yes in Introduction; partly in Discussion (F) |
| 29 Yang | yes | yes | yes (F searched) |
| 30 EPA Data Finder | yes | yes | yes (F) |
| 31 Jogiya | yes | yes | partly (A; plan only) |
| 32 Singer | yes | yes | not opened (M) |
| 33 Mashhout | yes | version DOI | yes (result files: 35.7%, 43.5%) |
| 34 Jiang | yes | yes, but a Comment | yes (F; 18.2% of 423) |
| 35 Wang | yes | yes | yes (F; 19 papers, 18%) |
| 36 Newton | yes | yes | yes (A; AUROC 0.785 to 0.691) |
| 37 UCMR 5 data | yes | **release date** | yes |
| 38 California | yes | yes | yes (P) |
| 39 EPA PFAS tools | yes | page yes; metadata PDF unreadable | yes (P; warning on states confirmed) |
| 40 France | yes | yes | yes (P) |
| 41 EPA deadline | yes | yes | yes (part of text; "any" and "most recent" both found) |
| 42 EPA rescission | yes | yes | yes (A) |
| 43 Angelopoulos | yes | published version exists | yes (A) |
| 44 Bexfield | yes | yes | yes (F) |
| 45 Dong | yes | yes | yes (A) |
| 46 Liu | yes | no volume yet | partly (A) |
| 47 California orders | yes | yes | yes (P) |
| 48 UCMR 3 data | yes, page | yes | page only |
| 49 SDWIS | not checked | not checked | not opened |
| 50 Seaman | yes | yes | yes (A) |
| 51 Roberts | yes | yes | yes (A) |
| 52 Kapoor | yes | yes | not opened (M; title fits) |
| 53 Breiman | yes | yes | method source (M) |
| 54 Ke | yes | yes | method source (page opened) |
| 55 Lundberg | yes | yes | method source (M) |
| 56 Helsel | yes | yes | not opened (M; title fits) |
| 57 Saito | yes | yes | title states the claim (M) |
| 58 Dunn | yes | yes | not opened (M; title fits) |
| 59 Cameron | yes | yes | not opened (M; title fits) |
| 60 Holm | yes | yes (search results; no Crossref record found) | method source |

No invented reference was found.

**Sound:** the novelty wording fits what I could find; one further search on repeat UCMR 5 samples found no paper doing this test. The rule descriptions I checked in 40 CFR 141.902 and 141.903 match the text: two or four initial samples, triggers applied to values as reported, and zero used only for the average.

**Not checked:** nature.com pages other than saved copies; full texts of 16, 32 and 46; the date inside our UCMR 5 file. Several abstracts were read through an automated page reader, so confirm wording before quoting. I did not recalculate results.

## 5. Recommendation

**Major revision:** the reference and wording errors are small and quick to fix, but the paper cannot be submitted until a named person has verified the work and the AI, data and code statements are complete.

Files: `/home/user/2026_end_4/Target_Journal_Submission/manuscript/manuscript.md`, `/home/user/2026_end_4/Target_Journal_Submission/manuscript/references.json`, `/home/user/2026_end_4/Target_Journal_Submission/manuscript/cover_letter.md`, `/home/user/2026_end_4/Target_Journal_Submission/manuscript/author_verification.md`, `/home/user/2026_end_4/Target_Journal_Submission/supplementary/literature_matrix.md`, `/home/user/2026_end_4/Target_Journal_Submission/code/README.md`, `/home/user/2026_end_4/Target_Journal_Submission/code/src/figures.py`
