# Verification record for the authors

Fill in this record while you check the paper. It gives you what you need to write an honest AI-use statement. Nothing here has been filled in or confirmed for you. Change anything you do not agree with.

## A. Numbers (run the command, compare with the paper)

The programs `independent_check_*.py` do not use the project code, but the same language model wrote both. They can reveal coding errors; they are not a human check.

| # | Statement in the paper | How to check | Expected | Agrees? | Name, date |
|---|---|---|---|---|---|
| 1 | 22% and 25% of first exceedances not confirmed | `python code/independent_check_us.py` | 22.3% and 24.9% | | |
| 1a | First and later decisions agree at 97% of sites; at 92% (PFOS) and 93% (PFOA) neither is above the limit | same | 97.3% and 97.2%; 92.3% and 92.6% | | |
| 1b | Mean of two samples instead of one, sites with four samples: not confirmed 35% to 23% (PFOS) and 33% to 25% (PFOA); missed 21% to 26% and 25% to 32% | same | 35.0% to 23.5%, 32.7% to 25.3%; 21.5% to 26.1%, 24.6% to 31.8% | | |
| 1c | Without the 472 sampling events (413 sites) dated after December 2025, the shares change by at most 0.2 percentage points | same | 25,840 (PFOS) and 25,837 (PFOA) sites; not confirmed 22.2% and 24.9%; missed 19.9% and 21.9%; same decision 97.3% and 97.2% | | |
| 2 | First sample misses 20% and 22% of later exceedances | same | 19.8% and 21.7% | | |
| 3 | Any-PFAS rule misses 10% and 9% | same | 9.8% and 8.9% when each compound is judged by its own first sample (Supplementary Table 19); 9.9% and 8.7% for both compounds together (Table 2) | | |
| 3a | Acting on PFOA or PFOS above the limit misses 16% of each; detections of PFOA or PFOS plus random sites miss 14% and 13% (Table 2) | same | 16.3% and 15.7%; 13.6% and 13.0% | | |
| 3b | Of unconfirmed first exceedances with two or more later samples, 36% and 27% had no later reportable result (note to Supplementary Table 1) | same | 35.9% and 27.2% | | |
| 4 | California (Supplementary Table 13): rule 6.0% and 4.6%, random 8.5% and 10.6% | `python code/independent_check_states.py` | same values | | |
| 5 | France (Supplementary Table 13): rule 13.1% and 8.2%, random 22.0% and 14.3% | `python code/independent_check_france.py` | same values | | |
| 5a | California: federal trigger misses 3.3% and 2.9%, our rule 7.4% and 5.1% (Table 2) | `python code/independent_check_trigger.py` | same values | | |
| 5b | Without treatment that removes PFAS, 21% and 23% of first exceedances not confirmed | `python code/independent_check_treatment.py` | 21.0% and 22.9% | | |
| 5c | California: with the PFOA and PFOS triggers only, 3.4% and 2.9% missed; with the next four quarters and values as reported (Supplementary Table 3), 9% and 10% not confirmed, 6% and 11% missed | `python code/independent_check_trigger.py` | 3.4%, 2.9%; 8.7%, 10.1%; 6.5%, 11.0% | | |
| 5d | California: 16% of pairs 1 to 45 days apart, averaged over wells (9% of all pairs), differ by more than 30%, against 1% (PFOS) and 3% (PFOA) of same-day pairs with two analysis dates; median well 8.4% and 8.6% against 7.7% and 6.4% (Supplementary Table 15; differences in Supplementary Table 29); 5% of wells hold 71% and 69% of the variance; 92% and 86% of the pairs with two dates used two methods; same-day PFOS and PFOA differences correlate at 0.31 (one date) and 0.58 (two dates) | `python code/independent_check_batches.py` | 15.7% and 16.2%, 1.4% and 2.5%; the other values as in the paper; 0.313 and 0.578 | | |
| 5e | National models limited to the predictors shared with California or France still miss fewer exceedances than the rule | `python code/independent_check_models.py` (other folds, so close but not identical) | Missed by the rule 9.8% (PFOS) and 8.9% (PFOA); by the California version 7.8% and 6.3%, by the French version 8.2% and 6.7% (paper: 7.9% and 6.3%, 8.0% and 6.7%) | | |
| 5f | France: 90 first results above 100 ng/L for the sum of 20 PFAS, 60% not confirmed | `python code/independent_check_france.py` | 90, 60.0% | | |
| 5g | Four or more of the 13 PFAS were not measured in 36% of California first samples. In the 3,968 California wells with all 13 measured, the trigger misses 5.4% (PFOS) and 4.5% (PFOA), and other PFAS on top of it change misses of either compound by −0.96 percentage points; France, all sites: −2.1 percentage points, 22 found at 1,087 extra sites (all in Supplementary Table 12). At the national mix of concentrations, 18% and 23% of California's first exceedances are not confirmed | `python code/independent_check_coverage.py` | 36.1%; 5.4%, 4.5%; −0.96; −2.10, 22 in 1,087; 17.7%, 23.3%. Weighted values use a simpler method there: trigger misses 4.8% and 4.0% in California (paper 4.6%, 3.8%) and 18.9% and 15.0% in France (paper 19.3%, 14.3%) | | |
| 5h | California, next four quarters, values below 4 ng/L as zero (Table 1): 13% and 16% not confirmed, 3% and 7% missed. Over all later samples of all California wells, 97 (PFOS) and 128 (PFOA) were not confirmed; in 74% and 78% of these the later mean was at least 2 ng/L. National gain within systems 2.1 of 5.0 percentage points; 814 systems offered a choice; 13 visits per exceedance found against 24 at random (note to Supplementary Table 7) | `python code/independent_check_within.py` | 12.6%, 15.7%; 3.5%, 6.6%; 72 of 97 (74%), 100 of 128 (78%); 2.1, 5.0; 814; 13, 24 | | |
| 6 | Changes in PFAS follow changes in nitrate (0.29 and 0.27) | `python code/independent_check_states.py` | 0.290 and 0.270 | | |

### Log of what has been checked

| Date (UTC) | Who | What was actually done | Not done |
|---|---|---|---|
| 24 December 2026 | Author, name to be added | Items 1 to 3: read the output of the check, which the AI system ran, and judged the classification of three example systems fair (Ukiah CA2310003, Port Wentworth GA0510002, Thomasville AL0000262) from figures shown by the AI system | Values not reported as looked up at EPA; check not reported as run by the author |
| 24 December 2026 | Author, name to be added | Items 4, 5 and 5a: read the output of the checks, which the AI system ran, and two example wells shown by the AI system (CA1910003_011_011, CA3400229_001_001). Agreed that it is fair to say the any-PFAS rule is useful only where results stop at about 4 ng/L | Values not reported as looked up in the California files; checks not reported as run by the author |
| 24 December 2026 | Author, name to be added | Items 6 and 9: read the output of the check, which the AI system ran, and three example wells shown by the AI system (CA3010022_019_019, CA1910212_005_005, CA1910013_022_022). Chose the more cautious wording for the cause | Values not reported as looked up in the California files; reference 43 not reported as read |
| 24 December 2026 | Author, name to be added | Item 7: read the split by number of later samples and one example (Ukiah CA2310003), both shown by the AI system. Chose to state near the start of the Results that most entry points had one later sample | Methods section not reported as read |

## B. Judgements (these need your expertise)

| # | Question | Where | Your view | Name, date |
|---|---|---|---|---|
| 7 | Is the mean of later samples a fair stand-in for the compliance decision? | Methods, first sample, outcomes and exclusions | | |
| 8 | Is random follow-up the right comparison for the rule? | Results, "Other PFAS help when reporting limits are high; lower limits help more in California"; Table 2 also shows a stronger comparison | | |
| 9 | Is a shift in the water drawn by the well the best explanation, and is the wording cautious enough? | Discussion, third paragraph | | |
| 10 | Would a utility act on the table of first result and other PFAS as intended? | Supplementary Table 9 | | |
| 11 | Is the reading of EPA's 12 ng/L proposal correct? | Results, end of the fourth section; Discussion, paragraph on models and 12 ng/L; reference 41 | | |
| 12 | Are the five states and France described fairly? | Results, "The rule beat random follow-up in California and France, less clearly in five states"; Supplementary Table 11; Discussion, limits | | |

## C. Sources (open and read the passage)

| # | Reference | Claim to confirm | Agrees? | Name, date |
|---|---|---|---|---|
| 13 | 1, 14 to 19 | How PFAS results vary over time | | |
| 14 | 26 to 33 | What other work on UCMR 5 has and has not done; this carries the novelty claim | | |
| 15 | 34 | The figure of 18% | | |
| 16 | 40, 41 | Date and content of the two EPA proposals of May 2026 (40: removal of the limits for four PFAS; 41: deadline), and that both are still proposals on the day of submission | | |
| 17 | 43 | Pumping and water mixing in Modesto | | |
| 17a | https://www.waterboards.ca.gov/pfas/drinking_water.html (Discussion) | That California's orders of 2019 to 2021 directed sampling to wells near airports, landfills, military sites and earlier detections | | |
| 17b | 40 CFR 141.902(a)(7) and 141.903(f)(1)(iv) | That a result below 4.0 ng/L becomes zero only for the running annual average, and that sampling frequency uses the reported value | | |
| 17c | 16 | That the authors warn that infrequent sampling may miss contamination (section 3.2 of the full text, PMC10529814) | | |
| 17d | 19 | That the authors warn about random variation in a single annual measurement, and judge monthly sampling not useful from the data of the second base (Pease) | | |
| 17e | 29 | Standard deviations within 120 days: Massachusetts 0.18 to 0.28, Wisconsin 0.37 to 0.43, at 2 to 20 ng/L (Table S45 of the deposit; file method_precision_v9.json) | | |
| 17f | EPA pages: UCMR occurrence data; UCMR 5 Data Finder | That the final UCMR 5 data set was released in August 2026; that an average counts as above the limit from 0.00405 µg/L | | |
| 18 | 40 CFR 141.902(a)(5) to (b)(2), and reference 7 | Trigger levels; that a State may accept results reported down to the MCL as initial monitoring ((b)(1)(vi)); that three-yearly monitoring needs all samples below the trigger levels ((b)(1)(vi) and (b)(2)(i)), so that a result of "less than 4 ng/L" leads to quarterly sampling; and that the any-PFAS rule therefore only helps to order or speed up sampling | | |

## D. Changes made by the authors

| Date | Name | What was changed and why |
|---|---|---|
| 24 December 2026 | Author, name to be added | Discussion, second paragraph (now third): "The likely cause" changed to "A plausible cause", because there are no pumping or water-level records and a wrong tap would look the same. Suggested by the AI system, decided by the author |
| 24 December 2026 | Author, name to be added | Results, first section: explanation of what "not confirmed" means when there is one later sample, with Supplementary Table 20 (now Supplementary Table 1). Suggested by the AI system, decided by the author. The AI system then added the result for four later quarters, the words "usually one" in the abstract, the paragraph on the proposed removal of trigger levels, and corrected wording for references 28 and 30 (now 31 and 34); the author approved these four additions from a summary |
| | | |
