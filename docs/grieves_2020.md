# Grieves et al. (2020): rat CA1 place cells in a 3-D climbing lattice

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/grieves_2020/).

## Worked result

**Status: not possible yet.**

Every result read in the paper pools sessions: the main text over the 57
sessions of 13 rats, and Supplementary Table 1 per rat over all of its sessions
(rat 926: 9 sessions, 295 cells, 232 place cells in the tilted lattice). A
cluster is a place cell by its waveform's peak-to-trough width, its mean rate
and its spatial information in the session with the most spikes (Methods,
"Place cell criteria"); the loader gives one session at a time and reads no
waveforms. The cell counts per rat match Supplementary Table 1 when every
session of the rat is loaded, which checks the units the loader keeps, not a
finding.
