# Tirole et al. (2022): rat CA1 replay of two novel linear tracks

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/tirole_2022/).

## Validation against the authors' own pipeline

The authors' MATLAB code (github.com/bendor-lab/Elife_Tirole_Huelin_Gorriz_2022
at 44ecf42) was run in Octave on these files, all nine sessions. Its outputs,
the candidate events, each RUN candidate's p-values, the significant events and
the Figure 3A table, are in `tests/data/tirole_2022/authors_octave.npz`;
`tests/test_tirole_2022_replay.py` pins every number below. Two inputs
the paper used are not in the deposit, on both sides alike: multi-unit
clusters (the multi-unit rate is built from the single units) and waveforms
(no pyramidal-cell filter; the code then uses its rate rule alone).

**Place cells.** A port of `calculate_place_fields.m` gives the code's good
place cells in all nine sessions, at 2 cm and at 10 cm, and a port of
`get_stable_cells.m` its 231 stable cells. Of those, 227 fire in local replay
of both tracks and make the rows of Figure 3A. The paper's Table 1 sums to 272
stable cells over ten sessions, and its regression uses 270.

**Candidate events.** `ripple_detection.literature_methods.tirole_2022` on the
loaded session, with the code's 2 cm place cells, against the authors'
candidates with ripple power of 3 SD or more (the gate the code applies when it
counts replay), over the nine sessions:

| Speed the detector is given | Ours | Authors' | Authors' we find | Ours they have |
| --- | --- | --- | --- | --- |
| the recording's (`rec`, from positions) | 16,636 | 19,558 | 80.4% | 94.6% |
| the file's `position.v_cm`, which the code uses | 19,660 | 19,558 | 99.96% | 99.46% |

The speed explains the gap. The file's speed is much smoother than the one
computed from the stored positions (correlation 0.88 against 0.30 between
samples 1 s apart, on the default session) and lower at rest (below 5 cm/s in
85% of samples against 58%), so fewer events fail the median-speed gate of
5 cm/s.
With the file's speed what remains sits at the rules' bounds: our extra events
are mostly exactly 100 ms long, a duration the code computes in floating point
and drops at the bound, or have ripple power just above 3 SD by the detector's
recomputation from the raw channel where the authors' stored z-score is just
below; of the 8 authors' events we miss, 5 have ripple power of 3.00 to
3.02 SD, 1 a multi-unit peak of 3.00 SD and 2 exactly 5 active place cells.

**Judging replay.** The `TIROLE_2022` preset of `neurospatial.replay` on the
authors' own RUN candidates (those overlapping a track exposure, with ripple
power of 3 SD or more), each decoded with `decode_jointly` on the 10 cm raw rate
maps of every track of the session (two, or four in Rat 2 session 1 with its
re-exposures) of the code's place cells. As the code does, each event is tested
whole (p < 0.05 against all three shuffles) and as two halves split at the
multi-unit minimum of its middle third (p < 0.025). The halves share the time
bin nearest the split, and each half keeps only the spikes on its own side of
the split (`replay_decoding_split_events.m`), so a half with no spike of its
own in that bin has it zeroed, in the event and in its shuffles. Over 7,002
track-event pairs of the nine sessions:

| | Authors' significant | Ours | Both | Authors' we find | Ours they have |
| --- | --- | --- | --- | --- | --- |
| each track | 1,658 | 1,573 | 1,502 | 90.6% | 95.5% |
| after one track is chosen per event | 1,409 | 1,379 | 1,307 | 92.8% | 94.8% |

Two runs that differ only in their shuffles agree on 96.7% to 98.0% of their
significant pairs (redrawing each of the authors' p-values from 1,000
shuffles), so shuffles explain most of the gap on our side. The rest is the
decoding, where neurospatial does what its own decoder does and does not copy
the code:

- the code raises every rate below 10^(log2(N) − log2(400)) Hz to that floor,
  and each rate raised to its spike count too, which makes an unlikely position
  less unlikely; on the default session, decoding with the code's floored maps
  passed in finds 97.5% of its significant pairs, against 94.1% without;
- the code zeroes a 20 ms time bin when no spike falls in it inside the event's
  bounds, while its last bin can reach past the event's end; the package zeroes
  a time bin by its own spikes.

The code also sets the bins the rat never crossed to 0, where the package
leaves them out, but every track's 10 cm map in these sessions has time in
every bin, so this adds nothing to the gap.

With those two steps reproduced, the stored weighted correlations come back
to within 1e-6 for 99.75% of the default session's 806 track-event pairs;
neurospatial's decoding gives 72.5% of the 804 with a defined score within 0.01 (r = 0.967).
The halves' stored scores come back to within 1e-6 for 99.56% of 906
track-half pairs when each half's bins are zeroed by its own side's spikes,
including all 206 pairs whose shared bin has spikes on the other side only;
zeroed by every spike in the bin, only 2.4% of those 206 do. `TIROLE_2022` now
requires 5 time bins, as the code scores an event or a half, where it required
5 active cells, which the code applies when it selects candidates.

## Worked result

**Reproduced (level A).** The paper's Figure 3A: "contextual rate modulation was
expressed across local awake replay events (Figure 3A; RUN: B = 0.05, F(1,268)
= 186, p<0.001, R2 = 0.41)". Each stable place cell's difference in peak
in-field rate between the tracks predicts its difference in peak rate during
the local replay of each track while the rat runs.

The criterion was fixed before the run: over the nine sessions, a slope within
0.01 of 0.05, R² within 0.1 of 0.41 and p < 0.001. From our judged events, one
track chosen per event by the code's rule, local events (those during that
track's exposure), the code's stable cells (a peak above 1 Hz in both halves of
the laps on both tracks) and least squares:

| | Cells | B | R² | F |
| --- | --- | --- | --- | --- |
| Paper (10 sessions) | 270 | 0.05 | 0.41 | F(1,268) = 186 |
| Authors' code in Octave (9 sessions) | 227 | 0.0502 | 0.430 | F(1,225) = 169.6 |
| Ours (9 sessions) | 225 | 0.0538 | 0.464 | F(1,223) = 193.3 |

The Python chain run on the authors' own significant events gives the Octave
row exactly (the same 227 cells), so the remaining difference is our judging.

The criterion was first evaluated with a port of the choice between tracks
that kept both tracks of every event of the code's exception (first half
significant on one track, second half on another): B = 0.0537, R² = 0.461,
F(1,223) = 190.5. The code applies its 60% rule to those events too, so an
exception keeps both tracks only when neither reaches 60%. The port was
corrected after that result was seen; on the authors' own verdicts it now gives
the code's choice on all 209 events significant on several tracks. The
correction drops one track from each of two of our events (tracks the code
drops from them too) and gave B = 0.0538, R² = 0.462, F(1,223) = 191.6.

Two places where our judging did not follow the code were then found, and both
were changed after those results were seen (2026-12-04). Each half now has the time bin
it shares with the other zeroed when none of the half's own spikes (those on its
side of the split) fall in it, as `replay_decoding_split_events.m` and
`replay_scoring.m` do; before, any spike in the bin kept it. And `TIROLE_2022`
now counts shuffles as the code does, k/n with ties counted
(`replay_significance.m`), instead of (k + 1)/(n + 1). Judged again, the events
give the row above. All three readings meet the criterion.

What could not be matched: Rat 4 session 1 is not in the deposit; candidates
come from single units only, on both sides; there is no pyramidal-cell filter
without waveforms; our decoding and shuffles are neurospatial's; and the
choice between tracks in Rat 2 session 1, the session with four tracks, may
differ from the paper's. `number_of_significant_replays.m` takes a re-exposure
option: our Octave run and the port pass `[]`, while the authors' pipelines
pass `2` (`remapping_pipeline.m`) or `[1,3;2,4]` (`batch_analysis.m`, a value
that matches none of the function's options). The paper does not say which
made Figure 3A. Under `[]` an event significant on track 1 and on its
re-exposure keeps either only with a 60% share; under `2` the first exposures
and the re-exposures are judged apart, so an event can count for both. With
`2`, that session's final events on tracks 1 and 2 go from 60 and 119 to 66 and
133, and ours gives B = 0.0541, R² = 0.471, F(1,223) = 198.3.
