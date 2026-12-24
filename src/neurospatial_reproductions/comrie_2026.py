"""What neurospatial reproduces of the paper behind the ``comrie_2026`` dataset."""

from __future__ import annotations

from typing import Any

#: A level B test against chance of the data and decoder, not a finding of the
#: preprint, tested against measured baselines
#: (``tests/test_worked_results.py``).
WORKED_RESULT: dict[str, Any] = {
    "status": "tested against chance",
    "level": "B",
    "finding": (
        "a test against chance of the data and decoder, not a finding of the "
        "preprint: while the rat runs, the decoded position usually lies on "
        "the rat's own track segment"
    ),
    "quote": (
        '"Non-local representation times were identified as times in which '
        "the most likely decoded position (hereafter \u201cdecoded "
        "position\u201d) was in a track segment distinct to the animal\u2019s "
        'actual position." (Methods, "Non-local representation of Stay and '
        'Switch paths"); place cells\u2019 activity "typically signals the '
        'actual location of the animal" (Introduction)'
    ),
    "source": (
        "Comrie et al., bioRxiv 2024.09.23.613567 v1 (PMC11463554), "
        "Introduction and Methods; the published Neuron article was not "
        "available to read"
    ),
    "paper": "no share stated",
    "ours": 0.923,
    "criterion": (
        "the share of held-out running decoding bins on the rat's own segment "
        "exceeds both a constant decoder naming the segment the rat runs on "
        "most (35.1% of those bins) and the 95th percentile of the same share "
        "after shifting every unit's spikes by one common circular offset "
        "(20 draws, seed 2026: 18.1% to 29.4%, 95th percentile 28.1%); fixed "
        "before the run"
    ),
    "parameters": (
        "BayesianDecoder on rec.env (the authors' track graph, 2 cm bins, "
        "default diffusion KDE), dt 0.25 s, fitted on params['train_epochs'] "
        "with min_speed 10 cm/s and decoded on params['test_epochs']; a bin "
        "counts when the speed at its centre is above 10 cm/s; the segment "
        "is the graph edge (source_edge_id) of the MAP bin and of the rat's "
        "bin"
    ),
    "unmatched": (
        "the decoder: the preprint's is clusterless and state-space, in "
        "2 ms bins, fitted and decoded on the same data; ours uses the "
        "file's sorted units, 0.25 s bins, held-out time",
        "the preprint's confidence criterion (the highest 50% of the "
        "posterior within 50 cm) is not applied",
    ),
    "attempted": None,
    "why": None,
}
