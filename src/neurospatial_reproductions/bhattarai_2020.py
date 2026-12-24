"""What neurospatial reproduces of the paper behind the ``bhattarai_2020`` dataset."""

from __future__ import annotations

from typing import Any

#: The paper's replay finding, and our attempt on the default session.
WORKED_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": (
        "about half of the candidate replay events in the reward zone are "
        "significant replays of the current trajectory"
    ),
    "quote": (
        '"We found 2,573 candidate replay events that are related to the current '
        'trajectory (correct path in the current block)" (Results, "Replay '
        'Events"); "An event was considered as a significant replay if P < 0.05 '
        '(n = 1342; 52.2% of candidate replay events" (SI Appendix, "Replay '
        'events"); Table S1 lists each set, 278 candidates and 153 replays for '
        "rat 2, set 2"
    ),
    "source": (
        "Bhattarai, Lee & Jung 2020, PNAS 117:689-697, Results, and its SI "
        'Appendix, Materials and Methods ("SWR events", "Replay events") and '
        "Table S1"
    ),
    "paper": 0.522,
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (
        "one LFP channel, where the paper averaged the power of two tetrodes",
        "the channel sits at its rails in 21% of samples on this set",
        "place cells are those detect_place_fields finds a field in, not the "
        "paper's three criteria; 550 over the 25 sets' session unions against "
        "Table S1's 497",
        "an SWR's five place cells are the block's, not any block's, since "
        "bhattarai_2020 takes one selection",
        "how an event ends is not stated: the last spike of the 300 ms window",
        "how the last 20 ms window of an event is handled is not stated: here it "
        "is the first to reach the last spike, cut there and decoded as a whole "
        "window, and on 37 events the verdict depends on this",
    ),
    "attempted": {
        "value": 0.297,
        "criterion": (
            "the share of candidates judged replay exceeds the 95th percentile of "
            "the same share with cell identities permuted within each block (20 "
            "draws, seed 2026: 5.4% to 32.4%, 95th percentile 27.3%); fixed before "
            "any null ran, and met, by one event of 37 and below the largest "
            "draw"
        ),
        "parameters": (
            "literature_methods.bhattarai_2020 at ripple_detection 0eddae64, the "
            "file's one channel in both LFP columns, power_measure "
            "'squared_signal', window_end_rule 'last_spike', each block's place "
            "cells, the reward period of its free-choice trials; rate maps of "
            "complex-spike units on sequence_track (binned, 2 cm, bandwidth 6 cm, "
            "above 4 cm/s, forced and correct free-choice trials); 20 ms windows "
            "in 10 ms steps from the event's start, the last being the first to "
            "reach the event's last spike and cut there; BHATTARAI_2020"
        ),
        "differs": (
            "11 of 37 candidates are judged replay against Table S1's 153 of 278. "
            "That the criterion is met is not firm: 200 draws of the same null put "
            "the 95th percentile at 27.0%, and 6 of them reach 29.7%; and one more "
            "row at each event's end, holding only spikes the row before holds, "
            "gives 8 of 37 (21.6%), below that row rule's own 32.4%. "
            "Candidates are lost at the SWR gate: 0.12 SWRs with five place cells "
            "per correct trial in the reward period over the 25 sets (0.49 on this "
            "set) against the paper's 0.61 (p. 693). The paper's 132,665 SWRs are "
            "not that quantity: 76,609 in the reward zone would be 19 per trial, "
            "so that count is at another stage. Without the gate the same bursts "
            "number 534 here (5,019 over the sets, 2,573 in the paper), of which "
            "148 are judged replay (27.7%, above that null's 95th percentile of "
            "19.9%). Before BHATTARAI_2020 left shuffles that tie the event out "
            "of k, as the paper counts only shuffles 'greater than' the event "
            "(changed 2026-12-04, after this result was seen), it was 147 "
            "(27.5%); the 20.1% recorded then is not what the committed test "
            "gives, 19.9% with either count. Over the sets 1,024 (20.4%), and "
            "the recipe over the sets 42 of 187 (22.5%), were measured with ties "
            "counted and not run again. The recipe's events last 232 ms and the "
            "bursts "
            "244 ms against the paper's 152 ms. The null itself calls about 17% "
            "of events replay"
        ),
    },
    "planted_recall": {
        "judged": 55,
        "planted": 296,
        "reading": (
            "replay planted into the 37 windows, keeping every spike's time and "
            "drawing its cell from these rate maps along a real running path "
            "played 15 times faster, is judged replay 18.6% of the time (21.7%, "
            "347 of 1,602, on the 534 bursts). Events with no content pass 8.1% "
            "and events that stay in one place 16.2%. So this judge passes "
            "about one known replay in five here, and neither 29.7% nor the "
            "paper's 52% can be read as a rate of replay, and a low share is not "
            "evidence of its absence. This is a limit of what the number can say, "
            "not a measurement of the rats: planted events come from the model the "
            "decoder assumes, and compression 15 is a choice"
        ),
    },
    "why": (
        "the paper's candidates need an SWR detected on two tetrodes, and the "
        "archive holds one channel. Its rails are in the file, not our reader: "
        "float64 values stop at exactly +/-327.67, and every set's length is a "
        "multiple of 512, a Neuralynx record, so the clipping probably came at "
        "acquisition (inferred). The rails do not cause the low count. They sit "
        "in running (8% to 87% of samples, against 0.1% to 20% when still), the "
        "crossing rate does not follow them over the sets (Spearman 0.15; 0.29 "
        "per s on the five least clipped sets, 0.32 on the five most), and "
        "clipping a clean set harder raises the count. A threshold from clean, "
        "still or reward-period samples gives at most 0.24 SWRs per correct "
        "trial, not 0.61. The likelier cause, inferred, is which channel this "
        "is, and the files do not say. Its ripple is weak: population bursts in "
        "the reward period raise its 100-250 Hz power only 1.4 times, and at "
        "rest, away from any rail, 1.7 times at 160 to 190 Hz over 1.3 times at "
        "300 to 400 Hz, a small peak in at least 20 of the 25 sets, with a median 17% of "
        "bursts above moments 0.5 s away (5% by chance). On it the paper's "
        "detector passes 187 candidates over the 25 sets, not 2,573, and 42 "
        "replays, not 1,342. Nothing was tuned to close this"
    ),
}
