"""What neurospatial reproduces of the paper behind the ``pfeiffer_2013`` dataset."""

from __future__ import annotations

from typing import Any

#: Pfeiffer's candidate windows against ``ripple_detection``'s detectors, both
#: ways: a window "overlaps" another when their open spans share any time.
DETECTION_CHECK: dict[str, Any] = {
    "what": (
        "ripple_detection.literature_methods' Pfeiffer detectors at the commit "
        "pyproject.toml pins, against the 322 windows of events['ripples']"
    ),
    "not_run": {
        "pfeiffer_2013_ripples": (
            "needs the LFP: the 150-250 Hz envelope of one electrode per "
            "tetrode, averaged, smoothed 12.5 ms, peaks above 3 SD over time "
            "below 5 cm/s (P&F 2013, Methods). The file holds no LFP, and no "
            "proxy is made from spikes"
        ),
        "pfeiffer_2015": (
            "needs the LFP likewise: the same envelope, bounds at the mean, 50 "
            "ms to 2 s (P&F 2015, Supplementary Materials). The file holds no LFP"
        ),
    },
    "method": "pfeiffer_2013",
    "inputs": (
        "every unit's spikes counted at 1 kHz over the spikes' support, the 203 "
        "excitatory units as the pyramidal cells the histogram counts, and the "
        "recording's speed (neurospatial's session speed, interpolated onto the "
        "grid): the paper does not say how it computed velocity"
    ),
    "detected": 402,
    "his_overlapped": (272, 322),
    "ours_overlapped": (291, 402),
    "significant_overlapped": (103, 110),
    "missed_below_3_sd": 30,
    "missed_reaching_5_cm_s": 26,
    "why": (
        "Pfeiffer's 322 are not population bursts by the 2013 rule: of the 50 "
        "this detector misses, 30 never rise 3 SD above the stopped mean of the "
        "excitatory units' 1 ms histogram smoothed 10 ms (our recomputation, a "
        "diagnostic), and 26 reach 5 cm/s on our speed, where the detector "
        "counts no time. Maboudi et al. 2018's Methods say that in the open "
        "field they 'used the previously reported criteria (Pfeiffer and "
        "Foster, 2013) for identifying PBEs' and 'to identify replay events "
        "from PBEs', but their code counts these windows and labels as P&F "
        "2015's. Their Figure6.ipynb (commit 962b387, cells 12 and 18 counted "
        "from 0) prints 'Brad Pfeiffer reported 815/2980 (27.3 %) significant "
        "events', the sum of len(BradSignificantRippleIDs) over the 8 sessions "
        "against PBEs.n_epochs, with PBEs cut from BradRippleStartEndTimes "
        "('203 units (322 segments)' for this one). 815 is P&F 2015's count of "
        "trajectory events, and the n_SWRs of Krause's metadata.py for the 8 "
        "sessions sum to 2,980. P&F 2015 took its candidates from the LFP "
        "ripple envelope, so these are most likely its ripple windows; neither "
        "LFP detector can run on this file. 103 of the 110 significant "
        "windows are found"
    ),
}

#: The ``neurospatial.replay`` presets on Pfeiffer's 322 windows against his
#: 110 significant labels. ``both`` counts windows he labels and the preset
#: judges a trajectory, ``his_only`` those he labels alone.
JUDGING_CHECK: dict[str, Any] = {
    "what": (
        "PFEIFFER_FOSTER_2015 and PFEIFFER_FOSTER_2013, unmodified, on each of "
        "the 322 windows, against params['significant']"
    ),
    "pipeline": (
        "place fields as in code by Pfeiffer's collaborators on his data "
        "(Maboudi et al. 2018's Figure6.ipynb, 'Brad smoothed position "
        "estimates with SD of 4 cm', calling nelpy 0.1.2's "
        "TuningCurve2D.smooth; Krause & Drugowitsch 2022's "
        "ratday_preprocessing.py): spike counts divided by occupancy, then "
        "the rate smoothed with a 4 cm Gaussian. Here compute_spatial_rates "
        "on rec.env (2 cm bins) with method='binned', no bandwidth and "
        "min_speed=5 cm/s over the whole session gives the rate; unvisited "
        "bins are set to 0, as both codes do (Krause's nan_to_num; nelpy "
        "divides by 1 where the occupancy is 0), every bin is raised to at "
        "least 0.01 Hz, as nelpy's TuningCurve2D does when it is built, before "
        "smooth is called (minbgrate, default 0.01 Hz: _tuningcurve.py at tag "
        "0.1.2, lines 112-113 and 150), and the rate is smoothed with "
        "Environment.compute_gaussian_kernel(bandwidth=4) weights, each bin's "
        "renormalized over the arena's bins. Both codes smooth with scipy's "
        "gaussian_filter, which reflects at their grid's edges; this arena is "
        "turned 1.9 degrees on its 2 cm lattice, so renormalizing within the "
        "walls stands in for that reflection (scipy's call itself is the "
        "rate_truncated_gaussian rows of kernel_sensitivity_2015). Krause "
        "avoids zero rates with a Gamma prior on the fields he decodes with "
        "instead; that is not applied. Then the papers' place-field rule "
        "keeps the excitatory units whose field peaks above 1 Hz: 202 of the "
        "203 (the other peaks at 0.86 Hz). "
        "decode_position (Poisson, uniform prior over all 10,000 bins, the "
        "unvisited ones too, as both codes decode) in 20 ms windows advanced "
        "5 ms from each window's start, the last cut at its end; "
        "detect_replay with each preset. compute_spatial_rates cannot build "
        "these fields itself: method='binned' with a bandwidth smooths the "
        "rate with the diffusion kernel, as an average over visited bins only"
    ),
    "n_units": (202, 203),
    "visited_bins": (6321, 10000),
    "presets": {
        "pfeiffer_foster_2015": {
            "judged": 74,
            "both": 66,
            "ours_only": 8,
            "his_only": 44,
            "neither": 204,
            "agreement": 0.839,
            "kappa": 0.61,
        },
        "pfeiffer_foster_2013": {
            "judged": 89,
            "both": 42,
            "ours_only": 47,
            "his_only": 68,
            "neither": 165,
            "agreement": 0.643,
            "kappa": 0.168,
        },
    },
    # Recorded before 2026-12-04 as "the papers' order": all 203 units,
    # compute_spatial_rates(method="gaussian_kde"), spike counts and occupancy
    # each smoothed with the 4 cm Gaussian, then divided, unvisited bins out of
    # the prior. The papers do not state that order; their words fit either.
    "presets_gaussian_kde": {
        "pfeiffer_foster_2015": {
            "judged": 81,
            "both": 70,
            "ours_only": 11,
            "his_only": 40,
            "neither": 201,
            "agreement": 0.842,
            "kappa": 0.624,
        },
        "pfeiffer_foster_2013": {
            "judged": 95,
            "both": 47,
            "ours_only": 48,
            "his_only": 63,
            "neither": 164,
            "agreement": 0.655,
            "kappa": 0.208,
        },
    },
    "his_only_2015": {
        "short_of_80_cm": 44,
        "short_of_11_bins": 0,
        "mean_distance_median": 58.7,
        "map_distance_median": 77.2,
        "map_reaching_80_cm": 21,
        "peak_posterior_median": 0.051,
        "peak_posterior_median_both": 0.065,
    },
    # Recorded 2026-12-04 before nelpy's floor was added: the pipeline above
    # without the 0.01 Hz floor, the same 202 units.
    "presets_no_floor": {
        "pfeiffer_foster_2015": {
            "judged": 74,
            "both": 65,
            "ours_only": 9,
            "his_only": 45,
            "neither": 203,
            "agreement": 0.832,
            "kappa": 0.595,
        },
        "pfeiffer_foster_2013": {
            "judged": 81,
            "both": 38,
            "ours_only": 43,
            "his_only": 72,
            "neither": 169,
            "agreement": 0.643,
            "kappa": 0.152,
        },
    },
    # PFEIFFER_FOSTER_2015 against his labels with the place fields read
    # eleven ways, all at 5 cm/s and 4 cm. Rate smoothed after dividing:
    # ``binned`` (the run fixed beforehand: the package's diffusion kernel,
    # averaged over visited bins), ``rate_gaussian`` (the pipeline above;
    # ``_no_floor`` without nelpy's 0.01 Hz floor) and
    # ``rate_truncated_gaussian`` (scipy's gaussian_filter with its defaults,
    # the call in both codes, on the floored rate on the arena's lattice: cut
    # at 4 SD, cells past the arena's walls 0). Spike counts and occupancy
    # smoothed apart, then divided: ``gaussian_kde`` (presets_gaussian_kde),
    # ``diffusion_kde`` (a heat kernel that reflects at the walls) and scipy's
    # ``truncated_gaussian``. ``_all_bins`` rows decode the unvisited bins
    # too; the others leave them out of the prior. The ``rate_`` rows use the
    # 202 units their fields keep; the others all 203, every one of which
    # peaks above 1 Hz there.
    "kernel_sensitivity_2015": {
        "binned": {
            "judged": 78,
            "both": 65,
            "ours_only": 13,
            "his_only": 45,
            "neither": 199,
            "agreement": 0.82,
            "kappa": 0.569,
        },
        "rate_gaussian": {
            "judged": 78,
            "both": 66,
            "ours_only": 12,
            "his_only": 44,
            "neither": 200,
            "agreement": 0.826,
            "kappa": 0.584,
        },
        "rate_gaussian_all_bins": {
            "judged": 74,
            "both": 66,
            "ours_only": 8,
            "his_only": 44,
            "neither": 204,
            "agreement": 0.839,
            "kappa": 0.61,
        },
        "rate_gaussian_no_floor": {
            "judged": 75,
            "both": 67,
            "ours_only": 8,
            "his_only": 43,
            "neither": 204,
            "agreement": 0.842,
            "kappa": 0.619,
        },
        "rate_gaussian_all_bins_no_floor": {
            "judged": 74,
            "both": 65,
            "ours_only": 9,
            "his_only": 45,
            "neither": 203,
            "agreement": 0.832,
            "kappa": 0.595,
        },
        "rate_truncated_gaussian": {
            "judged": 77,
            "both": 66,
            "ours_only": 11,
            "his_only": 44,
            "neither": 201,
            "agreement": 0.829,
            "kappa": 0.591,
        },
        "rate_truncated_gaussian_all_bins": {
            "judged": 73,
            "both": 64,
            "ours_only": 9,
            "his_only": 46,
            "neither": 203,
            "agreement": 0.829,
            "kappa": 0.587,
        },
        "gaussian_kde": {
            "judged": 81,
            "both": 70,
            "ours_only": 11,
            "his_only": 40,
            "neither": 201,
            "agreement": 0.842,
            "kappa": 0.624,
        },
        "diffusion_kde": {
            "judged": 83,
            "both": 69,
            "ours_only": 14,
            "his_only": 41,
            "neither": 198,
            "agreement": 0.829,
            "kappa": 0.596,
        },
        "truncated_gaussian": {
            "judged": 79,
            "both": 68,
            "ours_only": 11,
            "his_only": 42,
            "neither": 201,
            "agreement": 0.835,
            "kappa": 0.607,
        },
        "truncated_gaussian_all_bins": {
            "judged": 87,
            "both": 71,
            "ours_only": 16,
            "his_only": 39,
            "neither": 196,
            "agreement": 0.829,
            "kappa": 0.6,
        },
    },
    # Differences in kappa between rows of kernel_sensitivity_2015. ``order_``:
    # the same kernel, unvisited bins out, no floor, counts and occupancy
    # smoothed apart minus the rate smoothed (the Gaussian pair differs also
    # by the one unit the rate fields drop). ``unvisited_decoded_``: the same
    # rate fields, unvisited bins decoded minus left out. ``floor_``: the same
    # rate fields and units, with nelpy's 0.01 Hz floor minus without.
    "kappa_effects_2015": {
        "order_gaussian": 0.005,
        "order_diffusion": 0.027,
        "unvisited_decoded_gaussian": 0.026,
        "unvisited_decoded_truncated_gaussian": -0.004,
        "unvisited_decoded_gaussian_no_floor": -0.024,
        "floor_gaussian_all_bins": 0.015,
        "floor_gaussian": -0.035,
    },
    "why": (
        "the 44 windows he labels and PFEIFFER_FOSTER_2015 rejects all decode "
        "here to segments of at least 11 time bins whose start and end fall "
        "short of 80 cm, a median 58.7 cm apart by the posterior means. Their "
        "decoding is also less sharp: the median row puts 0.051 of the "
        "posterior in its peak bin, against 0.065 in the 66 windows both call "
        "trajectories. A broad posterior pulls its mean toward the arena's "
        "centre, but that is not the whole cause: over the same segment the "
        "MAP runs a median 77.2 cm, and reaches 80 cm in only 21 of the 44. "
        "How the place fields are read moves kappa from 0.569 to 0.624 across "
        "eleven readings (kernel_sensitivity_2015), and no single choice "
        "dominates: with the same kernel, smoothing counts and occupancy apart "
        "instead of the rate adds 0.005 (Gaussian) or 0.027 (the package's "
        "diffusion kernel); nelpy's 0.01 Hz floor adds 0.015 when every bin is "
        "decoded but takes 0.035 away when unvisited bins are left out; and "
        "decoding the unvisited bins moves kappa by -0.024 to +0.026 "
        "(kappa_effects_2015). Neither paper says how "
        "unvisited bins or the speed were handled, and no code of theirs was "
        "published, so what made his decoded paths longer is not known "
        "(unsettled). PFEIFFER_FOSTER_2013's lower agreement is expected if "
        "the labels are 2015's: a different rule on the same windows"
    ),
    "presets_against_the_papers": (
        "both presets state their papers' rules as the Methods give them: "
        "PFEIFFER_FOSTER_2013 the MAP, steps under 20 cm, at least 10 steps (11 "
        "time bins), 40 cm start to end; PFEIFFER_FOSTER_2015 the posterior "
        "mean ('weighted mean posterior probability'), steps under 50 cm, at "
        "least 10 steps, 80 cm. The 2013 shuffle tests are not applied (every "
        "trajectory event passed them, the paper says), and the 2015 paper has "
        "none. Neither paper published code"
    ),
}

#: The paper's finding this dataset reproduces, or why there is none yet.
WORKED_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": (
        "Pfeiffer's own per-event labels, 110 of his 322 windows, reproduced by "
        "the trajectory-event rule of the paper that most likely made them"
    ),
    "quote": (
        '"each candidate replay event was truncated to the longest sequence of '
        "time frames with a weighted mean posterior probability less than 50 cm "
        "from that of the previous frame. Candidate events with fewer than 10 "
        "steps in the final sequence or a start-to-end distance less than 80 cm "
        'were eliminated from future analysis." (P&F 2015, Supplementary '
        "Materials, Trajectory Event Analysis)"
    ),
    "source": (
        "Pfeiffer & Foster 2015 (Science 349:180), Supplementary Materials and "
        "Methods; the labels are the file's BradSignificantRippleIDs. Maboudi et "
        "al. 2018, who used Pfeiffer's events, report 815 of 2,980 over their 8 "
        "sessions as P&F 2015's trajectory events, the 815 that paper reports; "
        "their Figure6.ipynb counts the 815 as BradSignificantRippleIDs "
        "summed over the sessions"
    ),
    "paper": (
        "110 of 322 labelled in the file (34.2%). P&F 2013 reports 144 to 373 "
        "trajectory events per session (25.3% to 43.9% of candidates), 274 for "
        "R1 D1, but on its own population-burst candidates under its own rule: "
        "274 is more than the 110 and its candidates are not the 322, so neither "
        "the count nor the share can be set against the 110"
    ),
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (
        "how the papers handled unvisited bins and computed speed: not stated, "
        "and no code of theirs was published; the place fields follow code by "
        "their collaborators on Pfeiffer's data instead",
        "no LFP, so the 322 windows cannot be re-detected with the 2015 rule",
    ),
    "attempted": {
        "value": 0.839,
        "criterion": (
            "fixed in writing before any window was decoded: "
            "PFEIFFER_FOSTER_2015's verdicts agree with Pfeiffer's labels on at "
            "least 80% of the 322 windows and Cohen's kappa is at least 0.6. "
            "Four place-field readings have been recorded, each chosen after "
            "the ones before had been seen. 1, the run fixed beforehand: the "
            "rate smoothed with the package's diffusion kernel (method="
            "'binned'): 82.0%, kappa 0.569, not met. 2, spike counts and "
            "occupancy each smoothed with the 4 cm Gaussian, then divided "
            "(method='gaussian_kde'), recorded as the papers' order, which the "
            "papers do not state: 84.2%, kappa 0.624, met. 3, as code by "
            "Pfeiffer's collaborators on his data does (decided 2026-12-04): "
            "the rate divided first and smoothed with the 4 cm Gaussian, "
            "unvisited bins decoded: 83.2%, kappa 0.595, not met. 4, the same "
            "with nelpy's 0.01 Hz floor added before smoothing, which completes "
            "that code's construction (added 2026-12-04, after reading 3 was "
            "seen): 83.9%, kappa 0.61 (0.6103), met"
        ),
        "parameters": JUDGING_CHECK["pipeline"],
        "differs": (
            "PFEIFFER_FOSTER_2015 judges 74 trajectories against his 110: 66 of "
            "them his, 8 not, and 44 of his rejected, all 44 because their "
            "decoded path falls short of 80 cm here (JUDGING_CHECK['why'])"
        ),
    },
    "why": (
        "the criterion is met by the place fields of Pfeiffer's collaborators' "
        "code (83.9%, kappa 0.6103), but that reading was chosen after three "
        "others had been seen, and the run fixed beforehand did not meet it "
        "(kappa 0.569). Whether kappa clears 0.6 depends on choices neither "
        "paper reports: across the eleven readings the papers' words and that "
        "code allow, kappa runs from 0.569 to 0.624, and the floor alone moves "
        "it by 0.015 (JUDGING_CHECK['kernel_sensitivity_2015'] and "
        "['kappa_effects_2015']). No worked result in this package counts a "
        "criterion met only after post-hoc changes as reproduced, so this one "
        "is not. The disagreement left is his labelled windows whose decoded "
        "path falls short of 80 cm here, and what made his paths longer is not "
        "stated in either paper"
    ),
}
