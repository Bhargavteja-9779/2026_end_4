# Review 12: after the French test and the test of cause

Date: 23 December 2026. Perspective: a hydrogeologist outside the United States and a sceptical statistician. Written by the same AI system as the paper; not an independent review.

| Point | Severity | Response |
|---|---|---|
| All data came from one country | Major | French regulatory data added under protocol 3 (commit dfde67e, before any French result was tabulated). The rule passed for both compounds |
| Why does the water change? | Major | Nitrate and conductivity measured in the same wells. Larger PFAS changes go with larger changes in both, as fixed in advance, and also within single wells |
| Rank correlations of 0.2 to 0.3 are modest | Minor | Stated as they are. Nitrate is an imperfect marker measured up to 14 days away. The text says the pattern suggests, and does not prove, changing water |
| "More nitrate means more PFAS in some wells and less in others" was only inferred | Major | Tested by shuffling within wells: clear positive and clear negative relations are both more common than chance |
| A sample taken from the wrong tap would move all constituents together | Major | Named in the Discussion as an alternative that the data cannot exclude |
| France: resampling depends on the first result | Major | Weighted analysis agrees (12.7 and 8.7 points); resampling shares are in `x_france.json`; the limitation is stated |
| The US limit is not the French limit | Minor | Explained. For the limit that applies, 100 ng/L for 20 PFAS, 59% of 88 first exceedances were not confirmed, partly perhaps because action was taken |
| "First results were even less reliable" in France | Minor | True for three of four figures only; reworded |
| The model failed one French test and risk control failed for PFOS | Major | Both reported in Results, Discussion and the audit |
| The abstract said disagreement "mostly reflects" changing water | Minor | Changed to "suggesting that the water itself changes" |

Remaining weakness: no pumping, blending or water-level data; no low- or middle-income country.
