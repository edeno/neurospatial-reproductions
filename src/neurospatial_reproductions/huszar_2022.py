"""What neurospatial reproduces of the paper behind the ``huszar_2022`` dataset."""

from __future__ import annotations

from typing import Any

#: A test against chance of our own awake-replay analysis, not a finding of either
#: paper: Yang et al.'s replay is a UMAP manifold test, which is no preset here.
#: The test is in ``tests/test_huszar_2022.py``.
WORKED_RESULT: dict[str, Any] = {
    "status": "tested against chance",
    "level": "B",
    "finding": (
        "a test against chance of our own analysis, not a finding of either paper: "
        "awake ripple candidates on the maze are judged trajectories more often "
        "than the same windows after circularly shifting the spikes"
    ),
    "quote": (
        '"Ripple events were conditioned on the coincidence of both population '
        'synchrony events, and LFP detected ripples" (Supplementary Materials, '
        '"Ripple detection"), the candidates used here; "Because spike sequences '
        "within SPW-Rs are known to replay place field sequences (27, 28), we "
        "asked whether trial block identity could also be decoded in replay "
        'events." (Results); the replay test there is "distance to manifold and '
        'trajectory length", on a UMAP embedding'
    ),
    "source": (
        "Yang et al. 2024, Science 383:1478-1483, Results and Supplementary "
        "Materials, read in full"
    ),
    "paper": "no comparable number",
    "ours": 0.25,
    "criterion": (
        "the count of candidates judged trajectories (5 of 20) exceeds the 95th "
        "percentile of the counts of each of two nulls, 20 draws each (seed "
        "2022): every unit shifted by its own offset, and all units by one common "
        "offset, circularly over the first alternation recording, by at least "
        "10 s (every draw of both: 0); fixed before any event was decoded, and "
        "met"
    ),
    "parameters": (
        "session sub-e15-13f1_ses-e15-13f1-220117, the one with the most units "
        "among those meeting Yang et al.'s inclusion with one figure-eight "
        "recording; candidates by ripple_detection's yang_2024 on all sorted units "
        "(the file has no cell-type labels), the Non-REM rows, the Ripples table's "
        "peaks, eligible on the maze while the file says Awake; 325 of 376 units "
        "with has_place_field over the first recording at min_speed; "
        "compute_spatial_rates on rec.env (default diffusion KDE) likewise; "
        "decoded in 20 ms bins stepped by 5 ms with the default prior; judged by "
        "PFEIFFER_FOSTER_2013 unchanged, a MAP step under 20 cm over at least 11 "
        "bins and at least 40 cm from start to end, geodesic on the closed loops"
    ),
    "unmatched": (
        "this is neurospatial's method on Yang et al.'s candidates, not Yang et "
        "al.'s analysis: their replay is a UMAP distance to the manifold and "
        "trajectory length against shuffles, with no stated cutoff or shuffle "
        "count, and gives 'about 33% of the awake SPW-Rs'; that number measures "
        "something else and is not compared",
        "the candidates pool every sorted unit, since the file does not label "
        "cells. The Methods say pyramidal cells; the authors' own stored list on "
        "e13_26m1_210913 is reproduced only from every unit (YANG_VALIDATION), so "
        "this matches what was run and not what is written",
        "PFEIFFER_FOSTER_2013's 20 and 40 cm are a rat's in a 2 x 2 m arena, used "
        "unchanged on a 79 cm maze",
        "the awake candidates are those on the maze while the file says Awake; "
        "the paper's 'quite awake immobility' has no stated speed",
        "20 candidates in one session is a small count; the shifted-spike draws "
        "judge none, so this shows the method finds sequences here, not their "
        "rate",
    ),
    "attempted": None,
    "why": None,
    "planted_recall": {
        "judged": 26,
        "planted": 300,
        "reading": (
            "replay planted into the 20 windows, keeping every spike's time and "
            "drawing its cell from these rate maps along a real running path "
            "played 15 times faster, is judged a trajectory 8.7% of the time. "
            "Events with no content pass 0.7% and events that stay in one place "
            "0.3%. So this judge is safe here and nearly blind, 5 of 20 says "
            "nothing of a rate, and a low count would not be evidence of absence. "
            "Every null draw is 0, so the criterion would pass on 1 of 20 events. "
            "This is a limit of what the number can say: planted events come from "
            "the model the decoder assumes, and compression 15 is not calibrated "
            "for mice, whose paths at that speed fall short of the 40 cm rule"
        ),
    },
}

#: Yang et al. (2024)'s events on a session of the dandiset against our detection.
#: The event file ``ripple_detection``'s note names,
#: ``e13_26m1_210913.rippleHSE.events.mat``, is from a session not in DANDI 000552
#: (the animal's four sessions there are 211019, 211116, 211119, 211124), and it
#: is in the paper's GitHub repository, not its Zenodo archive. The repository's
#: analysis file for ``e15_13f1_220118`` is on a session of the dandiset, so the
#: comparison is made there; the repository's own spike times for the first
#: session test the list itself.
YANG_VALIDATION: dict[str, Any] = {
    "session": "sub-e15-13f1_ses-e15-13f1-220118",
    "file": (
        "e15_13f1_220118.data_RSE_all_trial_5_pos_5_speed_0_smooth_3_z_1_together"
        "_equal.mat"
    ),
    "url": (
        "https://raw.githubusercontent.com/winnieyangwannan/Selection-of-experience"
        "-for-memory-by-hippocampal-sharp-wave-ripples/"
        "f1bc2fb34de4a5b68ff0aad6849c2ea22e9c5cf3/Data/e15_13f1_220118."
        "data_RSE_all_trial_5_pos_5_speed_0_smooth_3_z_1_together_equal.mat"
    ),
    "sha256": "917622c7c9c6d0b833ef02ce0bf34f62ee9533b4b64c2d1b687a60e882717757",
    "n_theirs": 4088,
    "n_ours": 7536,
    "largest_id": 8758,
    "share_of_theirs_we_overlap": 0.943,
    "share_of_ours_they_overlap": 0.501,
    "under_the_code_bound": {
        "n_ours": 7834,
        "n_ours_four_bins": 4353,
        "share_of_theirs_we_overlap": 0.96,
        "share_of_ours_they_overlap": 0.897,
    },
    "e13_26m1_210913": {
        "url": (
            "https://raw.githubusercontent.com/winnieyangwannan/Selection-of-"
            "experience-for-memory-by-hippocampal-sharp-wave-ripples/"
            "f1bc2fb34de4a5b68ff0aad6849c2ea22e9c5cf3/Data"
        ),
        "files": {
            "events": (
                "e13_26m1_210913.rippleHSE.events.mat",
                "b791c9e0d310eb673b47dc54bf62d2250ff9312a5a4f68f44bebcec807dc3acb",
            ),
            "spikes": (
                "e13_26m1_210913.spike_time.mat",
                "1c72e2c8f18ed1e448ef703f98417e938ff6403ddde1831d3dcdc09a2013a3da",
            ),
            "cell_types": (
                "e13_26m1_210913.cell_type.mat",
                "e88a95ed0b65382cb61295fdd4ffb88e2f4b8a833b71a91ba4c5acfb404b9d26",
            ),
        },
        "n_events": 4266,
        "n_units": 482,
        "n_pyramidal": 422,
        "reproduced_from_every_unit": 0.868,
        "reproduced_from_pyramidal_cells": 0.004,
    },
    "why_ours_exceed_theirs": (
        "their events end sooner, and the file keeps those of four or more 20 ms "
        "bins. neurocode's find_HSE ends an event where the z-score of the rate "
        "over all bins falls below spkmean, the mean raw count per 1 ms bin (0.75 "
        "here), which is a units slip, not at the mean, and its source says 'MIN "
        "FOR DECODING: 100 ms; split in 20 ms'. Their matched events last a median "
        "100 ms against our 178 ms. With our trigger, an end at that same rate and "
        "80 ms or longer, ours number 4,353 and the two shares are 96.0% and "
        "89.7%, so the difference is the bound and the selection, not the events. "
        "Their ids follow find_HSE's list before the ripple requirement (9,064 "
        "events here, rank per id 1.06), not ours after it"
    ),
    "why_theirs_are_missed": (
        "232 of their events: 145 peak below our trigger of 3 SD of the NREM rate, "
        "and 87 lie in an excursion above the NREM mean longer than the paper's "
        "500 ms. The tighter bound splits most of those: with it 163 are missed, "
        "4.0%. Normalizing over all bins, as find_HSE does, misses more (88.3% "
        "found), so the stated NREM trigger fits this file better than that code"
    ),
    "authors_list_reproduced": (
        "on e13_26m1_210913, whose spike times, cell types and rippleHSE list are "
        "all in the paper's repository, find_HSE's rule on all 482 units finds "
        "86.8% of the 4,266 stored events to 1.5 ms at both ends, and on the 422 "
        "pyramidal cells 0.4%. So that list was made from every unit, not from "
        "the pyramidal cells the Methods name"
    ),
}

#: The numbers behind ``WORKED_RESULT``, recomputed by its test.
REPLAY_ANALYSIS: dict[str, Any] = {
    "session": "sub-e15-13f1_ses-e15-13f1-220117",
    "n_events": 20,
    "n_judged": 5,
    "n_units": 325,
    "null_own_offsets": (0,) * 20,
    "null_common_offset": (0,) * 20,
    "held_out_laps": {"median_error_cm": 1.98, "shuffled_error_cm": 69.61},
}
