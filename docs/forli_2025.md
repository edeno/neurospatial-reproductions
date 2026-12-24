# Forli et al. (2025): bat hippocampus during free flight

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/forli_2025/).

## Worked result

**Status: not possible yet.**

The finding to reproduce: most flight-active units are spatially tuned in
flight. The paper: "a large portion of single units that were active during
flight exhibited robust spatial selectivity (place cells: 990 out of 1,386
flight-active neurons (71%), n = 6 bats" (Results); spatially tuned cells have
"more than one spike per flight, more than 3 Hz firing at the field peak, a
minimum stability of 0.4 and a maximum pks value of 0.5" (Methods,
"Identification of spatially tuned cells"), stability being "the Spearman
correlation between 1D fields for the first versus the second half of the
flights".

**Why it is not possible yet.** The paper's place cells are defined on 1-D
fields of each clustered flight path, and neurospatial has no flight-path
clustering or path fields.

**The 3-D attempt did not reproduce the paper's result (15.2% of
flight-active units tuned, against 71%).** It is not the paper's analysis. One
3-D map on the room's voxels, pooling every path, tested against a criterion fixed before the
run (more than half of the flight-active units tuned), which was not met:

- 31 of 204 flight-active units tuned (15.2%), against the paper's 71%;
- flight-active: more than 37 spikes in the 37 flights of the neural recording
  (204 of 289 units); tuned: peak above 3 Hz and a Spearman
  `compare_spatial_rates` of at least 0.4 between the first 18 and last 19
  flights; maps from 3-D `compute_spatial_rates` (diffusion KDE, bandwidth 0.2
  m, our choice) on `rec.env`'s 0.2 m voxels.

How it differs from the paper:

- the paper's fields are 1-D, one per clustered flight path (0.15 m bins, a
  seven-bin Gaussian window); this is one 3-D map pooling every path, whose
  sparsely visited voxels are too noisy to be stable (every unit peaks above 3
  Hz; the median first-half against second-half Spearman correlation is 0.15
  over a median 183 shared voxels, and even against odd flights 0.13);
- the one-field condition (pks at most 0.5) needs the 1-D fields;
- flight-active is not defined beyond the spike condition; this uses more than
  one spike per flight on average;
- the paper pools 23 sessions of 6 bats; this is one demo session.

Source: Forli et al. 2025, Nature, Results and Methods ("Identification of
spatially tuned cells"), read on PubMed Central, PMC12460160.

### Our own 3-D analysis of the ripple events: its test against chance failed

This is neurospatial's own analysis, recorded in
`forli_2025.OWN_3D_ANALYSIS`. **It is not the paper's replay analysis, and its
numbers are not comparable with the paper's.** The paper's replay analysis was
1-D, along clustered flight paths, which neurospatial cannot build yet. Here the
authors' ripple events are decoded in the room's 3-D voxels instead.

The property, fixed before the run: windows around ripple events are judged
trajectories more often than the same windows after circularly shifting the
spikes, above the 95th percentile of each of two nulls (20 draws each, seed
2026).

| | Windows judged trajectories, of 2,535 |
| --- | --- |
| ripple events | 2 |
| every unit shifted by its own offset | 0 to 2, 95th percentile 2 |
| all units shifted by one common offset | 0 to 6, 95th percentile 4.1 |

**The property was not met, and this says nothing about replay in this
session.** A count this small cannot separate the events from their nulls, and
these maps cannot show a trajectory:

- 3-D place fields barely reproduce between halves of the session (median
  Spearman correlation 0.15, above);
- held-out flights decode to a median 2.2 m from the bat, against 2.4 m with the
  positions shuffled (100 ms bins, fields from the even flights, decoding the
  odd ones).

A low count here is not evidence of no replay. We planted replay into 300 of the
windows. Every spike kept its time, and its cell was drawn from these rate maps along a
real flight played 15 times faster. The rule judged 1 of the 300, 0.3%. This is a limit
of the number, not a measurement of the bat: planted events come from the model the
decoder assumes, and compression 15 is not calibrated for bats.

How it was run: `events["swr_probe2"]`, peak ± 0.15 s, overlapping windows
merged, kept inside the neural recording and clear of the file's flights; 134
units with more spikes in the flights than there are flights and at most 2 Hz;
fields over the flights from 3-D `compute_spatial_rates` (diffusion KDE,
bandwidth 0.2 m); 20 ms bins stepped by 5 ms to each window's end; judged by the rule of
`PFEIFFER_FOSTER_2013`, a MAP step under 0.6 m over at least 11 bins and at
least 1.2 m from start to end. The two distances are our choice: the published
20 and 40 cm scaled from a 2 m arena to this 5.8 m room, rounded. A shuffle per
draw takes about a minute and a half, so the test reruns the count and the first
draw of each null.
