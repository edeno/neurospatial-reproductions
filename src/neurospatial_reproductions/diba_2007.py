"""What neurospatial reproduces of the paper behind the ``diba_2007`` dataset."""

from __future__ import annotations

from typing import Any

#: The session with positions from Maboudi et al. 2018's sample file.
POSITION_SESSION = "2006-6-7_16-40-19"

#: The preplay/replay shares on the session with positions, measured with
#: ``tests/diba_2007_replay.py`` and pinned by
#: ``tests/test_diba_2007.py``: per segment and pooled, with hc-3's
#: units (the loaded data) and, to name the cause of the gap, with Diba's
#: own sorting of the same recording (Maboudi et al.'s ``spikes_noIN``).
REPLAY_CHECK: dict[str, Any] = {
    "session": POSITION_SESSION,
    "place_cells": {
        "long_track": {"increasing": 13, "decreasing": 11},
        "short_track": {"increasing": 14, "decreasing": 9},
    },
    "hc3_units": {
        "long_track": {
            "events": 224,
            "forward": 8,
            "reverse": 12,
            "forward_before": 4,
            "reverse_after": 11,
        },
        "short_track": {
            "events": 490,
            "forward": 22,
            "reverse": 34,
            "forward_before": 14,
            "reverse_after": 30,
        },
        "pooled": {
            "events": 714,
            "forward": 30,
            "reverse": 46,
            "forward_before": 18,
            "reverse_after": 41,
        },
    },
    "diba_sorting": {
        "long_track": {
            "events": 242,
            "forward": 14,
            "reverse": 21,
            "forward_before": 5,
            "reverse_after": 19,
        },
        "short_track": {
            "events": 714,
            "forward": 97,
            "reverse": 51,
            "forward_before": 49,
            "reverse_after": 47,
        },
        "pooled": {
            "events": 956,
            "forward": 111,
            "reverse": 72,
            "forward_before": 54,
            "reverse_after": 66,
        },
    },
    # hc-3 events (as the pipeline groups overlapping windows) per second
    # the rat is still (speed at or below 10 cm/s) on a platform, the
    # paper's "events per second of immobility": 224 / 401.8 s and
    # 490 / 915.6 s.
    "events_per_immobile_second": {"long_track": 0.56, "short_track": 0.54},
    # Detected windows of both directions (before overlapping windows are
    # grouped) and how many start after 60 ms with no spike from the
    # window's own template's place cells (the detector's reading), from
    # both templates' place cells, and from every pyramidal unit.
    "silent_before": {
        "long_track": {
            "windows": 277,
            "own_template": 277,
            "both_templates": 243,
            "all_pyramidal": 134,
        },
        "short_track": {
            "windows": 615,
            "own_template": 615,
            "both_templates": 583,
            "all_pyramidal": 255,
        },
    },
    "why": (
        "With hc-3's units, 76 of 714 events (10.6%) are significant, 30 "
        "forward (4.2%) and 46 reverse (6.4%): not significantly more than the "
        "5% in each tail the test passes by chance (one-sided binomial p = "
        "0.86 and 0.0503, the paper's binomial of probability 0.05), against "
        "the paper's 36% and 19%. With Diba's own sorting of the same spikes "
        "(Maboudi et al.'s file, 103 units, interneurons left out, every one "
        "taken as pyramidal since the file has no labels) and the same "
        "pipeline, 183 of 956 are significant (19.1%; forward 11.6%, reverse "
        "7.5%, p < 1e-15 and p = 0.0005 against 5%), forward to reverse 1.5 "
        "(the paper's 1.9), reverse after the run 91.7% (paper 85%), forward "
        "before it 48.6% (paper 95%, p = 0.65 against one half). The sorting "
        "accounts for the excess of significant events; it does not account "
        "for the forward share, which neither sorting raises toward 95%. "
        "These counts use the paper's cut (at most 25 of 500 shuffles as "
        "extreme), set after they were first measured with 24: then hc-3's "
        "units gave 72 significant (27 forward, 45 reverse, p = 0.95 and "
        "0.069) and Diba's sorting 175 (18.3%; 1.6; 91.2% reverse after, "
        "49.5% forward before, p = 0.58). Events are "
        "0.56 and 0.54 per second still on a platform. The paper's rate is "
        "loosely defined: it gives 'averaging 19 events per session, or 0.1 "
        "events per second of immobility', but also 2,450 events in 69 "
        "sessions, 35.5 per session. The detector takes the silence of the "
        "window's own template's cells; of its 892 windows, 826 (92.6%) also "
        "start after 60 ms with no spike from both templates' cells and 389 "
        "(43.6%) after 60 ms with no pyramidal spike, the strictest reading. "
        "Those 389 alone, overlapping ones not grouped, are 0.33 and 0.28 per "
        "second still on a platform"
    ),
}

#: The worked result: the criterion was fixed before the analysis was run
#: (commit "diba_2007: worked-result criterion fixed before the run"), and is
#: not met, so the status is "not possible yet": one session of the paper's 69
#: has positions, and hc-3's units are not the paper's sorting.
WORKED_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": (
        "significant forward-correlated events happen at the start end of the "
        "track before the run (preplay), reverse-correlated ones at the far end "
        "after it (replay)"
    ),
    "quote": (
        '"the majority (841 out of 887, P < 10^-190) of positively correlated '
        "significant events occurred at the start end of the track before "
        "running (preplay), whereas the negatively correlated significant "
        "events (395 out of 464; P < 10^-57) occurred at the other end "
        'following the run (replay; Fig. 1c)"; Fig. 1c: "95% of significant '
        "forward correlated events took place before the run (preplay), "
        "whereas 85% of significant reverse correlated events took place after "
        'the run (replay)."'
    ),
    "source": (
        "Diba & Buzsáki 2007, main text p. 1241 and Fig. 1c; Supplementary "
        "Methods for the event detection and the test"
    ),
    "paper": "95% (841/887) forward before the run; 85% (395/464) reverse after it",
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (
        "one session of the paper's 69 has positions; the paper pools three rats",
        "units are hc-3's sorting, not the paper's: Maboudi et al.'s copy of "
        "the default session (Diba's own sorting) has 103 units against hc-3's "
        "87 clusters, and only 62% of its spikes are hc-3 sorted spikes",
        "'stable single place fields' are not selected: every pyramidal unit "
        "whose direction's rate map peaks at 5 Hz or more is a template cell",
        "the reward areas are the 21 cm platforms placed at the ends of the "
        "samples along the track, an inference; the paper does not say where "
        "on the platform an event must be",
    ),
    "attempted": {
        "value": 0.6,
        "criterion": (
            "fixed before the run. On every track segment of every session "
            "with positions (2006-6-7_16-40-19: the long-track and the "
            "short-track segment), for each running direction: place cells "
            "are pyramidal units whose rate map over that direction's laps "
            "peaks at 5 Hz or more; candidate events are "
            "ripple_detection.literature_methods.diba_2007 (60 ms of silence "
            "(assumed: of that direction's place cells), then max(5, 30%) of "
            "them firing in the next 300 ms, speed at or below 10 cm/s "
            "(assumed: at both ends of the window)), kept "
            "when wholly inside a reward area (within 21 cm of a track end); "
            "each event is judged with replay.methods.DIBA_BUZSAKI_2007 (first "
            "spike, 500 cell-identity shuffles, two-sided p < 0.1) against its "
            "direction's template, and an event found for both directions "
            "(overlapping windows) is assigned as the preset's template_choice "
            "does: among templates on which it is significant, the one with "
            "more active cells, then larger |rho|. A significant event with "
            "rho > 0 is forward, with rho < 0 reverse; it is 'before the run' "
            "when it lies at the start end of its template's direction and "
            "'after the run' at the far end. Reproduced when, pooled over the "
            "segments, more than half the significant forward events are "
            "before the run and more than half the significant reverse events "
            "are after it, each with a one-sided binomial p < 0.05 against one "
            "half; seed 2007. rho is read against the run's firing order, the "
            "paper's template (a sign bug in the first run read it against "
            "position, reversing the decreasing direction: 11 of 24 forward "
            "before the run and 38 of 50 reverse after it, seen before the "
            "fix). Not met: 18 of 29 "
            "forward before the run (62.1%, p = 0.13); 40 of 45 reverse after "
            "it (88.9%, p < 1e-7). Changed after this result was seen: the "
            "assignment of an event found for both directions. The rule above "
            "takes significant templates first; the paper's Supplementary "
            "Results assign an event 'detected twice' to 'the trajectory with "
            "the greater number of participating cells, or else, the template "
            "with the stronger correlation', and detection there is per "
            "template, so significance plays no part. With the paper's rule "
            "(now the preset's), still not met: 16 of 27 forward before the "
            "run (59.3%, p = 0.22); 40 of 45 reverse after it (88.9%, p < 1e-7). "
            "Also changed after these results were seen: the preset's "
            "significance cut. The runs above call an event significant when "
            "2 (k + 1) / 501 < 0.1, k the shuffles at least as extreme in its "
            "tail, so at most 24 of 500; the paper's Supplementary Methods "
            "call it significant when more 'correlated to the place-field "
            "sequence than 95 percent of the shuffled events', read as at most "
            "25 (2 k / 500 <= 0.1, a shuffle as extreme as the event counting "
            "against it), now the preset's. With the paper's assignment and "
            "cut, still not met: 18 of 30 forward before the run (60.0%, p = "
            "0.18); 41 of 46 reverse after it (89.1%, p < 1e-7). With "
            "significant templates first and the paper's cut: 20 of 32 (62.5%, "
            "p = 0.11) and 41 of 46"
        ),
        "parameters": (
            "hc-3's pyramidal units; compute_spatial_rates (diffusion_kde, 5 cm) "
            "on rec.env over each direction's laps; place cells: 13 and 11 per "
            "direction on the long track, 14 and 9 on the short; detection on "
            "a 1 kHz grid; overlapping windows are one event, grouped by "
            "chaining (6 of the 714 hold three windows, two of them of one "
            "direction); 714 events (224 long, 490 short); with the paper's "
            "assignment and cut, long track 4/8 forward before, 11/12 reverse "
            "after; short track 14/22 and 30/34 (16/24 and 30/34 with the "
            "significance-first assignment). With the earlier cut (24 of 500): "
            "long track the same, short track 12/19 and 29/33 (14/21 and "
            "29/33)"
        ),
        "differs": REPLAY_CHECK["why"],
    },
    "why": (
        "the reverse half reproduces (89.1% after the run, paper 85%), the "
        "forward half does not (60.0% before it, paper 95%, p = 0.18; every "
        "reading, before and after the changes, is between 59.3% and 62.5%), "
        "and with hc-3's units the significant events are not significantly "
        "more than chance; Diba's own sorting of the same session restores "
        "the excess of significant events (19.1%) but not the forward share "
        "(48.6%). One session has "
        "positions, so the paper's pooled numbers cannot be approached"
    ),
}
