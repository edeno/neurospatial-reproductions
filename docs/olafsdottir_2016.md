# Ólafsdóttir et al. (2016): CA1 and deep MEC on a Z-track, then rest

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/olafsdottir_2016/).

## Worked result

**Not possible yet.** The paper's number is the share of the rest's candidate
events judged replay: "Robust events, with an individual P-value of less than
0.2, were accepted as replay events and submitted to further analyses (1,826 out
of 4,382 putative events)", 41.7% pooled over its 11 sessions. It gives no share,
and no candidate count, per session. Before any analysis of these data we fixed
the criterion: on the default day, the share judged replay lies within 10 points
of 41.7%, from 31.7% to 51.7%.

The route, on `R2336-2015-11-01`:

- **Place cells**: the paper asks that a cell's "firing field's peak firing
  rate exceeded 1 Hz and was at least 20 cm long". It does not say what bounds
  a field; here, as in the 2017 paper, a field is contiguous bins above the
  cell's mean rate on the track. So a CA1 unit is a place cell with a field of
  20 cm or more above its mean rate and a peak above 1 Hz, in the outbound or
  the inbound map (2 cm bins, 3 cm/s, a Gaussian of sigma 10 cm, the last 10 cm
  of each end and 5 cm around each corner left out). The paper excludes
  interneurons by "narrow waveforms and high firing rates" with no numbers; we
  chose a mean track rate above 5 Hz before the run. 52 of 56 CA1 units.
- **Candidates**: `literature_methods.olafsdottir_2016` (place-cell multi-unit
  activity in 1 ms bins smoothed by 5 ms, above its mean by 3 SD, bounded at the
  mean, at least 40 ms, at least 15% of the place cells active) on the rest alone,
  at 1 kHz: 1,118 events. CA1 ripple power (150 to 250 Hz, wire T9.1) is 10.6
  times higher inside them than in the rest outside them.
- **Judged** with `OLAFSDOTTIR_2016` as packaged: each event decoded in 10 ms bins
  from its start to its last ms with the outbound and the inbound maps, each
  tested against 100 rotations of the place cells' maps, the smaller p kept,
  replay at p = k / n < 0.2. The preset runs the line fit of the paper's
  Supplementary Software (`lineTraj_decode.m`, `decode_calcPosterior.m`): speeds
  from 1 m/s (the Methods say 2), nothing beyond the track, lines on the track
  for at least a third of the time bins, time bins without spikes set to 0.

**688 of 1,118 (61.5%) are judged replay, so the criterion is not met.** The
run fixed beforehand judged with the preset as then packaged (the line fit of
Davidson et al.: speeds from 2 m/s, the median band mass beyond the track, time
bins without spikes kept) and counted spikes to one ms before each event's end:
681 (60.9%), also not met. The change to the paper's code was decided after that
result was seen; both are pinned.

The gap is not in neurospatial's line fit: the paper's code, ported to a test and
run with the Methods' shuffle (rotations of 1 to n_bins - 1 bins) on 30 of these
events, judges 21 replay where the preset judges 20, all 20 by both. Given
Davidson's median beyond the track instead of its zeros, the port calls one more
of the 30 replay; its 1 m/s floor, its third-of-the-event rule and its division
by the time bins with spikes change none of them. What
these files cannot settle is which events and cells the paper judged: it gives no
share or candidate count per session (1,118 here against its mean of 398), its
interneuron cut is unstated, and this day holds 56 CA1 units where Supplementary
Table 1 lists 71 or 48 place cells for R2336.

The tests `test_worked_result_share_of_candidates_judged_replay`,
`test_worked_result_as_first_run` and `test_the_papers_code_against_the_preset` in
`tests/test_olafsdottir_2016.py` pin these numbers.

## Awake replay at the corners (2017 paper)

**The question.** Ólafsdóttir, Carpenter & Barry (2017, Neuron 96, 925-935)
looked at replay on the track itself. The rat stopped at each corner of the Z
for food, and the paper asks whether replay there depends on what the rat is
doing: in the first and last 5 s of a stop ("engaged", just after arriving and
just before leaving) or in the time between ("disengaged"). It reports that
engaged reactivations mostly decode to the direction the rat is running (62.26%,
against 52.19% when disengaged), and that 36.88% of engaged and 38.60% of
disengaged putative trajectory events are replay.

The paper recorded eight rats over 24 sessions, among them the six rats of this
deposit, and says its data are available on request; it lists no sessions, so
that these 10 days are among its 24 is inferred from the rat IDs. Its numbers
are pooled over sessions, so they are compared here with numbers pooled over
the deposit's days.

The loader gives what the analysis needs. `rec.epochs["corner_stops"]` holds
each stay at a corner, from arriving within 20 cm of it (along the track) to
the last sample that near before the rat is 40 cm away. The paper gives no
distance. Of the samples below 3 cm/s (session speed) within 40 cm of a corner, 87% are within
20 cm of it on the default day and 73% on `R2192-2014-09-17`
(`scripts/olafsdottir_2016/corner_stops.py`).
`rec.params["corner_stop_direction"]` gives the run each stop arrived on. The
paper calls a reactivation congruent when its arm belongs to "the run the
animal was carrying out at the time of the event"; here that is the run the rat
arrived on. After most stops the rat goes on in that direction, but not
always: 6 of the default day's 147 stops, and 7 of `R2192-2014-09-17`'s 91,
end with the rat leaving on the side it came from (after one stop on each day
the trial ends first). `rec.epochs["engaged"]` and `["disengaged"]` are the paper's
sections: the first and last 5 s of a stop and the time between, a stop shorter
than 10 s engaged throughout, and sections under 2 s left out.

```python
import numpy as np
from ripple_detection.literature_methods import Recording, run_method

from neurospatial.datasets import load

rec = load("olafsdottir_2016")
place_cells = [...]  # your CA1 place cells, by unit id
names = list(rec.units.index)
track = rec.epochs["track"][0]
grid = track[0] + np.arange(round((track[1] - track[0]) * 1000)) / 1000.0
# One row per ms of the track trial: a count belongs to the millisecond it falls in.
multiunit = np.column_stack(
    [
        np.bincount(
            np.searchsorted(
                grid, train[(train >= grid[0]) & (train < track[1])], side="right"
            )
            - 1,
            minlength=grid.size,
        )
        for train in (rec.spike_times[names.index(u)] for u in place_cells)
    ]
)
# The Barry lab's speed of each frame, defined where the big LED is lost too.
speed = np.interp(grid, rec.times, rec.params["lab_speed"])
signals = Recording.from_arrays(
    grid,
    1000.0,
    multiunit=multiunit,
    place_cells=np.ones(len(place_cells), dtype=bool),
    speed=speed,
)
# Events wholly inside an engaged section, the rat below 3 cm/s throughout.
engaged = run_method(
    "olafsdottir_2017",
    signals,
    behavior_intervals=rec.epochs["engaged"],
    analysis="trajectory",  # adds 15% and more than 5 place cells active
)
```

### What was run

Fixed in writing before any candidate event on a track was detected or judged
(the constants above `SEED_2017` in `tests/test_olafsdottir_2016.py`),
then corrected in four places after earlier results were seen (below):

- **Which days.** The paper's rule: a session enters if the median error of
  decoding the running rat in 500 ms bins is at most 30 cm. Here the place
  cells' outbound and inbound maps over all runs decode each run with its own
  direction's maps; the error is the distance along the track from the most
  probable bin to the rat, in bins where it runs faster than 10 cm/s. All 10
  days pass, at 5.1 to 20.5 cm. (`R2192-2014-10-01` entered after the first
  run, once the reader kept the spikes before its zero-filled file: the rule
  was every day the deposit's files can be read for, so the analysis did not
  change.)
  The paper's other exclusion (R2336's day 4, headstages disconnected in the
  rest) cannot be applied: the deposit does not number days, and neither R2336
  rest is short.
- **Place cells**, the paper's rule on its 2017 maps (2 cm bins, Gaussian of
  sigma 10 cm, ends and corners left out, speed above 10 cm/s): "firing greater
  than its mean rate for 20 contiguous bins", 40 cm, and a peak above 1 Hz, in
  either direction. Interneurons, "narrow waveforms and high firing rates" in the
  paper, are a mean track rate above 5 Hz, our choice, as in the 2016 result.
  24 to 65 place cells a day.
- **Speed**, for the maps' 10 cm/s, the decoding error's running bins and the
  events' 3 cm/s: `rec.params["lab_speed"]`, the Barry lab's own position code
  (see Analysis choices).
- **Candidates**: `literature_methods.olafsdottir_2017` on the track trial at
  1 kHz (place-cell multi-unit activity smoothed by 5 ms, above its mean by 3 SD,
  bounded at the mean, at least 40 ms, the rat below 3 cm/s throughout), kept
  when wholly inside one engaged or disengaged section.
  `analysis="trajectory"` adds the paper's 15% and more than 5 place cells.
- **Trajectory events judged** by `OLAFSDOTTIR_2017` as packaged: each
  direction's posterior in 10 ms bins scored, the direction with the higher
  score kept with its own p, replay at p = k / n < 0.025, k the shuffles of 100
  scoring at least as high.
- **Reactivation events** decoded from their summed spikes with both
  directions' maps in one posterior (`neurospatial.decoding.decode_jointly`);
  the arm of the six (three arms, two directions) with the most posterior is
  the event's, congruent when its direction is the run the rat arrived on.
  Chance is the paper's cell-ID shuffle: each active place cell's spikes given
  to a silent one, 100 times.
- **Criteria.** A, the worked result: pooled over the days, the share of
  trajectory events judged replay lies within 10 points of the paper's pooled
  38.1% (513 of 1,347; the paper gives 149 engaged and 364 disengaged replay
  events, and 36.88% and 38.60%, so 404 and 943 putative events, inferred).
  B, the paper's main finding: engaged reactivations are congruent more often
  than chance and than disengaged ones, each by the paper's bootstrap (more
  than 97.5% of 10,000 resamples).

**Corrected after earlier results were seen.** Each correction came after the
results before it were seen; every earlier result is kept below and pinned
beside the latest.

- *Place fields.* The first run took fields of 20 cm (10 bins), the 2016
  paper's length, though the rule written beforehand says the 2017 paper's 20
  contiguous bins. The corrected run takes 40 cm, which leaves 0 to 6 fewer
  place cells a day.
- *The reactivation decode.* The first run decoded each direction on its own,
  each posterior summing to 1, reading "two posterior probability matrices
  were generated for each event" as two separate decodes. That misreads the
  Methods. They sum each arm's probability over the two directions "to
  identify which arm was being expressed most strongly", and they normalize a
  posterior to sum to one only in the trajectory analysis, listed as an
  exception to the reactivation decode. Their congruence measure, (Pc − Pi) /
  (Pc + Pi) with Pc and Pi the probability on the congruent and incongruent
  runs, would be 0 for every event if each direction summed to 1. So the two
  directions share one scale, as in `decode_jointly`.
- *The count of shuffles.* The runs above judged with `OLAFSDOTTIR_2017` as
  then packaged, p = (k + 1) / (n + 1) < 0.025, which allows 1 shuffle as high.
  The paper calls replay a score above the 97.5th percentile of its 100
  shuffles, which allows 2; the preset now counts p = k / n (decided
  2026-12-04, after the 40 cm run was seen).
- *The speed.* The runs above took the session speed (`compute_speed`'s
  defaults), which is unknown wherever the big LED is not found, and
  `ripple_detection` leaves out an event with any sample of unknown speed.
  It was then decided (2026-12-04, after the readings above were seen) that
  every speed comes from the Barry lab's position code, as the paper's lab
  computes it: `rec.params["lab_speed"]`.

### Results

**Criterion A is met, but only by a reading chosen after three others were
seen, so it is not counted as reproduced: 218 of 563 trajectory events (38.7%)
are judged replay at the lab's speed**, inside 28.1% to 48.1%. The readings, in
the order they were made:

1. the run fixed beforehand (20 cm fields, session speed, (k + 1) / (n + 1)):
   97 of 325 (29.8%), met;
2. 40 cm fields: 99 of 372 (26.6%), not met;
3. the paper's count, k / n: 127 of 372 (34.1%), met;
4. the lab's speed: 218 of 563 (38.7%), met.

| Pooled over 10 days | Engaged | Disengaged | Pooled | Paper |
| --- | --- | --- | --- | --- |
| Lab's speed: putative trajectory events | 151 | 412 | 563 | 404, 943, 1,347 |
| Lab's speed: judged replay by `OLAFSDOTTIR_2017` | 65 (43.0%) | 153 (37.1%) | 218 (38.7%) | 36.88%, 38.60%, 38.1% |
| Lab's speed, counted as (k + 1) / (n + 1) | 59 (39.1%) | 134 (32.5%) | 193 (34.3%) | |
| Session speed: putative | 73 | 299 | 372 | |
| Session speed: k / n | 24 (32.9%) | 103 (34.4%) | 127 (34.1%) | |
| Session speed: (k + 1) / (n + 1) | 21 (28.8%) | 78 (26.1%) | 99 (26.6%) | |
| First run (20 cm fields, session speed): putative | 63 | 262 | 325 | |
| First run: k / n | 24 (38.1%) | 94 (35.9%) | 118 (36.3%) | |
| First run: (k + 1) / (n + 1) | 19 (30.2%) | 78 (29.8%) | 97 (29.8%) | |

The pooled share is now close to the paper's, but engaged events are replay more
often than disengaged ones here (43.0% against 37.1%), where the paper found
them alike. Two things to know about these numbers:

- **Fewer events.** 563 putative trajectory events on 10 days, against the
  paper's 1,347 on 24 sessions. At the session speed there were 372: in the
  default day's corner stops that speed is unknown in 19.0% of the samples,
  where the big LED is not found at or next to them, and `ripple_detection`
  leaves out an event with any sample of unknown speed (counting those samples
  as slow gives 613 trajectory and 2,213 reactivation candidates instead of
  372 and 1,236). The lab's speed is known at every frame, so it leaves none
  out (563 and 1,757).
- **The lab's head position.** The lab's code weights the little LED by the
  share of frames it was found in (4% to 25% on the track) and fills its gaps
  linearly, so it can pull the head position, and the speed, towards a straight
  line between distant frames. The analysis follows the code.

**Criterion B is met by the same late reading, so it is not counted as
reproduced either.** With both directions decoded on one scale, as the Methods
do, at the lab's speed:

| Reactivation events, pooled | Engaged | Disengaged |
| --- | --- | --- |
| Congruent | 314 of 506 (62.1%) | 710 of 1,251 (56.8%) |
| Cell-ID shuffle chance | 47.4% | 50.4% |
| Resamples above chance | 100% | 100% |
| The paper | 62.26% | 52.19% |

Engaged events are more congruent than disengaged ones in 97.8% of resampled
differences, just over the 97.5% asked. At the session speed the same decode
gave 165 of 273 engaged (60.4%, chance 48.9%) and 578 of 963 disengaged (60.0%,
chance 51.3%), with engaged above disengaged in 55.3% of resamples: not met.

The first run's decode, each direction normalized apart, gives engaged
reactivations congruent in 111 of 273 (40.7%) against a chance of 49.9%
(0.06% of resamples above chance), and disengaged ones in 509 of 963 (52.9%,
chance 48.1%), at the session speed with 40 cm fields. With 20 cm fields, as
first run, it gave 122 of 282 (43.3%, chance 50.5%) and 519 of 994 (52.2%,
chance 48.2%). That decode cannot tell the directions apart: on the default
day's runs, with the lab's speed, its arm of six names the direction the rat is
running in 1,354 of 2,561 bins of 500 ms with spikes (52.9%, near a coin's
rate); the joint decode names it in 1,963 (76.7%). With the session speed the
counts were 1,333 and 1,977.

The 2017 tests load the 10 days, run the analysis at the lab's speed, at the
session speed and as first run, and take about 15 minutes.

`test_2017_every_day_enters_by_its_decoding_error`,
`test_2017_worked_result_share_of_trajectory_events_judged_replay`,
`test_2017_congruence_decoded_jointly`,
`test_2017_congruence_pre_registered_separately_normalized`,
`test_2017_events_with_an_unknown_speed_are_left_out` and
`test_separate_decodes_cannot_tell_the_running_direction` in
`tests/test_olafsdottir_2016.py` pin these numbers;
`olafsdottir_2016.AWAKE_RESULT` and `AWAKE_CONTENT` record them.
`scripts/olafsdottir_2016/corner_stops.py` measures the corner
stops' speeds and directions with the session speed, on which the 20 cm corner
zone was chosen before any candidate was detected; it is left on that speed.
