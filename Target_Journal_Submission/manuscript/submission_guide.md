# Submission guide for the authors

## Fill in (search the manuscript for square brackets)

1. Names, affiliations, corresponding author, ORCID.
2. Funding. If there was none: "This study received no funding." If there was, name the funder and state its role; the manuscript holds the journal's wording.
3. Contributions, by initials. List only what each person really did.
4. Competing interests. The journal's wording is "All authors declare no financial or non-financial competing interests." Use it only if it is true for every author.
5. Repository, persistent link and licence, in the manuscript (Data availability, Code availability) and the cover letter. See the deposit checklist below. Nothing has been deposited.
6. The AI-use statement (Methods). It lists what the language model did; correct it if anything is wrong. Add the model versions and dates of use, and what each of you checked. Do the checks first, then adapt this text to what you did:
   "[Initials] reviewed the analysis code and reran [which parts], compared the reported numbers with the result files, read the cited sources for [which statements], and edited the text. All authors take full responsibility for the content."

## Deposit checklist

The journal requires a persistent link for data and code. These are your decisions; nothing has been deposited or licensed.

- [ ] Choose the repository and a licence for the code and one for the processed data. There is no licence file in the project. The French data are under Licence Ouverte 2.0; check the terms for the California and EPA files before you deposit copies.
- [ ] Deposit the exact input files (about 3 GB). EPA, California and France replace theirs. `code/data/input_files.csv` lists name, size, SHA-256, download date and address of each; `python -m src.inputs` checks those in `data/raw` and `data/source`. **Save them soon:** they are not under version control. The two UCMR archives are in `code/data/raw`; the files for California, France and the populations served, and the original state export (.xlsx), are only in the temporary folder of the AI session and may be lost. The state export is also stored as text in `code/data/source`, and all processed tables are in `code/data/processed`.
- [ ] Deposit code, tests, tables, results and all eleven protocols.
- [ ] Keep the full commit history (for example as a git bundle or an archived public repository). Without it nobody can check that each protocol came before its analysis. The commit identifiers are in Supplementary Table 26; do not rewrite the history, because that changes them. Read the history first: commit messages contain links to AI sessions, and it includes the internal reviews.
- [ ] Say in the paper what is true: the protocols were not registered with an independent service (Methods). A deposit made now cannot show that they were written earlier than the results; only the version history does.
- [ ] Put link, DOI and licence into the manuscript and the cover letter, then rebuild.

## Human review is a condition, not a courtesy

The publisher's AI policy (nature.com/nature-portfolio/editorial-policies/ai, read 23 December 2026) permits AI help with design, analysis and drafting only "with human oversight, verification, and transparency through disclosure". It does not permit work in which author responsibility "has been delegated to AI", even if this is disclosed. As delivered, the record shows only that an unnamed author read the output of some checks run by the AI system and decided some wording; nobody is recorded as having run a check, read a source or read the Methods. The "separate code" of the recalculation was written by the same language model, so it is not a human check. **Do not submit it until at least one author has worked through `author_verification.md`, changed what they disagree with, and can answer reviewers from their own understanding.** Every author listed must have made a real contribution.

## Checks that take little time and matter most

- Open the references that carry an argument: 11 (the arsenic precedent), 1 and 14 to 19 (variation over time) and 26 to 33 (2026 works on the same data; 33 overlaps with our first question).
- Look for new papers on repeat sampling in UCMR 5 on the day you submit.
- Check whether EPA has finalised its two proposals of May 2026 (references 40 and 41).

## Money

The article charge is £2,990 / US$4,090 / €3,290 plus tax (publisher page, 23 December 2026). **A waiver or discount must be requested when you submit; it cannot be requested later.** Check whether your institution has an agreement with Springer Nature.

## Questions reviewers are likely to ask

| Question | Answer in the paper |
|---|---|
| What is new compared with other 2026 work on UCMR 5? | Introduction, fourth and fifth paragraphs; the test on later samples and on three other programmes |
| If 97% of decisions agree, why worry? | Most sites have no exceedance, first or later; calling every site below the limit would be right at 94%. Among sites with an exceedance in either, 35% (PFOS) and 38% (PFOA) change (Fig. 1a, Table 1; Results, second paragraph) |
| Do two samples solve it? | No. Averaging two gives fewer unconfirmed exceedances but more misses (Supplementary Table 2) |
| Could treatment installed between samples explain it? | No: the shares are nearly the same where none was ever reported (Supplementary Table 6) |
| Is this only regression to the mean? | Discussion, third paragraph; Fig. 4; Supplementary Table 16 |
| Why not simply use the federal trigger levels? | They are better where laboratories report to 2 ng/L, and the paper says so (Table 2; five states and France: Supplementary Table 11). Our rule is for results that stop at 4 ng/L, such as all of UCMR 5. This comparison was planned as a description, not a test |
| Does the federal rule leave room for the any-PFAS rule? | Only for the order and timing of sampling. All initial samples are required anyway, and a result of "less than 4 ng/L" leads to quarterly sampling (40 CFR 141.902(b)(1)(vi) and (b)(2)(i)). Discussion, sixth paragraph |
| Do other PFAS add to the federal trigger? | Unresolved. The planned test did not confirm it; France (either compound) and California wells with all 13 PFAS measured point to a small gain, but not in the weighted analyses (Supplementary Table 12) |
| Were all 13 PFAS measured everywhere? | No. Unmeasured PFAS count as not detected; shares are in Supplementary Table 10, and results for sites with all of them measured in Supplementary Tables 3, 7, 12, 13 and 14 |
| Is the gain only more sampling, or detection of the other regulated compound? | Partly. Against detections of PFOA or PFOS plus random sites, about 4 percentage points remain in the national data (Table 2; Supplementary Table 7; exploratory) |
| Why does the machine learning model not help? | It ranks better but misses no fewer exceedances at equal workload; in California wells with all 13 PFAS measured it missed more for PFOS (Supplementary Table 14; exploratory). Limiting it to the predictors available elsewhere does not remove its gain in the national data; Fig. 3b, Supplementary Table 19 |
| Most sites have one later sample. Is the outcome reliable? | Limits paragraph; sites with three or more later samples are in Supplementary Table 1 |
| Does the rule help a utility choose among its own sites? | Less than it helps a programme choose among systems. In the national data 2.1 of the 5.0 percentage points remain within systems, and only 814 of 10,228 systems offer the choice. California agrees; France does except for PFOA alone; the five states show no clear gain (Supplementary Table 7; exploratory) |
| Does the outcome follow the federal average? | Table 1 and the planned tests count values below 4 ng/L as zero, as 40 CFR 141.903(f)(1)(iv) does. Table 2 keeps values as reported, because protocol 5 fixed that; the same comparisons with zeros are in Supplementary Tables 7 and 12 |
| Why does the national file hold samples from 2026, when EPA says sampling ended in December 2025? | We do not know. 472 of 66,445 sampling events (413 sites) are dated later. Leaving them out changes the main shares by at most 0.2 percentage points (Methods, "National data"; `results/x_dates.json`) |
| Were planned results left out? | Yes, until review 8. They are in Supplementary Table 29, and Supplementary Table 26 names them by protocol |
| What does the rule cost? | 14 visits per further later exceedance found, against 58 at random; at best $4,300 to $8,200 in laboratory fees each, against $17,800 to $19,500. Laboratory costs with and without field blanks, and what is not priced (Method 533, lower reporting limits, labour), are in the notes to Supplementary Table 8. Where all samples are required, the rule only changes their order |
| Were sites with detections sampled again more often? | Yes in California and France. Weighting keeps the advantage of the rule but raises the misses (Supplementary Table 13) |
| Could laboratory batches explain the changes? | Partly open. PFAS changed with nitrate and conductivity, measured by other methods (Fig. 4b; planned test). Large changes were rarer within a day than over weeks, but most same-day pairs with two analysis dates also used two methods, and slower drift is not excluded (Supplementary Table 15; exploratory) |
| Were the tests chosen after seeing the data? | Supplementary Table 26 lists what was known when each of the eleven protocols was written; Methods, "Study design and protocols" and "Departures from the protocols" |
| Why does the rule have other percentages in Table 2 than in the planned tests? | The planned tests also censored later results at UCMR 5 limits, and their random baseline starts from the compound in question only (Results, start of the third section) |

Fast, complete answers are the part of the review time that you control.
