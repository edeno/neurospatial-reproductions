"""What neurospatial reproduces of the paper behind the ``shin_2019`` dataset."""

from __future__ import annotations

from typing import Any

#: The paper's per-visit counts of SWRs, candidate events and replay events,
#: attempted on its six rats; four of the six conditions fixed before the run
#: hold in the third run, as in the second (five held in the first, before the
#: analysis was corrected; see ``criterion``). The numbers are ``PER_VISIT``
#: (the second run's ``PER_VISIT_EARLIER``), recomputed by
#: ``tests/test_shin_2019.py``.
WORKED_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": None,
    "quote": None,
    "source": None,
    "paper": None,
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (),
    "attempted": {
        "value": 1.382,
        "criterion": (
            "fixed after the well-visit rule was written and JS14's visits counted, "
            "before any SWR was detected: over the six rats' correct trials, each "
            "per-visit mean within half the paper's SD of its mean (immobility "
            "10.3 +/- 2.85 s, SWRs 7.3 +/- 2.75, candidates 2.3 +/- 1.2, replay "
            "0.9 +/- 0.6) and each share of visits with two or more events within "
            "10 percentage points (SWRs 85.7%, candidates 53.4%). Three runs, "
            "each changed after the one before was seen. 1, the first run: five "
            "held (immobility 9.46 s, SWRs 6.68, candidates 2.98, replay 1.02, "
            "62.2% with two or more candidates) and 75.5% with two or more SWRs "
            "was 10.2 points short. 2, after three corrections (a visit split by "
            "the head LED leaving the 15 cm circle had been cut to its last piece, "
            "116 visits of 0 s; the 3 Hz place-cell peak had been read after the "
            "15 cm well cut; the templates had kept SWR times): four held, "
            "immobility 11.51 s, SWRs 7.93 and replay 1.29 per visit and 87.0% "
            "with two or more SWRs; candidates 3.69 per visit and 73.1% with two "
            "or more failed. 3, this run (2026-12-04, after a second check): the "
            "templates take correct trials only, each from the well exit at its "
            "start well to the well entry at its end well (the trials table's "
            "rows run from leaving one well to leaving the next and included "
            "incorrect trials), and the shuffles are counted as the lab's code "
            "counts them, k / n with ties not counted (replay.m line 285, "
            "sum(Res < srvalues)). Four hold: immobility 11.51 s, SWRs 7.93 and "
            "replay 1.38 per visit (the value above), and 87.0% with two or more "
            "SWRs; candidates, 3.65 per visit, are 1.35 above the paper's 2.3, "
            "and 72.1% of visits hold two or more, 18.7 points above 53.4%, so "
            "the criterion is not met. Replay calls go from 1,915 (run 2) to "
            "1,943 with the new templates and ties counted, and to 2,056 with "
            "ties not counted"
        ),
        "parameters": (
            "1,488 visits of the 1,537 correct trials (the other 49: 48 are a run "
            "session's first trial, which starts at the session's start, so no "
            "time on the maze comes before it; one of KL8's starts 3.6 s "
            "before the rat reaches the well after a turn-around error); a visit "
            "is the stay at a correct trial's start well, the last stretch of "
            "samples within 50 cm of the well that comes within 15 cm (during a "
            "stay the head LED leaves the 15 cm circle and comes back within 33 "
            "cm; trips down the arm pass 76 cm), arrival and "
            "departure its first and last sample within 15 cm, entry the first "
            "sample from arrival at or below 4 cm/s, exit the start of the last "
            "stretch above 4 cm/s reaching departure (no visit is 0 s; 10 are "
            "shorter than 1 s, the rat stopping under a second), speed by "
            "compute_speed(smooth_window=0.5); SWRs by ripple_detection's "
            "shin_2019 at 0eddae64 per run session on the Ref ON channel of every "
            "CA1 tetrode holding a unit, counted by start; candidates by its "
            "decoding_candidates stage, place cells the CA1 units with 100 spikes "
            "in every run session and a 3 Hz peak in that session's whole "
            "linearized maps, before the well cut; templates per session and "
            "trajectory from its correct trials (1,528 of the 1,532 correct "
            "trials of the four trajectories; the other 4 never come within 15 "
            "cm of one of their wells), each from the start well's exit to the "
            "end well's entry (exit and entry as for the visits), above 5 cm/s "
            "without the session's SWRs, 2 cm bins, a 4 cm SD Gaussian, 20 ms "
            "occupancy, cut 15 cm from each well; SHIN_2019 (k / n < 0.05, ties "
            "not counted) on decode_jointly over the trajectories run correctly "
            "in that session, 10 ms bins, seeds [2019, session, event]"
        ),
        "differs": (
            "the paper's well entry and exit come from an infrared beam not in the "
            "file, replaced by a 15 cm radius around the well and a 50 cm radius "
            "the stay does not leave",
            "the paper excluded putative interneurons by spike width and rate; the "
            "file holds no waveforms, so the place cells may include interneurons",
            "the ripple tetrodes are not named; we use every CA1 tetrode holding a "
            "unit",
            "the paper's trajectories run 'from and ... at reward wells' by its "
            "linearization; ours run from the well exit to the well entry with "
            "the beam replaced by the 15 cm radius, a choice of ours on which the "
            "place cells, and so the candidates and replay, depend",
            "the paper counts per rat over 1,533 trials; ours are 1,488 visits, "
            "and the six rats differ widely (SWRs per visit 4.3 to 11.7, replay "
            "0.46 to 2.05)",
            "the detector's 15 ms minimum above 3 SD is Karlsson & Frank's; the "
            "paper states none. Without it, SWRs per visit are 22.7 pooled (7.9 "
            "on JS14 and 18.9 to 33.9 on the other rats), against the paper's 7.3",
        ),
    },
    "why": (
        "the criterion fixed before the run is not met: candidate events are "
        "3.65 per visit against the paper's 2.3 (a mark of 1.2) and 72.1% of "
        "visits hold two or more against 53.4% (a mark of 10 points), while "
        "immobility, SWRs and replay per visit and the share with two or more "
        "SWRs are within their marks, as in the second run. In the first run, "
        "before the analysis was corrected (after that result was seen), the "
        "SWR share failed instead, 75.5% against 85.7%. The beam times of well entry and exit, the interneuron labels "
        "and the ripple tetrodes the paper used are not in the files"
    ),
}

#: The paper's per-visit numbers over its six rats' correct trials, (mean, SD):
#: "immobility time: 10.3 ± 5.7 s; SWRs: 7.3 ± 5.5 events; candidate events:
#: 2.3 ± 2.4 events; replay events: 0.9 ± 1.2 events; data are presented in mean
#: ± SD" (Figure 2G-I), and "immobility periods with ≥2 events, 85.7% or
#: 1,313/1,533 trials for SWRs; 53.4% or 818/1,533 trials for replay candidate
#: events" (Results).
PAPER_PER_VISIT: dict[str, Any] = {
    "n_visits": 1533,
    "immobility_s": (10.3, 5.7),
    "swrs": (7.3, 5.5),
    "candidates": (2.3, 2.4),
    "replay": (0.9, 1.2),
    "share_two_swrs": 0.857,
    "share_two_candidates": 0.534,
}

#: Our per-visit numbers, recomputed by ``tests/test_shin_2019.py``:
#: (mean, SD) per visit and the shares of visits with two or more events; per
#: rat, the place cells of each run epoch, the session's SWRs and candidates,
#: the candidates judged (those in visits), the template windows (correct
#: trials from start well to end well), the verdicts the Jadhav lab's line-fit
#: p-value changes each way, and the units' rate in SWRs over their rate in the
#: run epochs (median by area). Shuffles are counted as the paper's code does
#: (k / n, ties with the event not counted).
PER_VISIT: dict[str, Any] = {
    "ER1": {
        "summary": {
            "n_visits": 301,
            "immobility_s": (8.597, 3.365),
            "swrs": (9.146, 5.214),
            "candidates": (4.296, 2.785),
            "replay": (1.615, 1.274),
            "replay_lab_code": (1.458, 1.22),
            "swrs_no_minimum": (24.409, 10.496),
            "share_two_swrs": 0.93,
            "share_two_candidates": 0.841,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": True,
            "candidates": False,
            "replay": False,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
        "n_place_cells": [40, 43, 44, 44, 42, 43, 41, 40],
        "n_swrs": 3782,
        "n_candidates": 1761,
        "n_judged": 1293,
        "n_windows": 307,
        "ours_only": 86,
        "lab_code_only": 39,
        "swr_modulation": {"CA1": 1.4018, "PFC": 0.8444},
    },
    "KL8": {
        "summary": {
            "n_visits": 189,
            "immobility_s": (8.67, 5.521),
            "swrs": (4.429, 4.545),
            "candidates": (2.079, 2.717),
            "replay": (0.46, 0.847),
            "replay_lab_code": (0.444, 0.753),
            "swrs_no_minimum": (18.857, 17.804),
            "share_two_swrs": 0.704,
            "share_two_candidates": 0.471,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": False,
            "candidates": True,
            "replay": True,
            "share_two_swrs": False,
            "share_two_candidates": True,
        },
        "n_place_cells": [40, 47, 48, 48, 47, 49, 47, 49],
        "n_swrs": 2322,
        "n_candidates": 1306,
        "n_judged": 393,
        "n_windows": 196,
        "ours_only": 18,
        "lab_code_only": 15,
        "swr_modulation": {"CA1": 1.7744, "PFC": 0.8135},
    },
    "JS14": {
        "summary": {
            "n_visits": 250,
            "immobility_s": (11.445, 7.452),
            "swrs": (4.256, 3.648),
            "candidates": (3.296, 2.959),
            "replay": (0.904, 1.225),
            "replay_lab_code": (0.808, 1.114),
            "swrs_no_minimum": (7.896, 6.348),
            "share_two_swrs": 0.796,
            "share_two_candidates": 0.708,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": False,
            "candidates": True,
            "replay": True,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
        "n_place_cells": [39, 40, 36, 37, 40, 40, 38, 39],
        "n_swrs": 1466,
        "n_candidates": 1129,
        "n_judged": 824,
        "n_windows": 257,
        "ours_only": 51,
        "lab_code_only": 27,
        "swr_modulation": {"CA1": 2.1894, "PFC": 0.7483},
    },
    "JS15": {
        "summary": {
            "n_visits": 217,
            "immobility_s": (15.36, 7.075),
            "swrs": (8.594, 6.01),
            "candidates": (5.046, 3.773),
            "replay": (2.046, 1.912),
            "replay_lab_code": (1.963, 1.82),
            "swrs_no_minimum": (25.318, 14.455),
            "share_two_swrs": 0.917,
            "share_two_candidates": 0.843,
        },
        "criterion": {
            "immobility_s": False,
            "swrs": True,
            "candidates": False,
            "replay": False,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
        "n_place_cells": [42, 42, 41, 43, 43, 41, 42, 42],
        "n_swrs": 2602,
        "n_candidates": 1462,
        "n_judged": 1095,
        "n_windows": 224,
        "ours_only": 50,
        "lab_code_only": 32,
        "swr_modulation": {"CA1": 1.9177, "PFC": 0.7399},
    },
    "JS17": {
        "summary": {
            "n_visits": 288,
            "immobility_s": (11.076, 4.485),
            "swrs": (11.691, 6.604),
            "candidates": (2.306, 1.786),
            "replay": (1.139, 1.199),
            "replay_lab_code": (1.083, 1.129),
            "swrs_no_minimum": (33.878, 16.0),
            "share_two_swrs": 0.906,
            "share_two_candidates": 0.604,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": False,
            "candidates": True,
            "replay": True,
            "share_two_swrs": True,
            "share_two_candidates": True,
        },
        "n_place_cells": [27, 27, 23, 24, 27, 23, 24, 23],
        "n_swrs": 4816,
        "n_candidates": 936,
        "n_judged": 664,
        "n_windows": 295,
        "ours_only": 35,
        "lab_code_only": 19,
        "swr_modulation": {"CA1": 1.9473, "PFC": 0.8163},
    },
    "JS21": {
        "summary": {
            "n_visits": 243,
            "immobility_s": (14.485, 8.052),
            "swrs": (7.901, 6.05),
            "candidates": (4.757, 4.282),
            "replay": (1.996, 1.828),
            "replay_lab_code": (1.905, 1.745),
            "swrs_no_minimum": (23.292, 14.716),
            "share_two_swrs": 0.914,
            "share_two_candidates": 0.811,
        },
        "criterion": {
            "immobility_s": False,
            "swrs": True,
            "candidates": False,
            "replay": False,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
        "n_place_cells": [29, 28, 28, 28, 29, 28, 28, 28],
        "n_swrs": 2757,
        "n_candidates": 1752,
        "n_judged": 1156,
        "n_windows": 249,
        "ours_only": 64,
        "lab_code_only": 42,
        "swr_modulation": {"CA1": 2.5566, "PFC": 0.9772},
    },
    "pooled": {
        "summary": {
            "n_visits": 1488,
            "immobility_s": (11.512, 6.598),
            "swrs": (7.934, 6.073),
            "candidates": (3.646, 3.299),
            "replay": (1.382, 1.522),
            "replay_lab_code": (1.294, 1.44),
            "swrs_no_minimum": (22.712, 15.768),
            "share_two_swrs": 0.87,
            "share_two_candidates": 0.721,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": True,
            "candidates": False,
            "replay": True,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
    },
}

#: The second run's per-visit numbers, kept beside ``PER_VISIT``: its
#: templates took every trials-table row of a path (each from leaving one well
#: to leaving the next, incorrect trials included), and its shuffles counted
#: ties with the event as more extreme ((k + 1) / (n + 1) or k / n, which give
#: the same verdicts at 1,500 shuffles). Both were changed after these numbers
#: were seen. Visits, SWRs and the SWR modulation do not depend on them.
PER_VISIT_EARLIER: dict[str, Any] = {
    "ER1": {
        "summary": {
            "n_visits": 301,
            "immobility_s": (8.597, 3.365),
            "swrs": (9.146, 5.214),
            "candidates": (4.299, 2.786),
            "replay": (1.458, 1.237),
            "replay_lab_code": (1.372, 1.192),
            "swrs_no_minimum": (24.409, 10.496),
            "share_two_swrs": 0.93,
            "share_two_candidates": 0.841,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": True,
            "candidates": False,
            "replay": True,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
        "n_place_cells": [44, 44, 42, 44, 42, 43, 40, 40],
        "n_swrs": 3782,
        "n_candidates": 1764,
        "n_judged": 1294,
        "ours_only": 65,
        "lab_code_only": 39,
        "swr_modulation": {"CA1": 1.4018, "PFC": 0.8444},
    },
    "KL8": {
        "summary": {
            "n_visits": 189,
            "immobility_s": (8.67, 5.521),
            "swrs": (4.429, 4.545),
            "candidates": (2.069, 2.715),
            "replay": (0.381, 0.717),
            "replay_lab_code": (0.407, 0.728),
            "swrs_no_minimum": (18.857, 17.804),
            "share_two_swrs": 0.704,
            "share_two_candidates": 0.466,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": False,
            "candidates": True,
            "replay": True,
            "share_two_swrs": False,
            "share_two_candidates": True,
        },
        "n_place_cells": [45, 49, 48, 48, 46, 49, 47, 49],
        "n_swrs": 2322,
        "n_candidates": 1319,
        "n_judged": 391,
        "ours_only": 14,
        "lab_code_only": 19,
        "swr_modulation": {"CA1": 1.7744, "PFC": 0.8135},
    },
    "JS14": {
        "summary": {
            "n_visits": 250,
            "immobility_s": (11.445, 7.452),
            "swrs": (4.256, 3.648),
            "candidates": (3.288, 2.942),
            "replay": (0.848, 1.148),
            "replay_lab_code": (0.728, 1.067),
            "swrs_no_minimum": (7.896, 6.348),
            "share_two_swrs": 0.796,
            "share_two_candidates": 0.708,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": False,
            "candidates": True,
            "replay": True,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
        "n_place_cells": [38, 40, 35, 37, 39, 40, 38, 39],
        "n_swrs": 1466,
        "n_candidates": 1125,
        "n_judged": 822,
        "ours_only": 51,
        "lab_code_only": 21,
        "swr_modulation": {"CA1": 2.1894, "PFC": 0.7483},
    },
    "JS15": {
        "summary": {
            "n_visits": 217,
            "immobility_s": (15.36, 7.075),
            "swrs": (8.594, 6.01),
            "candidates": (5.06, 3.781),
            "replay": (1.802, 1.73),
            "replay_lab_code": (1.843, 1.796),
            "swrs_no_minimum": (25.318, 14.455),
            "share_two_swrs": 0.917,
            "share_two_candidates": 0.848,
        },
        "criterion": {
            "immobility_s": False,
            "swrs": True,
            "candidates": False,
            "replay": False,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
        "n_place_cells": [41, 42, 40, 43, 42, 41, 41, 43],
        "n_swrs": 2602,
        "n_candidates": 1461,
        "n_judged": 1098,
        "ours_only": 48,
        "lab_code_only": 57,
        "swr_modulation": {"CA1": 1.9177, "PFC": 0.7399},
    },
    "JS17": {
        "summary": {
            "n_visits": 288,
            "immobility_s": (11.076, 4.485),
            "swrs": (11.691, 6.604),
            "candidates": (2.528, 1.863),
            "replay": (1.146, 1.195),
            "replay_lab_code": (1.174, 1.153),
            "swrs_no_minimum": (33.878, 16.0),
            "share_two_swrs": 0.906,
            "share_two_candidates": 0.649,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": False,
            "candidates": True,
            "replay": True,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
        "n_place_cells": [27, 25, 24, 26, 27, 25, 25, 25],
        "n_swrs": 4816,
        "n_candidates": 1007,
        "n_judged": 728,
        "ours_only": 24,
        "lab_code_only": 32,
        "swr_modulation": {"CA1": 1.9473, "PFC": 0.8163},
    },
    "JS21": {
        "summary": {
            "n_visits": 243,
            "immobility_s": (14.485, 8.052),
            "swrs": (7.901, 6.05),
            "candidates": (4.786, 4.281),
            "replay": (1.938, 1.735),
            "replay_lab_code": (1.897, 1.721),
            "swrs_no_minimum": (23.292, 14.716),
            "share_two_swrs": 0.914,
            "share_two_candidates": 0.815,
        },
        "criterion": {
            "immobility_s": False,
            "swrs": True,
            "candidates": False,
            "replay": False,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
        "n_place_cells": [28, 27, 28, 29, 29, 29, 28, 28],
        "n_swrs": 2757,
        "n_candidates": 1758,
        "n_judged": 1163,
        "ours_only": 60,
        "lab_code_only": 50,
        "swr_modulation": {"CA1": 2.5566, "PFC": 0.9772},
    },
    "pooled": {
        "summary": {
            "n_visits": 1488,
            "immobility_s": (11.512, 6.598),
            "swrs": (7.934, 6.073),
            "candidates": (3.694, 3.293),
            "replay": (1.287, 1.431),
            "replay_lab_code": (1.257, 1.418),
            "swrs_no_minimum": (22.712, 15.768),
            "share_two_swrs": 0.87,
            "share_two_candidates": 0.731,
        },
        "criterion": {
            "immobility_s": True,
            "swrs": True,
            "candidates": False,
            "replay": True,
            "share_two_swrs": True,
            "share_two_candidates": False,
        },
    },
}
