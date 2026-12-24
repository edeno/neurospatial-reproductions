# Peyrache et al. (2015): mouse head-direction cells in the anterior thalamus

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/peyrache_2015/).

## Worked result

**Status: reproduced. Level A (a number compared with the paper's).**

Finding: the share of ADn units that are head-direction cells.

The paper: "Neurons were classified as HD cells for concentration parameter
exceeding 1, peak firing rates greater than 1Hz and probability of non-uniform
distribution smaller than 0.001." ... "In the thalamus, when considering only
cell ensembles recorded on silicon probe shanks where at least one HD cell was
detected, the average proportion of HD cells was 71%".

| | Value |
| --- | --- |
| Paper | 71% |
| Ours | 20 of the 31 `adn` units (64.5%) |
| Criterion (fixed before the run) | the absolute difference from 0.71 is at most 0.163. The 71% is an average over sessions with no stated spread, so the tolerance is two binomial standard deviations for one session of 31 units, 2 * sqrt(0.71 * 0.29 / 31) |

How it was computed: the 31 `adn` units in the wake epoch,
`compute_directional_rates` with 1 degree bins and a 6 degree Gaussian (the
paper's); concentration above 1, as mean vector length above I1(1) / I0(1) =
0.446; peak rate above 1 Hz; `stats.rayleigh_test` on the headings at the
unit's spikes, each the nearest tracked sample's, p < 0.001. LED dropouts
("Times when one of the LEDs was not detected were excluded from the
analysis") are the 64 sample intervals longer than 1.5 sampling periods (0.0384
s; the others are 0.025 to 0.026 s): left out of the tuning curves
(`max_gap`) and their spikes out of the Rayleigh test.

Not matched to the paper:

- the denominator: the file's `adn` units, not the units of shanks with at
  least one HD cell (the recording holds no shank);
- the von Mises fit: the paper does not say how it fitted; this is the
  maximum-likelihood fit to the tuning curve read as a distribution of angles,
  whose concentration kappa has A1(kappa) equal to the curve's mean vector
  length;
- the peak rate: the smoothed curve's, not the fitted von Mises's;
- the Rayleigh test: the paper does not say on what; this is on the headings at
  the spikes, not on the occupancy-normalized field.

Source: Peyrache et al. 2015, Methods, Data analysis and statistics, "Head
direction cells" (author manuscript, PMC4376557).
