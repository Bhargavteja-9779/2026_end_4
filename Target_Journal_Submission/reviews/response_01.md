<!-- Response to review 01, 24 December 2026. AI-assisted internal review material, not peer review. -->

**Response to review 01 (methodology and significance)**

Round 1 is finished: all nine points accepted, and nothing committed or pushed. Paths are relative to `/home/user/2026_end_4/Target_Journal_Submission/`. All text changes are in `manuscript/manuscript.md`.

**1. The federal rule already covers much of what the any-PFAS rule offers. Accepted.**
- I read 40 CFR 141.902–905. The Introduction (¶1) now says that states may accept earlier results reported only down to the MCL. Triennial monitoring still needs every sample below the trigger levels, so "less than 4 ng/L" leads to quarterly sampling.
- The Discussion says the rule "does not fill a gap in the federal rule" and names three uses:
  - choosing where to sample first or sooner;
  - choosing where to pay first for a lower reporting limit;
  - programmes with no trigger near 2 ng/L.

**2. The headline rates depend on having one later sample. Accepted.**
- The abstract says "contradicted by later samples (usually one)" and adds the California four-quarter rates: 9–10% not confirmed, 7–11% missed.
- New Table 1 gives the rates by outcome and data set; 5% to 38% of exceedances were not confirmed.

**3. Halving the misses was reported without the workload. Accepted, with a stricter comparator than suggested.**
- The abstract now gives misses falling from 16% to 9–10%, the doubled workload, and 13–14% for random follow-up of equal size.
- We write "doubled" (8.7% to 18.4%), not "tripled", because one visit serves both compounds.
- The section heading, Discussion and cover letter were changed to match.

**4. Later non-detects may drive "not confirmed". Accepted (exploratory, protocol 7).**
- Unconfirmed exceedances with no later reportable result (`results/x_baseline.json`):

| Later samples | PFOS | PFOA |
|---|---|---|
| One | 97% (215/222) | 93% (243/261) |
| Two or more | 36% (55/153; CI 28–43) | 27% (37/136; CI 20–35) |

- The text says the one-sample case is almost true by definition.
- It also says the median change (factor 1.15 and 1.14) understates change. Even above 12 ng/L, 7% and 13% were not confirmed.

**5. The random baseline was weak. Accepted (exploratory, protocol 7).**
- New baseline: PFOA or PFOS detected, plus random points up to the same workload.
- National misses, PFOS/PFOA: 15.1/14.6% for detection alone, 13.6/13.0% with random points, 9.9/8.7% for the any-PFAS rule.
- Gain over the new baseline, in percentage points (95% CI):

| Data | PFOS | PFOA |
|---|---|---|
| National | 3.7 (2.8–4.7) | 4.3 (3.3–5.5) |
| California | 1.8 (0.9–2.9) | 3.4 (2.1–5.0) |
| France | 8.6 (5.7–11.8) | 2.6 (0.3–5.3) |
| Five states | 0.9 (0.2–1.7) | 0.7 (0.1–1.3) |

- These are in Table 2, Fig. 2 and new Supplementary Table 6. The planned, weaker comparison (6.0 and 8.4 points) stays in Results and is called weaker.

**6. The evidence that the water changes was overstated. Accepted.**
- "Within-day repeatability" replaces the broader wording, and the shared-batch caveat follows the result.
- The signed nitrate correlation, 0.03 (−0.06 to 0.11), is in the main text.
- The conclusion is "consistent with changes in the water, although differences between laboratory batches could contribute". Re-analysis "may not settle" a decision.

**7. Results too long and unfocused. Accepted.**
- Results fell from 5,619 to about 4,031 words, counted by my script with captions and tables. The review's method gave about 5,900 for the old version.
- The order is now: disagreement; rules and reporting limits, with the federal triggers; independent data; why results change; models; trigger frequency.
- Main figures went from 8 to 4 and main tables from 3 to 2. The state map, prediction, ablation, risk control, robustness, trigger and calibration figures are Supplementary Figs. 1–7.
- Failed tests, planned tests and limits remain in the main text.

**8. The cost was a best case. Accepted.**
- $4,300 against $17,800 per later exceedance found is now called a best case with one sample per visit.
- Four samples ($1,236 per point) would raise both fourfold, so the finding is the ratio.

**9. The trigger-frequency result follows partly from the definition. Accepted.**
- It is one paragraph that says so and gives national and California ranges together. The figure is now Supplementary Fig. 6.

**`results/statistics.json` and `metrics.json`**
- `metrics.json` has the same content as in 7d981f7.
- `statistics.json` gained one key, `baseline`, a copy of the protocol 7 results. No existing value changed, so I restored nothing.

**Experiments run**
- Only stage `x11` (protocol 7, committed before the run as 9a29bab). No model was refitted and no seed changed.

**Checks**
- All 29 tests pass, including citation order for main and supplementary figures and tables.
- `code/independent_check_us.py` reproduces the national protocol 7 numbers from the raw files.
- I viewed the PDF pages of both documents (26 and 17 pages) at reduced size. Narrow table columns were splitting words and Table 2 ran over a page, so `build.py` now sets column widths from content. Page 8 still has white space before Fig. 3.
- I did not open the DOCX files in Word.

**Files changed**
- **New:** `supplementary/PROTOCOL_7_baseline_and_later_results.md`, `code/experiments/baseline.py`, `results/x_baseline.json`, `results/experiment_logs/x11.json`
- **Code:** `code/experiments/suite.py`, `code/src/figures.py`, `code/tests/test_manuscript.py`, `code/independent_check_us.py`, `code/README.md`
- **Manuscript folder:** `manuscript.md`, `build.py`, `values.json`, `cover_letter.md`, `author_verification.md`, `submission_guide.md`
- **Results:** `results/statistics.json`
- **Regenerated or renumbered:** manuscript, cover letter and supplement (DOCX/PDF/text), all figures and tables

Uncommitted now: `code/tests/test_manuscript.py`, `manuscript/build.py` and the rebuilt manuscript, cover letter and supplement. The test edit corrects a pattern that wrongly matched "random halves of the systems".

**Author-approved wording**
- Kept: "A plausible cause is", "(usually one)" and the early statement that most points had one later sample.
- Please tell the authors about two changes:
  - The paragraph on the proposed removal of trigger levels is now two sentences inside another paragraph, with the same meaning.
  - A laboratory-batch caveat now comes just before "A plausible cause is".

**Not resolved**
- No re-analysed stored samples or batch records exist, so water changes and batch effects cannot be separated.
- Results is still slightly above the journal's typical 1,500–3,800 words.
- The new gains are smaller than the planned ones, and exploratory.
- Authors must check new rows 3a and 3b and revised row 18 in `manuscript/author_verification.md`. Their placeholders are untouched.
- `PROGRESS.md` still says round 1 is in progress; I left it for you.
