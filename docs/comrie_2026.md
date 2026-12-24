# Comrie et al. (2026): rat hippocampus in a spatial bandit maze

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/comrie_2026/).

## Worked result

**Status: a test against chance, not a finding of the preprint. Level B.**

While the rat runs, the decoded position usually lies on the rat's own track
segment. This is a property of the data and the decoder, not something the
preprint reports as a result; the preprint's *Non-local representation* is
defined against it: "Non-local representation times were identified as times
in which the most likely decoded position (hereafter "decoded position") was
in a track segment distinct to the animal's actual position." (Methods,
"Non-local representation of Stay and Switch paths"). The preprint also says
that place cells' activity "typically signals the actual location of the
animal" (Introduction). The preprint states no share to compare with.

| | Value |
| --- | --- |
| Ours | 92.3% of held-out running decoding bins have the MAP bin on the rat's own segment |
| Paper | no share stated |
| Criterion (fixed before the run) | the share exceeds both a constant decoder that names the segment the rat runs on most (35.1% of those bins) and the 95th percentile of the same share after shifting every unit's spikes by one common circular offset (20 draws, seed 2026: 18.1% to 29.4%, 95th percentile 28.1%) |

How it was computed: a `BayesianDecoder` on `rec.env` (the authors' track
graph, 2 cm bins, default diffusion KDE), `dt` 0.25 s, fitted on
`params["train_epochs"]` with `min_speed` 10 cm/s and decoded on
`params["test_epochs"]`; a bin counts when the speed at its centre is above
10 cm/s; the segment is the graph edge (`source_edge_id`) of the MAP bin and
of the rat's bin.

Not matched to the preprint:

- the decoder: the preprint's is clusterless and state-space, in 2 ms bins,
  fitted and decoded on the same data; this one uses the file's sorted units,
  0.25 s bins and held-out time;
- the preprint's confidence criterion (the highest 50% of the posterior within
  50 cm) is not applied.

Source: Comrie et al., bioRxiv 2024.09.23.613567 v1 (PMC11463554),
Introduction and Methods; the published Neuron article was not available to
read.
