# Review 04: Machine-learning method and code

Simulated internal review written by the same AI system that produced the work. It is not independent peer review.

| Severity | Problem | Response |
|---|---|---|
| MODERATE | Threshold comparisons in floating point could misclassify means at 4.05 ng/L. | Checked: rounding changes no outcome and no flag. |
| MODERATE | Leakage through location rates or later samples. | Unit tests change all later samples and all test-fold results; predictors do not change. No system appears in two folds; no duplicated records. |
| MINOR | The measurement-error test also perturbs co-occurring PFAS, but the text said index concentration only. | Text corrected. |
| MINOR | Event codes and dates disagree at 722 entry points. | The code orders by date; now stated. |
