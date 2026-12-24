# Pfeiffer & Foster (2013): place-cell sequences in a 2 m open arena (rat)

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/pfeiffer_2013/).

## Checks against the author's own output

**Detection.** `ripple_detection.literature_methods.pfeiffer_2013`, the
paper's population-burst rule, run on the 203 excitatory units' spikes at
1 kHz with the recording's speed, finds 402 candidates. They overlap 272 of
Pfeiffer's 322 windows (84.5%), and 291 of the 402 overlap one of his
(72.4%); 103 of his 110 significant windows are found. Of the 50 windows it
misses, 30 never rise 3 SD above the stopped mean of the smoothed population
histogram, and 26 reach 5 cm/s on our speed: they are not population bursts,
which fits windows found from the ripple envelope (see the dataset page's Watch out for
Maboudi's counts). `pfeiffer_2013_ripples` and `pfeiffer_2015` need that LFP,
which the file does not hold, and no proxy is made from spikes.

**Judging.** Each of the 322 windows is decoded in 20 ms windows advanced
5 ms, then judged by the package's presets, unmodified. Both papers describe
the place fields only as the "smoothed (Gaussian kernel, standard deviation
of 4 cm) histogram of firing activity normalized by the time spent per bin"
(2 cm bins, speed above 5 cm/s), and published no code. Two codebases that use
Pfeiffer's data divide first and smooth the rate: Maboudi et al. (2018), with
Pfeiffer and Foster as co-authors, whose `Figure6.ipynb` says "Brad smoothed
position estimates with SD of 4 cm" and calls `nelpy` 0.1.2's
`TuningCurve2D.smooth`; and Krause & Drugowitsch (2022), whose
`ratday_preprocessing.py` divides spike counts by occupancy and then calls
`gaussian_filter`. Both set unvisited bins to 0 Hz before smoothing and decode
over every bin of their grid. `nelpy` also raises every bin to at least
0.01 Hz when it builds the rate map, before smoothing (`minbgrate`,
`_tuningcurve.py` at 0.1.2, lines 112-113 and 150); Krause avoids zero rates
with a Gamma prior instead. The place fields here follow Maboudi's route (the
code above): unvisited bins 0 Hz, the 0.01 Hz floor, and the rate smoothed
with `Environment.compute_gaussian_kernel`, renormalized within the arena,
which stands in for the reflection at the grid's edges in their
`gaussian_filter` call (this arena is turned 1.9 degrees on its 2 cm lattice).
Krause's Gamma prior is not applied. `compute_spatial_rates` cannot build these
fields on its own: `method="binned"` with a bandwidth smooths the rate with
the package's diffusion kernel, averaging over visited bins only. The papers'
rule then keeps excitatory units whose field peaks above 1 Hz: 202 of the 203
(one peaks at 0.86 Hz).

| Preset | Judged | Both | Ours only | His only | Neither | Agreement | Kappa |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `PFEIFFER_FOSTER_2015` | 74 | 66 | 8 | 44 | 204 | 83.9% | 0.610 |
| `PFEIFFER_FOSTER_2013` | 89 | 42 | 47 | 68 | 165 | 64.3% | 0.168 |

Recorded earlier and kept: with all 203 units and spike counts and occupancy
each smoothed with the 4 cm Gaussian, then divided (`method="gaussian_kde"`),
84.2% and kappa 0.624 for `PFEIFFER_FOSTER_2015`, 65.5% and 0.208 for
`PFEIFFER_FOSTER_2013`. That order was called "the papers' order" here; the
papers do not state it, and their words fit either order. With the fields
above but without the 0.01 Hz floor: 83.2% and 0.595, and 64.3% and 0.152.

The 2015 rule fits his labels far better than the 2013 rule, as expected if
they are 2015's. `PFEIFFER_FOSTER_2013` is also run on his windows as given:
the 2013 Methods moved each candidate's bounds inward until the first and last
20 ms bins held at least 2 spikes, and dropped candidates in which fewer than
10% of the units took part. Those steps make candidates, so the preset does
not apply them; `ripple_detection`'s `pfeiffer_2013` detector does.

The 2015 rule's misses are of one kind: all 44 windows he labels and it
rejects decode here to a path shorter than 80 cm (a median 58.7 cm between the
first and last posterior means). Their posteriors are broader (a median 0.051
of the mass in the peak bin, against 0.065 where we agree), which pulls a mean
toward the arena's centre, but that is not all of it: over the same segment
the most likely (MAP) position runs a median 77.2 cm, and reaches 80 cm in
only 21 of the 44.

**How much the place fields matter.** Neither the papers nor the code above
settle every choice. Each reading below uses 5 cm/s and 4 cm and
`PFEIFFER_FOSTER_2015` unmodified, with the units whose field peaks above
1 Hz (202 in the rate-smoothed rows, all 203 in the others). "Unvisited out"
leaves the 3,679 bins with no time above 5 cm/s out of the prior; "all bins"
decodes all 10,000.

| Place fields | Unvisited bins | Agreement | Kappa |
| --- | --- | --- | --- |
| Rate smoothed, Gaussian, unvisited as 0, 0.01 Hz floor (used above) | all bins | 83.9% | 0.610 |
| The same | out | 82.6% | 0.584 |
| The same without the floor | all bins | 83.2% | 0.595 |
| The same without the floor | out | 84.2% | 0.619 |
| Rate smoothed, 0.01 Hz floor, scipy `gaussian_filter` with its defaults (their call; cut at 4 SD, 0 past the walls) | all bins | 82.9% | 0.587 |
| The same | out | 82.9% | 0.591 |
| Rate smoothed, diffusion kernel averaged over visited bins (`method="binned"`; the run fixed beforehand) | out | 82.0% | 0.569 |
| Counts and occupancy smoothed, Gaussian (`gaussian_kde`; recorded earlier) | out | 84.2% | 0.624 |
| Counts and occupancy smoothed, scipy `gaussian_filter` cut at 4 SD | out | 83.5% | 0.607 |
| The same | all bins | 82.9% | 0.600 |
| Counts and occupancy smoothed, diffusion kernel that reflects at the walls (`diffusion_kde`) | out | 82.9% | 0.596 |

No single choice dominates, and each moves kappa by a few hundredths. With
the same kernel and no floor, smoothing counts and occupancy apart instead of
the rate raises kappa by 0.005 with the Gaussian and by 0.027 with the
package's diffusion kernel. The 0.01 Hz floor raises kappa by 0.015 when every
bin is decoded but lowers it by 0.035 when unvisited bins are left out.
Decoding the unvisited bins too moves the rate-smoothed fields' kappa by
-0.024 to +0.026, depending on the floor and the kernel. The kernel matters
as much: the rate smoothed with the diffusion kernel over visited bins gives
0.569, with the Gaussian (no floor) 0.619. Across these eleven readings kappa
runs from 0.569 to 0.624, either side of 0.6. Neither paper says how unvisited bins or speed were handled, and no code of
theirs was published, so what made his decoded paths longer is not known.
Both presets follow their papers' Methods as written. The `realdata` tests in
`tests/test_pfeiffer_2013.py` compute every number here.

## Worked result

**Status: not possible yet.**

The test, fixed in writing before any window was decoded: `PFEIFFER_FOSTER_2015`
agrees with Pfeiffer's labels on at least 80% of the 322 windows and Cohen's
kappa is at least 0.6. Four readings of the place fields have been recorded,
each chosen after the ones before it had been seen:

- **The run fixed beforehand** smoothed the rate with the package's diffusion
  kernel: 82.0%, kappa 0.569. Not met.
- **Counts and occupancy smoothed apart**, then divided (`gaussian_kde`),
  tried after that result was seen and called the papers' order at the time:
  84.2%, kappa 0.624. Met.
- **As the collaborators' code does, without the floor** (decided after both
  results were seen): the rate divided first, then smoothed with the 4 cm
  Gaussian, unvisited bins decoded: 83.2%, kappa 0.595. Not met.
- **With `nelpy`'s 0.01 Hz floor added**, completing that code's construction
  (after the third result was seen): 83.9%, kappa 0.610 (0.6103). Met.

It is not counted as reproduced. The fields the collaborators' code makes
meet it, but that reading was chosen after the run fixed beforehand had
failed and two other readings had been seen, and whether kappa clears 0.6
turns on choices neither paper reports: across the readings in the table
above it runs from 0.569 to 0.624, and the floor alone moves it by 0.015. No
worked result in this package counts a criterion met only after post-hoc
changes as reproduced.

P&F 2013 reports 144 to 373 trajectory events per session (25.3% to 43.9% of
candidates), 274 for R1 D1. Those come from its own population-burst
candidates under its own rule, so neither the count nor the share can be set
against the file's 110 of 322 (34.2%).
