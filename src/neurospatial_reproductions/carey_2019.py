"""What neurospatial reproduces of the paper behind the ``carey_2019`` dataset."""

from __future__ import annotations

from typing import Any

#: The worked result: sequences in the paper's candidate events, judged by
#: CAREY_2019, against nulls fixed in writing before any decode.
WORKED_RESULT: dict[str, Any] = {
    "status": "tested against chance",
    "level": "B",
    "finding": (
        "a test against chance of the detection and decoder, not a number of the "
        "paper: whether candidate events hold left or right sequences more often "
        "than when the rate maps or the spikes are shifted"
    ),
    "quote": (
        '"3,780 total sequences were detected across all animals and sessions" '
        '(Fig. 4 legend); "Individual sequence numbers are 1257 sequences for R042 (5 '
        "sessions), 95 for R044 (2 sessions), 429 for R050 (6 sessions) and 1999 "
        'for R064 (6 sessions)." (Supplementary Fig. 6)'
    ),
    "source": (
        "Carey, Tanaka & van der Meer 2019, Nature Neuroscience 22:1450-1459, "
        "Fig. 4 legend, Methods and the Supplementary Fig. 6 legend"
    ),
    "paper": (
        "no number for one session; 429 sequences over R050's 6 sessions, with "
        "no figure per session, from a pipeline with filters CAREY_2019 leaves out"
    ),
    "ours": 0.03,
    "criterion": (
        "not met. 40 sequences (11 left, 29 right), 0.030 per candidate, remain on "
        "the 1,328 candidates, and the criterion asks that they exceed the 95th "
        "percentile of each null (20 draws, seed 2026). They do not exceed the "
        "first: rate maps fitted on spikes with each unit shifted by its own "
        "offset within the task give 25 to 64 sequences, median 41, 95th "
        "percentile 60.2. They exceed the second: decoded spikes all shifted by "
        "one offset over the recording give 2 to 10, median 6, 95th percentile "
        "10.0. The criterion was fixed for events before any decode, and moved to "
        "sequences "
        "before this count was seen, to follow the paper's code; the event "
        "counts of an earlier route at 4 cm/s had been seen. The spike density "
        "was added later, written down before it ran, after the count without "
        "it was seen: 43 against 45.6, also not met. The counts were measured "
        "again when decode_position stopped raising rates below 1e-10 Hz (41 "
        "against 55.45 and 8.1, not met), and again when the rate maps were "
        "changed to smooth spike counts and occupancy apart, as TuningCurves.m "
        "does, where they had smoothed the raw rates: that change follows the "
        "paper's code and came after both earlier results were seen. The "
        "criterion, nulls and draws did not change"
    ),
    "parameters": (
        "literature_methods.carey_2019 at ripple_detection 0eddae64 as packaged, "
        "on CSC03a, with the file's 50 hand-labelled SWRs. The route follows the "
        "paper's code where it differs from the text. Rate maps per side on "
        "trajectory_environment (111 bins over each drawn path, 2.76 and 2.86 cm "
        "here): compute_spatial_rates gaussian_kde, bandwidth one bin, so spike "
        "counts and occupancy are smoothed apart and then divided, as "
        "TuningCurves.m does (the paper's text smooths the raw rates), "
        "min_speed 5 cm/s "
        "(the text says about 4), on the matched trials (6 of each), each from 1 "
        "s before its next centre photobeam, the track's first 20 and last 15 cm "
        "left out on the pathlength scale, units with at least 25 such spikes "
        "(37 left, 44 right). Decoding: the whole session in 5 ms bins from each "
        "side's first spike, each unit smoothed by a Gaussian of 2 ms SD as "
        "MakeQfromS.m, summed over 25 ms, rows 5 ms apart, exposure dt 0.005 as "
        "DecodeZ.m, fractional_counts=True, the default prior (uniform over space), rows with "
        "at least 4 active units in the raw counts. Sequences: replay_segments per contiguous run "
        "of such rows, MAP steps of up to 13 bins (round(40 / (pathlength / "
        "112)), 17 for R042), at least 10 rows. Then the order of "
        "getEligibleSequences.m on each side: overlap with a candidate, at least "
        "50 ms; last, each side loses what overlaps the other side's eligible "
        "sequences"
    ),
    "unmatched": (
        "the paper's identity-shuffle filter (500 shuffles over the whole "
        "session) is not applied: in Generate_DecSeqShuf.m, shuf_Q(shuf_mask) "
        "uses row numbers as linear indices, so every shuffled time bin is read "
        "from the session's first bin",
        "the code's speed is dxdt.m's; here the session's speed, smoothed over "
        "0.1 s, against the same 5 cm/s",
        "all sequences of exactly 50 ms, 11 rows, are kept; the code's comparison "
        "of times keeps only some of them",
        "the code also asks 4 active cells over a sequence, which the 4 per row "
        "here imply",
        "the code's run gate is TSDtoIV.m's intervals of speed above 5 cm/s, which "
        "drop runs of 50 ms or less (one or two video samples) and join gaps "
        "under 50 ms (none at 30 Hz); here every sample above 5 cm/s counts",
        "the units differ in three of 81: the 25-spike rule keeps 37 left and 44 "
        "right units here, and 36 and 44 in the code (Octave, on this session). "
        "TT04_8 (left; 26 spikes here, 23 in the code) and TT11_3 (right; 37 "
        "against 16) pass here because the session's speed is above 5 cm/s where "
        "dxdt.m's is not; TT15_1 (right; 16 against 26) passes in the code, which "
        "places samples off the track at the nearest drawn point, where here "
        "samples outside the track's width are left out",
        "gaussian_kde weighs bins by the straight-line distance between their "
        "centres and TuningCurves.m by the number of bins between them, so the "
        "maps differ where the drawn path bends: 253 of 1,751 (left) and 304 of "
        "2,194 (right) cell-bin rates above a thousandth of the cell's peak differ "
        "by more than 1%",
        "the detection differs, and its gates are those of the packaged method "
        "(about 4 cm/s; the code's 10 pixels/s is 3.4 to 4.2 cm/s by axis and "
        "rat): see the page's validation. On the paper's own 1,654 candidates "
        "the same analysis gives 47 sequences (14 left, 33 right), against 95th "
        "percentiles of 78.0 and 10.0",
    ),
    "attempted": None,
    "why": None,
    "planted_recall": {
        "judged": 166,
        "planted": 2656,
        "reading": (
            "replay planted into the 1,328 candidates, once on each trajectory, "
            "keeping every spike's time and drawing its cell from these rate maps "
            "along a real running path played 15 times faster, is judged replay "
            "6.2% of the time, or 10.4% before the two sides are compared, since a "
            "planted sequence that also decodes on the other side is removed. "
            "Events with no content pass 5.6% and events that stay in one place "
            "6.6%. It depends on the event's length: 0.3% under 60 ms and 25.5% at "
            "90 ms or more, since the path stays inside the candidate and the rule "
            "needs 50 ms of it. So this judge passes about one known replay in "
            "sixteen here, the real candidates' 3.0% is no more than events with no "
            "content pass, it is not a rate of replay, and a low share is not "
            "evidence of its absence. This is a limit of what the number can say, "
            "not a measurement of the rats: planted events come from the model the "
            "decoder assumes, and compression 15 is a choice"
        ),
    },
}

#: Exploratory, apart from ``WORKED_RESULT``: the same analysis on the paper's
#: own candidates in its 19 sessions. Written down before those sessions ran; the
#: label permutation and the null were fixed after the counts of an earlier route
#: were seen. No criterion attaches. The left share is not a reproduction of the
#: paper's shift: it differs by restriction as much with shifted rate maps, and
#: follows the share of units kept on each side (r = 0.87). This analysis cannot
#: tell that shift from a bias. All of this is measured on this analysis; it does
#: not assess the paper's own finding.
ACROSS_SESSIONS: dict[str, Any] = {
    "what": (
        "CAREY_2019 sequences left after the order of the paper's code, in its 19 "
        "sessions, on its own candidates, with its identity-shuffle filter not "
        "applied. R042's drawn points are unevenly spaced, so its bins lie up to "
        "4.0 bins from the code's, which follow the points' index. On "
        "R064-2015-04-23 the 5 ms grid starts at each side's first spike; the "
        "code's starts at 0 s, because LoadSpikes.m reads that session's 48 "
        "64-bit spike files as 32-bit and adds a spike at 0 s before each. That "
        "misread is not copied here; grid_phase_R064_2015_04_23 gives its effect"
    ),
    "sequences_per_rat": {"R042": 1271, "R044": 105, "R050": 441, "R064": 2040},
    "paper_per_rat": {"R042": 1257, "R044": 95, "R050": 429, "R064": 1999},
    "one_side_events_per_rat": {"R042": 1206, "R044": 105, "R050": 430, "R064": 1927},
    "left_share_food": 0.388,
    "left_share_water": 0.588,
    "paper_left_share": (0.35, 0.57),
    "label_permutation": {"z": -2.3, "p": 0.0164, "n": 10000, "seed": 2026},
    "r_with_left_trials": -0.62,
    "paper_r_with_behavior": -0.54,
    "left_share_follows_kept_units_r": 0.87,
    "grid_phase_R064_2015_04_23": {
        "sequences_left_right": (132, 186),
        "with_the_codes_grid_from_0_s": (133, 192),
    },
    "null_own_offsets": {
        "draws": 20,
        "seed": 2026,
        "difference_observed": -0.2,
        "difference_median": -0.29,
        "difference_range": (-0.403, -0.155),
        "draws_at_or_beyond_observed": 18,
        "sequences_total_observed": 3857,
        "sequences_total_range": (2984, 3937),
        "sequences_total_median": 3393.5,
        "draws_reaching_observed_total": 1,
        "sessions_above_95th_percentile": 4,
    },
}
