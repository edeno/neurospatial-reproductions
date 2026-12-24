"""What neurospatial reproduces of the paper behind the ``forli_2025`` dataset."""

from __future__ import annotations

from typing import Any

#: The paper's finding this dataset reproduces, or why there is none yet.
WORKED_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": "most flight-active units are spatially tuned in flight",
    "quote": (
        '"a large portion of single units that were active during flight '
        "exhibited robust spatial selectivity (place cells: 990 out of 1,386 "
        'flight-active neurons (71%), n = 6 bats" (Results); spatially '
        'tuned cells have "more than one spike per flight, more than 3 Hz '
        "firing at the field peak, a minimum stability of 0.4 and a maximum "
        'pks value of 0.5" (Methods, "Identification of spatially tuned '
        'cells"), stability being "the Spearman correlation between 1D '
        'fields for the first versus the second half of the flights"'
    ),
    "source": (
        "Forli et al. 2025, Nature, Results and Methods (\u201cIdentification "
        "of spatially tuned cells\u201d), read on PubMed Central, PMC12460160"
    ),
    "paper": 0.71,
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (),
    "attempted": {
        "value": 0.152,
        "criterion": (
            "more than half of the flight-active units tuned; fixed before the "
            "run, and not met"
        ),
        "parameters": (
            "the flights of the neural recording (params['analysis_epochs'], "
            "37); flight-active: more than 37 spikes in them (204 of 289 "
            "units); 3-D compute_spatial_rates (diffusion KDE, bandwidth "
            "0.2 m, our choice) on rec.env's 0.2 m voxels; tuned: peak above "
            "3 Hz and a Spearman compare_spatial_rates of at least 0.4 between "
            "the first 18 and the last 19 flights: 31 of 204"
        ),
        "differs": (
            "the paper's fields are 1-D, one per clustered flight path (0.15 m "
            "bins, a seven-bin Gaussian window); ours are one 3-D map pooling "
            "every path, whose sparsely visited voxels are too noisy to be "
            "stable (every unit peaks above 3 Hz; the median first-half "
            "against second-half Spearman correlation is 0.15 over a median "
            "183 shared voxels, and even against odd flights 0.13)",
            "the one-field condition (pks at most 0.5) needs the 1-D fields",
            "flight-active is not defined beyond the spike condition; we use "
            "more than one spike per flight on average",
            "the paper pools 23 sessions of 6 bats; this is one demo session",
        ),
    },
    "why": (
        "The paper's place cells are defined on 1-D fields of each clustered "
        "flight path, and neurospatial has no flight-path clustering or path "
        "fields. A 3-D attempt on the room's voxels is recorded in "
        "'attempted'; it is not the paper's analysis."
    ),
}

#: A test against chance of neurospatial's own 3-D analysis of the ripple events. It
#: is not the paper's replay analysis and makes no claim about it: this is why
#: it is apart from ``WORKED_RESULT``, the record of the paper's finding.
OWN_3D_ANALYSIS: dict[str, Any] = {
    "status": "not met",
    "what": (
        "a test against chance of our own analysis in the room's 3-D voxels, not "
        "the paper's replay analysis and not comparable with its numbers"
    ),
    "property": (
        "windows around ripple events are judged trajectories more often than "
        "the same windows after circularly shifting the spikes"
    ),
    "criterion": (
        "the count of judged windows exceeds the 95th percentile of the counts "
        "of each of two nulls, 20 draws each (seed 2026): every unit shifted "
        "by its own offset, and all units by one common offset, circularly "
        "over the neural recording, by at least 10 s; fixed before the run, "
        "and not met"
    ),
    "n_judged": 2,
    "n_windows": 2535,
    "n_units": 134,
    "null_own_offsets": (0, 0, 2, 0, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 0),
    "null_common_offset": (2, 2, 0, 0, 1, 2, 1, 6, 3, 2, 0, 2, 2, 2, 1, 2, 3, 4, 1, 1),
    "window_half_width": 0.15,
    "bandwidth": 0.2,
    "time_bin": 0.02,
    "time_step": 0.005,
    "max_jump": 0.6,
    "min_distance": 1.2,
    "parameters": (
        "events['swr_probe2'], peak +/- 0.15 s, overlapping windows merged, "
        "kept when inside the neural recording and clear of the file's "
        "flights; units with more spikes in the analysed flights than there "
        "are flights, at most 2 Hz (one over the mean interspike interval); "
        "fields from 3-D compute_spatial_rates over the flights (diffusion "
        "KDE, bandwidth 0.2 m) on rec.env's voxels; decoded in 20 ms bins "
        "stepped by 5 ms with the default prior; judged by "
        "PFEIFFER_FOSTER_2013's rule, a MAP step under 0.6 m over at least 11 "
        "bins and at least 1.2 m from start to end. Those two distances are "
        "our choice: the published 20 and 40 cm scaled from a 2 m arena to "
        "this 5.8 m room, rounded"
    ),
    "held_out_flights": {"median_error_m": 2.196, "shuffled_error_m": 2.374},
    "planted_recall": {
        "judged": 1,
        "planted": 300,
        "reading": (
            "replay planted into 300 of the windows, keeping every spike's time "
            "and drawing its cell from these rate maps along a real flight played "
            "15 times faster, is judged a trajectory 0.3% of the time. So this "
            "judge passes almost no known replay here, and 2 of 2,535 is not "
            "evidence that the bat replays nothing. This is a limit of what the "
            "number can say: planted events come from the model the decoder "
            "assumes, and compression 15 is not calibrated for bats"
        ),
    },
    "watch_out": (
        "The 3-D decode of the ripple events is neurospatial's own analysis, "
        "not the paper's: its replay analysis was 1-D, along clustered flight "
        "paths, which neurospatial cannot build yet. Its fixed test against chance "
        "was not met (2 of 2,535 windows judged trajectories, against 95th "
        "percentiles of 2 and 4.1 with shifted spikes), and this says nothing "
        "about replay in this session. 3-D place fields here barely reproduce "
        "between halves of the session (median Spearman correlation 0.15), and "
        "held-out flights decode to a median 2.2 m from the bat, against 2.4 m "
        "by chance, so these maps cannot show a trajectory."
    ),
}
