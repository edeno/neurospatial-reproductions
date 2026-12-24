# Grosmark and Buzsáki (2016): rat CA1 on a novel maze, with sleep before and after

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/grosmark_2016/).

## Worked result

**Status: reproduced. Level B (a property, tested against a null).**

Finding: the rate-map peaks of each running direction are enriched near the
stem's two ends, beyond a shifted-spike null.

The paper: "Note that the place fields of rigid (blue) and plastic cells (red)
are similarly enriched near the start and goal ends of the track." (Fig. S2
legend). The place-field analysis used 2 cm bins, spikes and occupancy each
smoothed with a 5 cm Gaussian, velocity at least 5 cm/s, and "For linear track
maze runs all place field analysis was carried out independently for left and
right directions of movement" ("Place Field Analysis"). The paper states no
share; it reports 491 place fields over 8 sessions.

| | Value |
| --- | --- |
| Ours | 50.3% of directional rate-map peaks lie within 20 cm of an end of the stem |
| Null | 22.2% to 36.5% with each unit's spikes shifted circularly (20 draws, seed 2016), 95th percentile 36.3% |
| Criterion (fixed before the run) | the share exceeds the null's 95th percentile. A fixed 25% bar is not used: shifted spikes alone give 22 to 36%, since occupancy, speed and smoothing crowd peaks at the ends |

How it was computed: the 120 pyramidal (`pE`) units; per direction (the sign
of each step's displacement) `compute_spatial_rates` with `method="binned"`,
bandwidth 5 cm and `min_speed` 5 cm/s, on `rec.env`'s 2 cm bins; the maps
peaking at 1 Hz or more, both directions pooled. The null uses
`stats.shuffle_spike_times_circular` on runs without a gap over 1 s, with
shifts of at least 20 s.

Not matched to the paper:

- the place-cell test: the paper keeps place cells by its occupancy resampling
  null (5,000 draws, 5 consecutive bins above the 99th percentile); this keeps
  every pyramidal map peaking at 1 Hz or more, so the real and null shares come
  from the same selection;
- the reward areas: the paper leaves them out; the OSF file's positions cover
  the stem only, so nothing is left out;
- the 5 cm Gaussian is read as its standard deviation.

Source: Grosmark & Buzsáki 2016, Supplementary Materials: Methods, "Place Field
Analysis" (p. 4), and the Fig. S2 legend (p. 14).
