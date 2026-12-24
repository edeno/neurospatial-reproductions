"""What neurospatial reproduces of the paper behind the ``olafsdottir_2016`` dataset."""

from __future__ import annotations

from typing import Any

#: The paper's finding this dataset reproduces, or why there is none yet.
WORKED_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": (
        "the share of the rest's candidate events judged replay: 1,826 of the "
        "paper's 4,382, pooled over its 11 sessions"
    ),
    "quote": (
        '"Robust events, with an individual P-value of less than 0.2, were '
        "accepted as replay events and submitted to further analyses (1,826 out "
        'of 4,382 putative events)." (Online Methods)'
    ),
    "source": (
        "Ólafsdóttir, Carpenter & Barry 2016, Nature Neuroscience 19:792-794, "
        "Online Methods"
    ),
    "paper": "41.7% over 11 sessions pooled; no share per session",
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (
        "the paper's place cells: interneurons were 'narrow waveforms and high "
        "firing rates' with no numbers; here a mean track rate above 5 Hz, fixed "
        "before the run, which removes 2 of 56 CA1 units",
        "the paper's sessions and candidates: it gives neither its candidates "
        "per session nor which day each session is; here 1,118 on one day, "
        "against a mean of 398 per session in the paper",
        "the shuffle: rate maps rotated by 0 to n_bins - 1 bins here, 1 to "
        "n_bins - 1 in the Methods",
    ),
    "attempted": {
        "value": 0.615,
        "criterion": (
            "not met. Fixed in writing before any analysis of these data: the "
            "share judged replay lies within 10 points of the paper's pooled "
            "41.7%, 31.7% to 51.7%. Two readings, the second made after the "
            "first was seen. 1, the run fixed beforehand, OLAFSDOTTIR_2016 as "
            "then packaged (the line fit of Davidson et al.: speeds from 2 m/s, "
            "the median band mass off the track, time bins without spikes "
            "kept) and spikes counted to one sample before each event's end: "
            "681 of 1,118 (60.9%), not met. 2, OLAFSDOTTIR_2016 following the "
            "paper's Supplementary Software (lineTraj_decode.m, "
            "decode_calcPosterior.m: speeds from 1 m/s, zeros off the track, "
            "lines on the track for a third of the time bins, time bins without "
            "spikes set to 0), p = k / n with ties counted, and spikes counted to "
            "each event's last ms, as that code does (decided 2026-12-04, after "
            "reading 1 was seen): 688 of 1,118 (61.5%), not met"
        ),
        "parameters": (
            "default session R2336-2015-11-01. Place cells: CA1 units with a "
            "field of 20 cm or more above their mean track rate (the paper: at "
            "least 20 cm long; the bound at the mean rate is the 2017 paper's) "
            "and a peak above 1 Hz in the outbound or inbound map (2 cm bins, "
            "3 cm/s, Gaussian "
            "sigma 10 cm, ends and corners left out), mean rate 5 Hz or less: 52. "
            "Candidates: literature_methods.olafsdottir_2016 at ripple_detection "
            "0eddae64 on the rest alone at 1 kHz: 1,118. Judged by "
            "OLAFSDOTTIR_2016 as packaged (100 place-field shuffles, p = k / n < "
            "0.2, the smaller p of the outbound and inbound maps), 10 ms bins "
            "from each event's start to its last ms, rng 2026 + the event's "
            "index"
        ),
        "differs": (
            "the paper's own line-fit code, ported and run with the Methods' "
            "shuffle on 30 of these events, judges 21 replay where the preset "
            "judges 20, all 20 by both: the gap to the paper is not in the line "
            "fit or the decoder. The candidates' CA1 ripple power is 10.6 times "
            "that of the rest outside them, so they are ripple-like events"
        ),
    },
    "why": (
        "the share of 61.5% (60.9% as first run) lies above the band fixed "
        "beforehand, and the paper's own code gives about the same on these "
        "events. What the "
        "deposit cannot settle is which events and cells the paper judged: it "
        "gives no share or candidate count per session, its place-cell rule "
        "leaves the interneuron cut unstated, and this day holds 56 CA1 units "
        "where Supplementary Table 1 lists 71 or 48 place cells for R2336. So "
        "no share here is presented as the paper's"
    ),
}

#: A finding of Ólafsdóttir, Carpenter & Barry 2017 (Neuron 96:925-935), on the
#: same rats and track, tried on the deposit's track trials: awake replay at the
#: corners. Apart from ``WORKED_RESULT`` because it is another paper's.
AWAKE_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": (
        "the share of putative trajectory events at the track's corners judged "
        "replay: 36.88% of engaged and 38.60% of disengaged events, 513 of "
        "1,347 pooled over 24 sessions"
    ),
    "quote": (
        '"We identified a total of 149 engaged replay events and 364 disengaged '
        "replay events ... the percentage of putative events qualifying as replay "
        "events for the two categories was not different (36.88% versus 38.60%, "
        'p = 0.28; Figure 3E)." (Results)'
    ),
    "source": (
        "Ólafsdóttir, Carpenter & Barry 2017, Neuron 96:925-935, Results and "
        "STAR Methods"
    ),
    "paper": (
        "38.1% pooled: 149 of 404 engaged and 364 of 943 disengaged (404 and 943 "
        "inferred: the only counts that give 36.88% and 38.60% to the hundredth)"
    ),
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (
        "the sessions: the paper lists none of its 24, so that these days are "
        "among them is inferred from the rat IDs, and the paper's own exclusion "
        "of R2336's day 4 cannot be applied",
        "the corner stops: the paper gives no distance from a corner; here "
        "within 20 cm along the track until 40 cm away, chosen on the default "
        "day's slow samples (session speed) before any candidate was detected. "
        "Of the samples below 3 cm/s within 40 cm of a corner, 87% are within "
        "20 cm on the default day and 73% on R2192-2014-09-17",
        "the speed: the paper does not say how it was estimated; here the "
        "Barry lab's own position code (postprocess_pos_data), which weights "
        "the little LED by the share of frames it was found in and fills its "
        "gaps linearly, so it can bias the head position. 563 putative "
        "trajectory events on 10 days, against the paper's 1,347 on 24 "
        "sessions",
        "the shuffle's ties: k counts shuffles that tie the event; the paper "
        "does not say",
    ),
    "attempted": {
        "value": 0.387,
        "criterion": (
            "fixed in writing before any track candidate was detected: pooled "
            "over the deposit's days, the share of putative trajectory events "
            "judged replay lies within 10 points of the paper's pooled 38.1%, "
            "28.1% to 48.1%. Four readings have been recorded, each chosen "
            "after the ones before had been seen. 1, the run fixed beforehand: "
            "place fields of 20 cm (the 2016 paper's, though the rule written "
            "beforehand says the 2017 paper's 20 contiguous 2 cm bins), the "
            "session speed (compute_speed's defaults), OLAFSDOTTIR_2017 as then "
            "packaged, p = (k + 1) / (n + 1) < 0.025: 97 of 325 (29.8%), met. "
            "2, fields corrected to 40 cm: 99 of 372 (26.6%), not met. 3, the "
            "paper's 97.5th-percentile rule, p = k / n < 0.025, now the "
            "preset's count (decided 2026-12-04, after reading 2): 127 of 372 "
            "(34.1%), met. 4, every speed of the analysis from the Barry lab's "
            "position code, postprocess_pos_data, PythonSpkAnalysis d51c15a "
            "(the rate maps' 10 cm/s, the decoding error's running bins and the "
            "events' 3 cm/s; decided 2026-12-04, after readings 1 to 3 were "
            "seen): 218 of 563 (38.7%), met; engaged 65 of 151 (43.0%), "
            "disengaged 153 of 412 (37.1%). Counted as in reading 1, reading 4 "
            "gives 193 (34.3%)"
        ),
        "parameters": (
            "every deposit day (the paper's inclusion, a median running decoding "
            "error of 30 cm or less in 500 ms bins, passes all 10: 5.1 to 20.5 "
            "cm). Place cells: CA1 units with a field of 20 contiguous 2 cm bins "
            "(40 cm) above their mean track rate and a peak above 1 Hz in the "
            "outbound or inbound map (2 cm bins, above 10 cm/s, Gaussian sigma "
            "10 cm, ends and corners left out), mean rate 5 Hz or less: 24 to 65 "
            "a day. Speed: params['lab_speed']. Candidates: "
            "literature_methods.olafsdottir_2017(analysis='trajectory') at "
            "ripple_detection 0eddae64 on the track trial at 1 kHz, kept when "
            "wholly inside one engaged or disengaged section of rec.epochs. "
            "Judged by OLAFSDOTTIR_2017 as packaged (100 place-field shuffles, "
            "p = k / n < 0.025, ties counted), each direction's 10 ms posterior "
            "scored and the higher score's direction kept with its p, rng 2017 + "
            "the event's index in its day and section"
        ),
        "differs": (
            "the lab's speed is known at every frame, where the session speed "
            "is unknown wherever the big LED is not found, and ripple_detection "
            "leaves out an event with any sample of unknown speed: 563 putative "
            "events against 372. Engaged events are replay more often than "
            "disengaged ones here (43.0% against 37.1%); the paper found them "
            "alike (36.88% and 38.60%)"
        ),
    },
    "why": (
        "the share at the lab's speed, 38.7%, meets the criterion, but that "
        "reading was chosen after three others had been seen, and the reading "
        "fixed beforehand met it only with the 2016 paper's field length; the "
        "40 cm fields the written rule asks for gave 26.6%. No worked result in "
        "this package counts a criterion met only after post-hoc changes as "
        "reproduced. The deposit cannot say which of the paper's 24 sessions "
        "these days are"
    ),
}

#: The 2017 paper's main finding on the same days, as a second criterion fixed
#: before the run, on the Methods' reactivation decode (both directions on one
#: scale, ``decode_jointly``), with the decode fixed before the run beside it.
AWAKE_CONTENT: dict[str, Any] = {
    "met": True,
    "quote": (
        '"Engaged events showed a robust bias to reactivate spatial firing '
        "congruent with an animal's current direction of travel (62.26% versus "
        'chance, p < 0.0001 ...)", disengaged 52.19%, "engaged versus '
        'disengaged, p < 0.0001" (Results)'
    ),
    "criterion": (
        "pooled over the days, engaged reactivation events are congruent more "
        "often than the cell-ID shuffle's chance and than disengaged events, "
        "each in more than 97.5% of 10,000 bootstrap resamples (the paper's "
        "test). Four readings, each chosen after the ones before had been "
        "seen: 1, the decode fixed beforehand (each direction normalized "
        "apart), 20 cm fields, session speed: not met; 2, the same with 40 cm "
        "fields: not met; 3, both directions decoded on one scale "
        "(decode_jointly), as the Methods do: not met (engaged above "
        "disengaged in 55.3% of resamples); 4, the same at the Barry lab's "
        "speed (decided 2026-12-04, after readings 1 to 3): met, engaged above "
        "disengaged in 97.8% of resamples, just over the 97.5% asked. Met only "
        "by a reading chosen after the others were seen, so not counted as "
        "reproduced"
    ),
    "decoded_jointly": {
        "engaged": (314, 506),
        "disengaged": (710, 1251),
        "chance": {"engaged": 0.4736, "disengaged": 0.5036},
        "above_chance": {"engaged": 1.0, "disengaged": 1.0},
        "engaged_above_disengaged": 0.9778,
    },
    "session_speed_decoded_jointly": {
        "engaged": (165, 273),
        "disengaged": (578, 963),
        "chance": {"engaged": 0.4894, "disengaged": 0.513},
        "above_chance": {"engaged": 1.0, "disengaged": 1.0},
        "engaged_above_disengaged": 0.5533,
    },
    "pre_registered_separately_normalized": {
        "engaged": (111, 273),
        "disengaged": (509, 963),
        "chance": {"engaged": 0.4991, "disengaged": 0.4814},
        "above_chance": {"engaged": 0.0006, "disengaged": 0.9979},
        "engaged_above_disengaged": 0.0001,
    },
    "pre_registered_run": {
        "engaged": (122, 282),
        "disengaged": (519, 994),
        "chance": {"engaged": 0.5045, "disengaged": 0.4818},
        "above_chance": {"engaged": 0.0085, "disengaged": 0.9934},
        "engaged_above_disengaged": 0.0047,
    },
    "direction_while_running": {"separately": (1354, 2561), "jointly": (1963, 2561)},
    "cause": (
        "the Methods decode each event with the outbound and the inbound maps "
        "and sum each of the six arms' probability 'to identify which arm was "
        "being expressed most strongly'; they normalize a posterior to sum to "
        "one only in the trajectory analysis, and their congruence measure "
        "(Pc - Pi) / (Pc + Pi) would always be 0 if each direction summed to 1. "
        "So the two directions share one scale, as in decode_jointly. Decoded "
        "so, at the lab's speed, engaged events are congruent in 314 of 506 "
        "(62.1%, the paper 62.26%) against a chance of 47.4%, and disengaged "
        "events in 710 of 1,251 (56.8%, the paper 52.19%) against 50.4%. At "
        "the session speed they were 165 of 273 (60.4%) and 578 of 963 "
        "(60.0%). The decode fixed before the run normalized each direction "
        "apart, which misreads the Methods: on the default day's runs it names "
        "the running direction in 1,354 of 2,561 500 ms bins (52.9%), and "
        "decode_jointly in 1,963 (76.7%). The place fields were 20 cm in the "
        "first run and corrected to 40 cm after its result was seen"
    ),
}
