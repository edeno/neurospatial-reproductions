# Huszár et al. (2022): mouse CA1 on a figure-eight maze, with sleep and ripples

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/huszar_2022/).

## Candidate events

Yang et al. defined ripple events as population bursts holding an LFP ripple. The
combined spiking of "all recorded CA1 pyramidal cells" in 1 ms bins, convolved
with "a 15-ms Gaussian kernel", triggers at "3 standard deviations above the mean
of all 1-ms bins within NREM epochs", and each event runs until the rate returns
to that mean. An event must contain a ripple, last 50 to 500 ms, fall in "quite
awake immobility or NREM", and have "at least five distinct pyramidal cells".

`ripple_detection.literature_methods.yang_2024` implements this. Its inputs here
come from the file:

- the ripples are the file's table. **The paper does not state how its LFP
  ripples were detected, and this table may have been made differently.** It says
  only "ripple events were detected from the pyramidal layer LFP"; Huszár et al.'s
  table follows the stated `bz_FindRipples` rule.
- the NREM rows are the file's sleep scoring, which the paper's state scoring
  describes.
- **the pyramidal cells are not in the file**, so the population is every sorted
  unit. No firing-rate cut stands in for the classification.
- the awake candidates are those on the maze while the file says Awake. The paper
  states no speed for "immobility".

`ripple_detection` is not in the `datasets` extra. Install it with
`pip install 'ripple_detection @ git+https://github.com/Eden-Kramer-Lab/ripple_detection@0eddae64a5ebf7b810fb1ec693643b1673650142'`.

```python
import numpy as np
from ripple_detection.literature_methods import Recording, run_method

from neurospatial.datasets import load

rec = load(
    "huszar_2022", "sub-e14-2m3_ses-e14-2m3-201017"
)  # 34 units, 5.4 GB of counts
last = max(train[-1] for train in rec.spike_times)
grid = np.arange(int(np.ceil(last * 1000)) + 2) / 1000
# One row per ms: a count belongs to the millisecond it falls in.
multiunit = np.column_stack(
    [
        np.bincount(np.searchsorted(grid, train, side="right") - 1, minlength=grid.size)
        for train in rec.spike_times
    ]
)
maze, awake = rec.epochs["maze"], rec.epochs["awake"]
starts = np.maximum(maze[:, 0, None], awake[:, 0])
stops = np.minimum(maze[:, 1, None], awake[:, 1])
eligible = np.column_stack([starts[stops > starts], stops[stops > starts]])
recording = Recording.from_arrays(
    grid,
    1000.0,
    multiunit=multiunit,
    pyramidal=np.ones(rec.n_units, dtype=bool),  # no labels: every unit
    sleep_intervals=rec.epochs["nrem"],
    external_ripples=np.column_stack(
        [rec.events["ripples"], rec.events["ripple_peaks"]]
    ),
)
events = run_method("yang_2024", recording, behavior_intervals=eligible)
```

`ripple_detection` keeps one float64 per sample per unit and copies the selection,
which is 190 GB for 376 units over 7 hours at 1 kHz, twice that during the copy. For a large session pool the
counts for the rate and count active units from the spike times, as
`tests/test_huszar_2022.py` does. That test shows the two give the same
events, within rounding, on the session above.

## Agreement with the authors' events

The event file `ripple_detection`'s notes name,
`e13_26m1_210913.rippleHSE.events.mat`, is a pickle-free MATLAB file in the paper's
GitHub repository (it is not in the Zenodo archive). **Its session is not in this
dandiset**, whose four sessions of that mouse are 211019, 211116, 211119 and
211124, so it cannot be compared with these files. The repository does hold that
session's spike times, which test the list itself (below).

The same repository holds Yang et al.'s analysis file for `e15_13f1_220118`, a
session of this dandiset: 20 ms bins with an event id on each ripple bin, in a
pickle-free MATLAB 7.3 file. Its matrix has 363 columns, the 363 units of the NWB
file in the same order (per-unit spike counts correlate above 0.999), so it is on
this clock. Event by event on the whole session:

| | |
| --- | --- |
| Their events | 4,088 |
| Our events | 7,536 |
| Their events overlapped by ours | **94.3%** |
| Our events overlapped by theirs | **50.1%** |

Both causes are named, and nothing was tuned:

- **Why half of ours are not in their file.** Their events end sooner, and the file
  keeps the longer ones. Their code, `find_HSE`, ends an event where the z-score of the
  rate over all bins falls below the mean raw count per ms, 0.75 here. That is a units
  slip: it is not the mean. The code also notes a minimum of about 100 ms for decoding.
  Their matched events last 100 ms against our 178 ms. With our trigger, an end at that
  same rate and 80 ms or longer, we have 4,353 events, and the two shares are 96.0% and
  89.7%.
- **Why 5.7% of theirs are missed.** Of the 232, 145 peak below our trigger of 3 SD,
  and the other 87 lie in a rise above the NREM mean longer than the paper's 500 ms,
  which the tighter bound splits: with it 4.0% are missed. Normalizing over all bins,
  as `find_HSE` does, is worse (88.3%).

**Their list was made from every unit.** On `e13_26m1_210913`, whose spike times and
cell types are in the paper's repository, `find_HSE`'s rule on all 482 units finds
86.8% of their 4,266 stored events to 1.5 ms at both ends, and on the 422 pyramidal
cells 0.4%. So pooling all sorted units here matches what was run, though the Methods
say pyramidal cells.

## Worked result

**Status: a test against chance of our own analysis, level B.** This is neurospatial's
method on Yang et al.'s candidates, **not the paper's analysis**. Yang et al.
judge replay by distance to a UMAP manifold and trajectory length against
shuffles, which states no cutoff or shuffle count and is not a preset in
`neurospatial.replay`.

**What was tested, fixed in writing before any event was decoded:** awake ripple
candidates are judged trajectories more often than the same windows after
circularly shifting the spikes.

- The session, by rule: the most units among those meeting Yang et al.'s inclusion
  with one figure-eight recording, `sub-e15-13f1_ses-e15-13f1-220117` (376 units,
  35 trials, 20 candidates).
- Fields from the 325 units with `has_place_field`, over the first recording at
  `min_speed`, with `compute_spatial_rates` on `rec.env`.
- Decoded in 20 ms bins stepped by 5 ms to each event's end; judged by
  `PFEIFFER_FOSTER_2013` unchanged: a MAP step under 20 cm over at least 11 bins and at least 40 cm from
  start to end, geodesic on the closed loops.
- Two nulls, 20 draws each (seed 2022): every unit shifted by its own offset, and
  all units by one common offset, circularly over the recording, by at least 10 s.

**Result: met.** 5 of the 20 candidates are judged trajectories (25%). Every one of
the 40 shifted draws judges none. Looking at the decoded paths, the 5 run smoothly
along one arm, most from the corner the mouse sits at.

As a check that these maps can show a trajectory, also fixed beforehand, held-out
laps decode to a median 2.0 cm from the mouse, against 69.6 cm with positions
shuffled.

Read this as evidence that neurospatial finds sequences in these candidates, not
as a rate of replay. Twenty candidates in one session is a small count, and since every
null draw is 0, the criterion would pass on 1 of the 20. Yang et al.'s "about 33% of
the awake SPW-Rs were significant replays" measures something else, and is not compared.

**This judge misses most planted replay, so a low count would not be evidence of
absence.** We planted replay into the 20 windows. Every spike kept its time, and its
cell was drawn from these rate maps along a real running path played 15 times faster.
`PFEIFFER_FOSTER_2013` judged 26 of 300, 8.7%, against 0.7% for events with no content
and 0.3% for events that stay in one place. Its 20 and 40 cm are a rat's in a 2 x 2 m
arena, used unchanged on this 79 cm maze. Planted events come from the model the decoder
assumes, and compression 15 is not calibrated for mice: at that speed a mouse's path
often falls short of 40 cm. This is a limit of the number, not a measurement of the mice.
