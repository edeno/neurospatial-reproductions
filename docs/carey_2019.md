# Carey et al. (2019): rat CA1 replay on a food-or-water T-maze

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/carey_2019/).

## Validation against the paper's events

The paper's code ships its candidate events, one file per session, and each
stores the paper's joint score sample by sample. Its repository's license speaks
of software and not of data, so the files are not redistributed; a test downloads
one. So detection can be checked before any event logic.

Run on the default session, `CSC03a`, with the 50 hand-labelled SWRs:

| Step | Result |
| --- | --- |
| Our joint score against the stored one | r = 0.9999997; 99.99% of samples above 4 agree |
| `literature_methods.carey_2019` as packaged | 1,328 events against the paper's 1,654; 73.5% of the paper's overlap ours, 91.6% of ours overlap the paper's |
| With the paper's theta channel only | 1,363; 78.3% and 95.0% |
| With the paper's speed only | 1,632; 92.9% and 94.1% |
| With both | 1,678; 98.6% and 97.2% |

The score matching says the data are read right and that these 50 examples build
the published template. The gap is in two inputs, not in the score:

- **Speed, the larger part.** The paper's `dxdt.m` picks an adaptive window up to
  1 s, then smooths by 0.5 s, and thresholds 10 pixels/s. The session speed given
  to the detector is smoothed by 0.1 s, against 4 cm/s, so it crosses the
  threshold more often: of 4,628 events above the score threshold, 1,974 survive
  it against 2,516.
- **Theta channel.** `ripple_detection`'s `carey_2019` filters theta from the
  ripple channel; the paper's code uses `goodTheta`, here the reference channel
  `HS1R2`.

Nothing was tuned. Use the packaged method as it is and expect fewer events, or
pass the paper's two inputs to `Carey_candidate_detector` as
`tests/test_carey_2019.py` does.

## Worked result

**Status: tested against chance (level B). Not met: 40 sequences against a null 95th
percentile of 60.2.** This check finds 6.2% of planted replay in this session, so it
cannot show whether these events hold replay. It tests the detection and decoder, and
it is not a number of the paper, which states no count for one session.

The analysis follows the paper's code where the code and the text differ, since the
code made the published numbers.

| Step | The paper's text | Here, from its code |
| --- | --- | --- |
| Run gate for rate maps | about 4 cm/s | 5 cm/s |
| Rate maps | raw rates smoothed by a 1-bin kernel | spike counts and occupancy each smoothed by a Gaussian of 1 bin SD, then divided, as `TuningCurves.m`: `compute_spatial_rates(method="gaussian_kde")` |
| Poisson exposure | not stated | 5 ms for the 25 ms counts, as `DecodeZ.m` |
| Position bins | about 3 cm | 111 over each drawn path: 2.76 and 2.86 cm on this session, 2.3 cm on R042 |
| Largest step of a sequence | 40 cm | 13 bins, 17 for R042 |

`gaussian_kde` weighs two bins by the straight-line distance between their centres;
the code weighs them by the number of bins between them along the path. The two
differ only where the drawn path bends. On this session's own counts and occupancy,
of the cell-bin rates above a thousandth of the cell's peak, 253 of 1,751 (left) and
304 of 2,194 (right) differ from `TuningCurves.m`'s by more than 1%. The package's
default, `diffusion_kde`, spreads along the track by a heat kernel, whose shape at a
one-bin bandwidth is not the code's Gaussian: 1,555 and 1,930 of them differ. The track's
ends do not matter: no occupancy lies within 7 bins of them. Before this change the
route smoothed the raw rates (`method="binned"`), as the paper's text says, and not
counts and occupancy apart, as its code does.

The whole session is counted in 25 ms windows stepped by 5 ms, on each trajectory's
own units. As in `MakeQfromS.m`, each unit's 5 ms counts are first smoothed by a
Gaussian of 2 ms SD, and the summed values are decoded with `fractional_counts=True`.
Windows with at least 4 active cells, counted from the raw spikes, are decoded, and
`replay_segments` finds sequences of at least 10 of them within each contiguous run, with the
preset `CAREY_2019`'s rules in the code's bins. Then, in the
code's order, each side keeps sequences that overlap a candidate and last at least
50 ms, and loses any that overlap the other side's. One step is not applied: the
paper's identity-shuffle filter, because in `Generate_DecSeqShuf.m`
`shuf_Q(shuf_mask)` uses row numbers as linear indices, so every shuffled time bin is
read from the session's first bin.

The criterion and both nulls were fixed in writing for events, before any decode.
The count moved to sequences before this count was seen, with the same draws and
seeds. Event counts of an earlier route at 4 cm/s had been seen by then. The spike
density was added later, once `decode_position` could take it, and written down before
it ran. By then the count without it had been seen: 43 against 45.6, also not met. The
criterion, nulls and draws did not change. Every count on this page was measured again
when `decode_position` stopped raising rates below 1e-10 Hz (see
[Against the authors' code](#against-the-authors-code)): 41 against 55.45 and 8.1, not
met. They were measured once more when the rate maps changed from smoothing the raw
rates to smoothing counts and occupancy apart, as `TuningCurves.m` does. That change
follows the paper's code; it came after both earlier results had been seen, and the
criterion, nulls and draws stayed the same.

| | Sequences | 95th percentile, 20 draws |
| --- | --- | --- |
| Our 1,328 candidates | 40 (11 left, 29 right) | |
| Maps fitted with each unit's spikes shifted | 25 to 64, median 41 | 60.2 |
| Decoded spikes all shifted by one offset | 2 to 10, median 6 | 10.0 |
| The paper's 1,654 candidates | 47 (14 left, 33 right) | 78.0 and 10.0 |

The criterion is not met. The count exceeds the second null and not the first, on
our candidates and on the paper's. The first null keeps each event's burst and
breaks only which place each cell codes, so a count of this size is what these fixed
rules give without that code: a 50 ms sequence is about two independent 25 ms
windows. The criterion asks about sequences, the count the paper makes.

Against the paper: Supplementary Fig. 6 gives 429 sequences for R050's six sessions,
with no figure per session. Here the 40 are 11 left and 29 right, a left share of
0.28 on a food-restricted day, where the paper's mean over food-restricted sessions
is 0.35. The first null gives a median of 0.38, so this one session says nothing
about that finding.

**What the number can say.** `scripts/carey_2019/planted_recall.py`
planted replay into each of the 1,328 candidates,
once on each trajectory. Every spike kept its time. Within the candidate, the cell
of each kept unit's spike was drawn from that side's rate maps along a real running
path played 15 times faster. Each was then judged by the route above.

| Planted into the 1,328 candidates, each side | Judged replay |
| --- | --- |
| Sweep along a path | 166 of 2,656, 6.2% |
| Stays in one place | 174 of 2,656, 6.6% |
| No position content | 149 of 2,656, 5.6% |

Before the two sides are compared the sweep is 10.4%: a planted sequence that also
decodes on the other side is removed. Recall depends on length: 0.3% of sweeps under
60 ms are judged (4 of 1,440), 7.6% from 60 to 90 ms, and 25.5% at 90 ms or more (99
of 388). The path stays inside the candidate, the median candidate is under 60 ms,
and the rule needs 50 ms of it, so a real sequence that runs past its candidate's
ends is not what this measures. This judge passes about one known replay in sixteen
at these spike counts, and it passes a stationary event as often. The real
candidates' 3.0% is no more than events with no content pass. It is not a rate of
replay, and a low share is not evidence that replay is absent. This is a limit of
the number, not a measurement of these rats: planted events come from the model the
decoder assumes, and compression 15 is a choice.

### Across the paper's 19 sessions

An exploratory run, with no criterion: the same analysis on the paper's own
candidates in each of its sessions. It was written down before those sessions ran,
and moved to this route before these counts were seen. `carey_2019.ACROSS_SESSIONS`
holds the numbers; `scripts/carey_2019/across_sessions.py` computes them,
and a test pins the observed ones. They were measured again when the rate maps changed
to smooth counts and occupancy apart and R044's attached time to follow `TSDtoIV.m`.
Before that they were 3,661 in all, z = -2.76, and 17 of 20 null draws reached the
observed difference; the reading below did not change. R042's bins lie up to 4.0 bins
from the code's (see the analysis choices). On R064-2015-04-23 the 5 ms grid starts at
each side's first spike. The code's starts at 0 s, because `LoadSpikes.m` reads that
session's 48 64-bit spike files as 32-bit and adds a spike at 0 s before each; that
misread is not copied here. With the code's phase the session gives 133 left and 192
right sequences instead of 132 and 186.

| | R042 | R044 | R050 | R064 |
| --- | --- | --- | --- | --- |
| Sequences here | 1,271 | 105 | 441 | 2,040 |
| The paper's sequences (Supplementary Fig. 6) | 1,257 | 95 | 429 | 1,999 |
| Events with a sequence on one side, the old count | 1,206 | 105 | 430 | 1,927 |

In all 3,857 against the paper's 3,780, without the step named above. With each
unit's spikes shifted before fitting the maps, the same total is 2,984 to 3,937 over
20 draws, median 3,393.5, and one draw reaches the observed total. So most of it is
what the rules find anyway. Four of the 19 sessions pass the 95th percentile of
their own null.

The left share looks like the paper's main finding and is not a reproduction of it.
It is 0.39 on food-restricted days and 0.59 on water-restricted days (the paper: 0.35
and 0.57), z = -2.30 with the labels permuted (two-sided p = 0.016), and it correlates
-0.62 with the share of left trials (the paper: -0.54). But the shifted maps give as
large a difference: a median of -0.29 against the observed -0.20, and 18 of 20 draws
reach it. The left share follows the share of kept units on the left (r = 0.87; 44% on
food days, 54% on
water days), and this analysis keeps units per side as the paper's code does. Why the
kept units follow the restriction was not established. So this analysis cannot tell
that shift from a bias of the decoder.

All of this is measured on our analysis. This page does not assess the paper's own
finding.

## Against the authors' code

The authors' MATLAB code runs in Octave (`scripts/carey_2019`, with a
README). `against_authors.py` there computes every number of this section, and
`tests/test_carey_2019_authors.py` checks those of the default session. Without the identity-shuffle filter it finds 3,657 sequences on the paper's
candidates in the 19 sessions, against the paper's 3,780. A line-by-line Python port,
`tests/carey_authors_route.py`, reproduces every one of them, and a realdata
test checks this. The port lets each step be swapped for neurospatial's on the same
preprocessing: the same units, tuning curves, smoothed counts and decoded rows.

| Route, on the paper's candidates in 19 sessions | Sequences | Identical to the code without the tie | The tie-free code's sequences overlapped |
| --- | --- | --- | --- |
| The authors' code | 3,657 | 2,693 | 2,889 of 3,758 (77%) |
| The authors' code, bin-1 tie removed | 3,758 | all | all |
| `decode_position` and `replay_segments` | 3,628 | 2,941 | 3,218 of 3,758 (86%) |

The first two rows differ by a bug in the code. A position bin the rat never occupied
has a NaN tuning curve, and `DecodeZ.m`'s `nansum` gives it a likelihood of exactly 1.
So a time bin whose occupied bins all score below 1 decodes to the first unoccupied
bin, bin 1. Neurospatial leaves unoccupied bins out of the prior instead.

Between the last two rows the decoders agree in 97.5% and 98.0% of rows (left and
right, R050-2014-03-29). Every row where they differ, 769 left and 897 right, has the
same cause. An active cell has exactly zero rate at neurospatial's MAP bin, and its
count there is only the tail of the 2 ms spike density, a median of 1e-87 (left) and
3e-67 (right). `DecodeZ.m` raises the rate to the count, and `0 ^ 1e-87` is 0, so
that bin is ruled out. In the Poisson likelihood a
count that small adds almost nothing, and neurospatial decodes it that way. On this
session the sequence step agrees too. On neurospatial's MAP, `replay_segments` finds
171 left and 295 right sequences and `DecSeqDetectZ.m` 109 and 194, but every one
that differs is under 50 ms: both find the same 100 left and 182 right sequences of
50 ms or more.

`decode_position` used to raise every rate below 1e-10 Hz to 1e-10 Hz. That changed
39% of the left tuning curves' cell-bin rates on this session and 35% of the right,
since a Gaussian-smoothed field falls far below 1e-10 Hz away from its peak, and it
moved the MAP bin in 1,736 of 31,439 decoded rows (5.5%) left and 2,314 of 45,495
(5.1%) right. With that floor, the last row was 3,307 sequences,
1,699 identical and 63% overlapped. Now the floor only replaces exact zeros, so the
decoder uses the rates it is given.
