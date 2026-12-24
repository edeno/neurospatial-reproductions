# Bhattarai et al. (2020): rat CA1 replay in a spatial sequence memory task

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/bhattarai_2020/).

## Worked result

**Status: not possible yet.**

The finding to reproduce: about half of the candidate replay events are significant
replays of the current trajectory. The paper: "We found 2,573 candidate replay
events that are related to the current trajectory (correct path in the current
block)" (Results); "An event was considered as a significant replay if P < 0.05
(n = 1342; 52.2% of candidate replay events" (SI Appendix). Table S1 lists each
set: 278 candidates and 153 replays for `rat2_set2`, and its columns do sum to
2,573 and 1,342.

**Why it is not possible yet.** A candidate must coincide with an SWR detected on
two tetrodes, and the archive holds one channel, whose ripple power rises little at
population bursts. That channel is clipped, but the clipping is not why the count is
low (below).

**The attempt, with the paper's recipe and preset.** On the default set:

- complex-spike units by the paper's rule; for each block, binned rate maps on
  `rec.params["sequence_tracks"]` (2 cm, bandwidth 6 cm, above 4 cm/s, forced and correct
  free-choice trials);
- place cells: units `detect_place_fields` finds a field in, our choice as the
  design states, not the paper's three criteria. Each set's union is close to
  Table S1's count (36 against 31 here; 550 against 497 over the sets);
- candidates: `ripple_detection.literature_methods.bhattarai_2020` at commit
  0eddae64, power as the squared signal, the last spike of the 300 ms window as the
  event's end, each block's place cells, within the reward period of its
  free-choice trials;
- `bhattarai_2020_ripples` refuses fewer than two channels, so the file's channel
  fills both columns. Their mean is that channel's own power; no second signal is
  made up;
- decoding in 20 ms windows stepped by 10 ms, judged with `BHATTARAI_2020`.

Each event's 20 ms windows start every 10 ms from its first spike. The last window is
the first to reach its last spike, and it is cut there, so every spike is in a window.
The paper does not say how it handled the end of an event.

The criterion, fixed before any null ran: the share of candidates judged replay
exceeds the 95th percentile of the same share with cell identities permuted within
each block (20 draws, seed 2026). **It was met, narrowly, and this is not firm.**

| | Candidates | Replays | Share | Permuted cells, 95th percentile |
| --- | --- | --- | --- | --- |
| Paper, `rat2_set2` (Table S1) | 278 | 153 | 55.0% | |
| Ours, the paper's recipe | 37 | 11 | 29.7% | 27.3% |
| Ours, the same bursts with no SWR requirement | 534 | 148 | 27.7% | 19.9% |
| Paper, all 25 sets | 2,573 | 1,342 | 52.2% | |
| Ours, the paper's recipe, all 25 sets | 187 | 42 | 22.5% | not run |
| Ours, no SWR requirement, all 25 sets | 5,019 | 1,024 | 20.4% | not run |

Only the second row is the attempt. The others are the paper's numbers and
diagnostics, stated beside it and not part of the criterion.

`BHATTARAI_2020` now leaves shuffles that tie an event out of the count, as the
paper counts the shuffles "greater than" the event. This changed on 2026-12-04,
after these results were seen. It moved the bursts with no SWR requirement from 147
to 148 replays (27.5% to 27.7%); the attempt's 11 of 37 and its 27.3% did not move.
The 20.1% recorded for the bursts before is not what the committed test computes:
it gives 19.9% under either count. The all-25-sets rows, the extra-window counts,
the 200-draw percentile and the planted events below were measured with ties
counted and have not been run again.

**Why the verdict is not firm.** The share clears the bar by one event of 37, and one
of the 20 draws is above it (32.4%). With 200 draws the 95th percentile is 27.0%, and
6 draws reach 29.7%. Adding one more window at each event's end, which holds only
spikes the window before already holds, gives 8 of 37 (21.6%, against 32.4%), which
fails. Over the 25 sets the same extra window gives 40 and 1,064 where the table has
42 and 1,024, so it does not favour either side. Read this as: on 37 events, the test
cannot tell these candidates from the null.

**What the number can say.** We planted replay into the 37 windows. Every spike kept
its time, and its cell was drawn from these rate maps along a real running path played
15 times faster.

| Planted into the 37 windows, 8 times each | Judged replay |
| --- | --- |
| Sweep along a path | 55 of 296, 18.6% |
| Stays in one place | 48 of 296, 16.2% |
| No position content | 24 of 296, 8.1% |

The same sweep is judged 21.6% of the time on the 534 bursts. So this judge passes
about one known replay in five at these spike counts, and it passes a stationary event
almost as often. Neither 29.7% nor a lower share is a rate of replay, and a low share
is not evidence that replay is absent. This is a limit of the number, not a measurement
of these rats: planted events come from the model the decoder assumes, and compression
15 is a choice.

Where the difference from the paper comes from:

- **The SWR gate.** With five place cells this channel gives 0.12 SWRs per correct
  trial in the reward period over the 25 sets (0.49 on this set), against the paper's
  0.61 (p. 693). Do not compare with the paper's 132,665 SWRs: its 76,609 in the reward
  zone would be 19 per trial, so that count is at another stage. The bursts themselves
  are in the paper's range: over the sets they correlate with Table S1's candidates at
  r = 0.81 (319 against 313 on `rat2_set1`, 534 against 278 here).
- **Probably the channel, not its rails.** The low count does not come from clipping.
  The rails sit in running, and the crossing rate does not follow them over the sets
  (Spearman 0.15). Clipping a clean set harder raises the count. A threshold from
  samples far from a rail doubles the reward-zone count, no more: taken from clean,
  still or reward-period samples it gives at most 0.24 SWRs per correct trial, not
  0.61. The likelier cause, which is inferred, is which channel this is. Its ripple is
  weak. In the reward period population bursts raise its 100-250 Hz power only 1.4
  times. At rest, away from any rail, power rises 1.7 times at 160 to 190 Hz, over 1.3
  times at 300 to 400 Hz, a small peak in at least 20 of the 25 sets, and a median 17% of bursts
  stand out from moments 0.5 s away (5% by chance).
- **The events are longer.** The recipe's last 232 ms and the bursts 244 ms (the paper:
  151.9 +/- 61.5 ms). The paper does not say how an event ends. Ending at the next
  silence gives 174 ms.
- **A short event has few shifts.** An event of n time bins has n - 1 distinct circular
  shifts, so under 20 time bins, p < 0.05 means no shift fits as well. With permuted
  cells the test still calls about 17% of events replay at alpha 0.05.

The decoder is not the cause. With the procedure of the paper's Fig. 3A, posterior
averaged by true position, error is 3.6 cm on this set and 5.8 cm over the sets,
against Table S1's 5 and 6.56 cm. Nothing was tuned to close the gap.

Level: no published replay number is reproduced. Reproduced at level A: 648 of 698
units are complex-spike cells by the paper's rule, exactly the paper's number.

Source: Bhattarai, Lee & Jung 2020, PNAS 117:689-697, Results; SI Appendix, "SWR
events", "Replay events" and Table S1.
