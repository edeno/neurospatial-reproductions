# Igata et al. (2021): rats learn a new route and CA1 replays it

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/igata_2021/).

## Worked result

**Status: not possible yet. Nothing here is presented as replay.**

The paper defines trajectory events and plots their share, but states no share in
the text, so there was no number to match. The question was whether the paper's
candidate events, decoded and judged here, show replay. The answer on these files
is that the test cannot tell.

**The detector stops at candidates.** `ripple_detection`'s `igata_2021` finds
population-rate bursts, and has no speed rule on events. The Gaussian-mixture
split the SI applies next is under-specified. The 4,121 events it found in 1 h of
ripple-free simulated spikes were candidates too.

**The baseline was fixed in writing before any detection.** Each unit's spikes
were shifted circularly by their own offset (20 draws, seed 2026), which destroys
synchrony, and the detector was run again. Each candidate's ripple power was also
compared with 100 random stopped windows of its duration. Candidates "stand out"
if they outnumber the 95th percentile of the null counts and more than 5% beat
those windows. An event "survives" if it beats the windows and its peak rate tops
the 95th percentile of null peaks.

| Session | Stopped candidates, per stop minute | Null 95th percentile | Beat the windows | Stand out | Survivors | Judged, real | Judged, three nulls | Survivors judged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rat 1 `G01` (default) | 1,688, 46.7 | 1,986 | 66% | no | 263 | 6 of 1,688 | 4, 4, 3 | 0 |
| Rat 1 `S01` | 250, 42.3 | 252 | 64% | no | 35 | not run | not run | not run |
| Rat 2 `G01` | 1,041, 42.9 | 1,010 | 65% | yes | 93 | 11 of 1,041 | 1, 2, 6 | 0 |
| Rat 3 `G01` | 1,743, 63.5 | 1,695 | 19% | yes | 18 | 13 of 1,743 | 12, 8, 5 | 0 |
| Rat 4 `G01` | 2,090, 57.6 | 2,042 | 56% | yes | 222 | 6 of 2,090 | 11, 2, 4 | 0 |

Rat 5 has too few units for the paper's own sequence analyses, and was not run.

**What this shows.**

- About 1 event per second of stopping passes the candidate stage, on real spikes
  or shifted ones. On the default session the shifted spikes give more. Shifting
  moves running spikes into stops, which raises the stopped rate from 0.355 to
  0.444 Hz per unit and lowers the threshold from 1.171 to 1.119 Hz, so this null
  is generous to chance.
- The candidates are a mixture. Those that pass both tests look like sharp-wave
  ripples: a sharp deflection, a ripple-band burst and a population burst. Many
  others have no ripple at all.
- `IGATA_2021` judges under 1% of them, close to its share on shifted spikes.
  Rats 2 and 3 clear the fixed rule, by 5 events and 1, and rat 4 does not.
- Those judged events are the shortest candidates, a median of 68 ms on the default
  session against 130 ms for all. None of the 596 survivors is judged, on their own
  (the smallest p is 0.07) or in the larger run.
- The maps are not the problem: held-out running decodes 11.6 cm from the rat, in
  0.49 s bins, against 65.9 cm with shuffled positions.

The cause is the test itself. The score is 1 if an event holds a sequence and 0 if
not, so p is only the share of surrogates that hold one, and that share rises with
spikes and event length whatever the event contains. A simulated perfect 120 cm
sweep with 240 spikes passes the rule every time and has p = 0.56, and none of 200
such sweeps is called. Pfeiffer & Foster's test is the same, and it works because
at most 0.3% of surrogates pass their stricter rule; on these maps and events, 7 to
56% pass this one. `IGATA_2021` does what the paper's supplement says, and its
differences from the text (one MAP over the joined paths, where the paper took one
per path) do not explain this. The authors' code is not public, so why the paper's
rates are far higher is not settled, and our events are not the paper's either.

**A low count here is not evidence of no replay.** We planted replay into 150
survivors and 150 other immobile events. Every spike kept its time, and its cell was
drawn from these rate maps along a real running path played 15 times faster.
`IGATA_2021` judged 2 of the 300, 0.7%. This is a limit of the number, not a measurement
of the rats: planted events come from the model the decoder assumes, and compression
15 is a choice.

A mixture split read one way (peak rate and peak ripple power, two components each,
keeping the higher of either) keeps 1,120 of the default session's 1,688
candidates and all 263 survivors, 0.52 Hz of stopping, and 0.47 Hz on rat 1's
prelearning session, where the paper states "below 0.4 Hz". It is a diagnostic: it
decides nothing above.

**One published number does reproduce**, from behavior. By the SI's rule on the
files' lattice strings, the five rats take 25.8 +/- 9.1 trials (mean, SEM) to reach
the learning point; the paper states 26 +/- 9. The window's alignment is not stated:
a centred window is used, and a trailing one gives 27.4 +/- 8.8.

`igata_2021.WORKED_RESULT`, `igata_2021.CANDIDATE_BASELINE` and
`igata_2021.LEARNING_RESULT` hold these numbers.
