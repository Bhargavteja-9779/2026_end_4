<!-- Round 6, computational cost, scalability and practical cost, 24 December 2026. AI-assisted internal review material, not peer review. -->

# Internal AI-assisted review: computational, scaling and practical cost

## 1. The paper's claim
One PFAS result is an uncertain guide to later ones: about a fifth to a quarter of first exceedances are contradicted, and a similar share of later exceedances is missed. Low reporting limits, or following up any PFAS detection, find more later exceedances than equal random effort. Gradient boosting's small national advantage over that rule did not transfer.

## 2. Comparison with accepted papers
- **No. 12, "Training caretakers to clean community wells…"** ([link](https://www.nature.com/articles/s41545-024-00401-x), saved copy searched). It gives US$20.5 and US$22.9 per well "including the costs of inviting participants and other overheads", itemised in its Supplementary Table 1. Ours rests on one laboratory price, and that price does not match the rule (problem 1).
- **No. 7, water quality monitoring under sensor unreliability** ([link](https://www.nature.com/articles/s41545-026-00595-2), saved copy searched). It names the processor (Intel i7-8665U), latency (about 27–30 ms) and memory (under 800 KB). Ours gives no run time or hardware in the paper or supplement. We need far less detail, because nothing runs online and the model is not recommended over the rule. One sentence is enough.
- **No. 18, "Operational evidence standards for machine learning in wastewater treatment"** ([link](https://www.nature.com/articles/s41545-026-00610-6), saved copy searched). For advisory use it asks for "comparison with the relevant conventional rule". Ours does this at equal workload, which exceeds usual practice. The local-calibration result is the exception, because its workload is left out (problem 2).

## 3. Problems

### 1. The $309 price is for a method that cannot run the rule, and it leaves out a cost that falls mainly on the rule
**Location:**
- Results: "At EPA's laboratory cost of $309 per sample²⁵ … about $4,300 instead of $17,800".
- Discussion: "its laboratory cost was about a quarter of that of random follow-up".
- Methods: "EPA's cost per sample".

**Evidence:** I opened ref. 25, Table 5-17, pp. 5-33 and 5-34 ([PDF](https://www.epa.gov/system/files/documents/2024-04/pfas-npdwr_final-rule_ea.pdf)).
- $309 (2022 dollars) is the cost for **Method 537.1**. EPA chose it as "the least costly analytical method".
- The table adds **$273** for the field reagent blank, which "applies to all samples that exceed the method detection limit". It also allows 1 hour of labour per sample, at $36–50.
- Four of the rule's 13 PFAS (PFBA, PFPeA, PFPeS, 6:2 FTS) are not in Method 537.1. They need Method 533. This comes from a search summary of [EPA's method table](https://www.epa.gov/sites/default/files/2019-12/documents/table_of_pfas_methods_533_and_537.1.pdf); I did not open the table itself.
- The blank cost does not cancel in the ratio, because the rule picks points where PFAS were found. My arithmetic uses 14.07 and 57.69 visits (`results/x_population.json`):
  - If every rule visit needs a blank, the rule costs up to about $8,200 per point flagged.
  - If 10.6% of random visits need one (2,533 of 23,825 points without an exceedance), random follow-up costs about $19,500.
  - The ratio is then up to about 0.42, not 0.25.

The visit counts are correct. The dollar ratio is overstated in the rule's favour. The caveat "best case, because one sample is often contradicted" does not cover this.

**Severity:** moderate. It is the only monetary claim, and its own source undercuts it.

**Exact fix:**
- Results: "At EPA's price for Method 537.1 ($309 per sample in 2022 dollars, plus $273 for a field blank when PFAS are detected²⁵), this is about $4,300 to $8,200 for the rule and $17,800 to $19,500 at random, before staff time. Four of the 13 PFAS need Method 533, which was not priced."
- Discussion: replace "about a quarter" with "a quarter to two fifths", or give visits only (14 against 58).
- Methods: state the method, dollar year and blank assumption. The authors should recompute the bounds in code.
- To make room, cut "The five other states gave the same picture with more errors" (already in Supplementary Table 15).

### 2. Local calibration is described without its workload or its data requirement
**Location:**
- Results: "Recalibration on 20 French units corrected the mean (9.4% at a 10% target)".
- Discussion: "Local calibration corrected this on average in France, but with a wide margin".

**Evidence:**
- **Workload.** Supplementary Table 23 shows that this setting followed up **51%** of French points for PFOS. The uncorrected national threshold followed up about 22% (mean of five seeds in `results/x_france_risk.csv`). The any-PFAS rule follows up 17%. The text gives workloads for the national, California and left-out-state results, but not here.
- **Data needed.** The "20 French units" are units *with a later exceedance*. The Methods say so, but the Results do not. Only 290 of 2,821 units qualified for PFOS (`results/x_practice.json`). At that rate an agency must repeat-sample roughly 195 units to obtain 20.

A state agency would conclude that 20 systems and an ordinary workload are enough.

**Severity:** moderate. The omission makes a costly option look cheap.

**Exact fix:**
- Results: "Recalibration on 20 French units with a later exceedance (about one unit in ten had one) corrected the mean (9.4% at a 10% target), but raised follow-up from about 22% to 51% of points, and single draws ranged from 1 to 21%."
- Discussion: "…corrected this on average in France, but only by following up about half of all points and with a wide margin".
- To make room, cut the bracketed ranges for single calibrations in the later period (they belong with Supplementary Table 22).

### 3. The rule is never defined in a form a utility can apply
**Location:** "Following up any PFAS detection"; Methods, "the same 13 PFAS"; Conclusion, "use every PFAS in the laboratory report".

**Evidence:**
- UCMR 5 covers 29 PFAS, but the rule uses 13. I searched the manuscript source: the 13 are never listed. PFBA and PFPeA, for example, do not appear.
- The names can be pieced together only from the column heads of Supplementary Table 9.
- The limits per compound (3, 4 or 5 ng/L) appear only in `code/src/california.py`.
- A modern report detects some PFAS below 3 ng/L. Applying the closing advice literally is then a different, larger rule. In France, any detection at the reported limits flagged 34% of points instead of 17% (Supplementary Table 11).
- The same gap affects the hand-use table (Supplementary Table 8), which needs a count of "other PFAS".

**Severity:** moderate. A reader cannot act on the main practical result.

**Exact fix:**
- Methods, "Methods compared": "The any-PFAS rule counts a result at or above the UCMR 5 limit for PFHxS, PFBS, PFHxA, PFPeA, PFHpA or PFDA (3 ng/L); PFOS, PFOA, PFNA or PFPeS (4); PFBA, HFPO-DA or 6:2 FTS (5)."
- Refer to this in the notes to Table 2 and Supplementary Table 8.
- Conclusion: "use every PFAS in the laboratory report" becomes "use detections of the other PFAS at or above about 3 to 5 ng/L".
- To make room, cut the Methods phrase "(12 individual concentrations, number detected, maximum and sum)" to "(concentrations and summaries)".

### 4. The main recommendation, reporting to 2 ng/L, has no cost statement
**Location:** Discussion: "obtain results down to 2 ng/L"; "a system must choose where to pay first for a lower reporting limit".

**Evidence:** The paper prices the rule it ranks second but not the option it ranks first. It neither gives a price for lower limits nor says that none was found. The equal workload in California (25% against 24%) counts visits, not laboratory price. In the five states the workload was also higher (42% against 34%).

**Severity:** minor to moderate.

**Exact fix:** after "the low reporting limits that they need", add "We did not price lower reporting limits, which may cost more or be unavailable from some laboratories." Do not estimate a price without a source.

### 5. "Added visits" does not fit the use that the Discussion allows
**Location:** Results: "the any-PFAS rule added 2,533 visits". Discussion: "All initial samples are required whatever the first one shows".

**Evidence:** Under the federal rule the first use is ordering samples ("where to sample first or sooner"). The visits then happen anyway, so the benefit is time, not lower cost per exceedance. The dollar figure applies only to optional sampling, such as a programme without a trigger. The two passages are far apart and are never connected.

**Severity:** minor.

**Exact fix:** add to the cost sentence in the Discussion: "This applies where follow-up is optional; where all samples are required, the rule changes their order, not their cost."

### 6. Run time and hardware are not reported
**Location:** Code availability: "regenerates every result, figure and table".

**Evidence:**
- `results/e10_runtime.json` gives one fit and prediction (20,808 training and 5,290 test points): boosting 1.1 s, random forest 7.2 s, CRE-informed boosting 2.2 s.
- The stage logs sum to 3,361 s, or 56 minutes. This agrees with the README ("about one hour on 4 CPU cores", no GPU).
- The logs record only "x86_64", not the processor or memory.
- `results/experiment_logs/full_run.log` is from an older run. It lists e3 at 335 s, against 978 s in `e3.json`, and has no x stages.

The numbers also support the paper's argument: the model's burden is data and skills, not computing.

**Severity:** minor.

**Exact fix:**
- Code availability: "The full run takes about one hour on four CPU cores; one boosting model trains in about a second. No GPU is needed."
- Replace or remove the stale log, and record the processor and memory in the next run.

### 7. No trained model is supplied
**Location:** Discussion: "Models remain useful where an agency must choose a miss rate".

**Evidence:** I found no saved model file in the project folder (searched for pkl, joblib, model and booster files). An agency would have to retrain with Python.

**Severity:** minor.

**Exact fix:** deposit the two portable models with their thresholds, or add "(this requires retraining with our code)".

## 4. Checked and sound, and not checked
**Sound:**
- 2,273 exceedances, 2,533 extra points and 180 found; 14 (12 to 16) against 58 visits. These match `x_population.json`, and the code counts one visit for both compounds.
- $309 × 14.07 and $309 × 57.69 give the printed dollar values.
- "One per 49" in France (1,087/22) and "one per 62" in California (434/7) match Supplementary Table 10.
- "Doubled the workload" (9% to 18%) is correct.
- The model is judged fairly against the rule at equal workload, and the text says it offers most users nothing beyond the rule. Its cost is not oversold.
- Supplementary Table 8 can be used by hand once the 13 PFAS and limits are given. Its weaker PFOA result is disclosed.

**Not checked:** I ran no code, so run times are as logged. I did not find EPA's price for Method 533. I did not check laboratory prices for 2 ng/L reporting. Paper No. 19 was compared by title only, so I draw nothing from it.

## 5. Recommendation
**Minor revision.** The visit counts and the model-against-rule comparison hold, but the dollar ratio, the hidden calibration workload and the undefined rule must be corrected before a utility or agency could rely on them.
