# Vollan et al. (2025): rat grid modules in open fields and on linear tracks

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/vollan_2025/).

## Worked result

**Status: not possible yet.** The comparison was attempted and is recorded.

The file stores each grid module's median unit grid score from the authors'
own maps and scorer (2.5 cm bins, each map smoothed by a cross-validated
Gaussian kernel, Methods). On the default session, neurospatial's grid score
(`compute_spatial_rates` on `rec.env` with `method="binned"` and a 5 cm
bandwidth, `max_gap=rec.params["max_gap"]`, then `grid_score` of
`spatial_autocorrelation`) gives:

| Module | Spacing (authors) | Authors' median | neurospatial median |
| --- | --- | --- | --- |
| 1 | 46 cm | 1.114 | 1.176 |
| 2 | 65 cm | 0.986 | 0.981 |
| 3 | 93 cm | 0.685 | 0.185 |

Modules 1 and 2 agree within 0.07; module 3, the largest spacing, does not.
neurospatial's autocorrelogram leaves undefined every lag where fewer than a
quarter of the visited bins overlap, and in a 150 cm arena the ring of peaks a
93 cm grid score reads lies at such lags. That rule is an open question for
the grid-score code; this dataset records the disagreement and does not change
the score. The authors' per-map smoothing and their scorer (their reference
37, not read) also differ from ours.
