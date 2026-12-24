"""What neurospatial reproduces of the paper behind the ``tirole_2022`` dataset."""

from __future__ import annotations

from typing import Any

_PAPER = "Tirole et al. 2022"

#: Figure 3A's RUN regression, computed from our judged replay events; pinned,
#: with the checks against the authors' own output, in
#: tests/test_tirole_2022_replay.py.
WORKED_RESULT: dict[str, Any] = {
    "status": "reproduced",
    "level": "A",
    "finding": (
        "the difference of a place cell's peak in-field rate between the tracks "
        "predicts the difference of its peak rate in local RUN replay"
    ),
    "quote": (
        '"contextual rate modulation was expressed across local awake replay '
        'events (Figure 3A; RUN: B = 0.05, F(1,268) = 186, p<0.001, R2 = 0.41)"'
    ),
    "source": f"{_PAPER}, eLife 11:e79031, Results and Figure 3A",
    "paper": 0.05,
    #: B = 0.0538, R^2 = 0.464, F(1,223) = 193.3, p = 5e-32 over 225 stable
    #: cells; the authors' code in Octave on the same files gives B = 0.0502,
    #: R^2 = 0.430, F(1,225) = 169.6 over 227.
    "ours": 0.0538,
    "criterion": (
        "fixed before the run: over the nine sessions, the least-squares slope "
        "of the replay difference on the place-field difference is within 0.01 "
        "of the paper's B = 0.05, R^2 within 0.1 of its 0.41, and p < 0.001. "
        "First evaluated with a port of the choice between tracks that kept "
        "both tracks of every event of the code's exception (first half "
        "significant on one track, second half on another): B = 0.0537, R^2 = "
        "0.461, F(1,223) = 190.5. The code applies its 60% rule to those events "
        "too; the port was corrected after that result was seen, which drops "
        "one track from each of two events and gives B = 0.0538, R^2 = 0.462, "
        "F(1,223) = 191.6. After both results were seen (2026-12-04), the "
        "events were judged again with each half zeroing the time bin it "
        "shares with the other by its own side's spikes "
        "(replay_decoding_split_events.m) and the shuffles counted as the "
        "code counts them (k/n, ties counted, replay_significance.m), which "
        "gives the result here. All three meet the criterion"
    ),
    "parameters": (
        "the authors' RUN candidate events with ripple power of 3 SD or more "
        "(their detection, run in Octave); each decoded with decode_jointly on "
        "all the session's tracks' 10 cm raw rate maps (two, four in Rat 2 "
        "session 1 with its re-exposures; 5 to 50 cm/s by position.v_cm, bins "
        "never crossed left out) of the code's good place cells; TIROLE_2022 "
        "with 1,000 shuffles of each null, seeded per event, on the whole event "
        "(alpha 0.05) and on its halves split at the multi-unit minimum (alpha "
        "0.025); one track per event by the code's posterior-sum rule, with "
        "its re-exposure option [] as in our Octave run; local "
        "events, those whose midpoint falls in that track's exposure; stable "
        "cells, a peak above 1 Hz in both halves of the laps on both tracks; x "
        "the difference of 10 cm raw peak rates, y the difference of each "
        "cell's mean peak rate over the events it fires in (1 ms bins, the "
        "code's unnormalized 100-point Gaussian window); least squares"
    ),
    "unmatched": (
        "9 of the paper's 10 sessions: Rat 4 session 1's spikes are not in the deposit",
        "candidate events from single units only: the multi-unit clusters are "
        "not deposited",
        "no pyramidal-cell filter: the waveforms are not deposited",
        "neurospatial's decoder, without the code's rate floors (see "
        "TIROLE_2022's notes)",
        "our shuffles, not the authors'",
        "the code's re-exposure option for Rat 2 session 1 (four tracks): the "
        "authors' pipelines pass 2 (remapping_pipeline.m) or [1,3;2,4] "
        "(batch_analysis.m), the paper does not say which made Figure 3A, and "
        "our Octave run and the port pass []. Under [] an event significant on "
        "a track and on its re-exposure keeps one only with a 60% share; under "
        "2 the two exposures are judged apart. With 2, that session's final "
        "events on tracks 1 and 2 go from 60 and 119 to 66 and 133, and ours "
        "gives B = 0.0541, R^2 = 0.471, F(1,223) = 198.3",
    ),
    "attempted": None,
    "why": None,
}
