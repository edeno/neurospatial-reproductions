"""The ``pfeiffer_2013`` dataset's reproduction, recomputed from its recordings."""

from __future__ import annotations

import numpy as np
import pytest
from dataset_helpers import (
    meets,
)
from neurospatial.datasets import load, pfeiffer_2013

from neurospatial_reproductions import pfeiffer_2013 as pfeiffer_2013_records


def _agreement(verdicts, labels, *, digits=3):
    """The confusion counts, agreement and Cohen's kappa, computed here by hand.

    Agreement and kappa are rounded to ``digits``, or exact when it is None.
    """
    both = int(np.sum(verdicts & labels))
    ours_only = int(np.sum(verdicts & ~labels))
    his_only = int(np.sum(~verdicts & labels))
    neither = int(np.sum(~verdicts & ~labels))
    n = verdicts.size
    agreement = (both + neither) / n
    chance = (
        (both + ours_only) * (both + his_only)
        + (his_only + neither) * (ours_only + neither)
    ) / n**2
    kappa = (agreement - chance) / (1 - chance)
    if digits is not None:
        agreement, kappa = round(agreement, digits), round(kappa, digits)
    return {
        "judged": int(verdicts.sum()),
        "both": both,
        "ours_only": ours_only,
        "his_only": his_only,
        "neither": neither,
        "agreement": agreement,
        "kappa": kappa,
    }


def test_agreement_matches_a_hand_count():
    verdicts = np.array([True, True, False, False])
    labels = np.array([True, False, True, False])
    assert _agreement(verdicts, labels) == {
        "judged": 2,
        "both": 1,
        "ours_only": 1,
        "his_only": 1,
        "neither": 1,
        "agreement": 0.5,
        "kappa": 0.0,
    }


def test_preset_notes_point_to_the_pinned_agreement():
    """The presets' notes name the dataset that pins the agreement, not its numbers."""
    from neurospatial.replay.methods import PFEIFFER_FOSTER_2013, PFEIFFER_FOSTER_2015

    presets = pfeiffer_2013_records.JUDGING_CHECK["presets"]
    for method in (PFEIFFER_FOSTER_2013, PFEIFFER_FOSTER_2015):
        row = presets[method.name]
        notes = " ".join(method.notes)
        assert "pfeiffer_2013 dataset" in notes
        assert f"{row['agreement']:.1%}" not in notes
        assert "tests/datasets" not in notes


@pytest.fixture(scope="module")
def detected():
    """ripple_detection's pfeiffer_2013 on the session's spikes at 1 kHz (about 12 GB)."""
    pytest.importorskip("ripple_detection.literature_methods")
    from ripple_detection.literature_methods import Recording as Signals
    from ripple_detection.literature_methods import run_method

    from neurospatial_reproductions._ripple import _speed_on_grid, spike_counts

    rec = load("pfeiffer_2013")
    rate = 1000.0
    start, stop = rec.epochs["session"][0]
    grid = start + np.arange(int(np.floor((stop - start) * rate)) + 1) / rate
    pyramidal = (rec.units["label"] == "excitatory").to_numpy()
    speed = _speed_on_grid(rec, grid)
    signals = Signals.from_arrays(
        grid,
        rate,
        multiunit=spike_counts(rec.spike_times, grid, sampling_rate=rate),
        speed=speed,
        pyramidal=pyramidal,
    )
    found = run_method("pfeiffer_2013", signals)
    del signals
    return rec, grid, speed, found[["start_time", "end_time"]].to_numpy()


@pytest.mark.realdata
def test_population_detector_against_his_windows(detected):
    """Both ways, as DETECTION_CHECK records; the LFP detectors cannot run."""
    rec, _, _, ours = detected
    record = pfeiffer_2013_records.DETECTION_CHECK
    his = rec.events["ripples"]
    significant = rec.params["significant"]
    assert len(ours) == record["detected"]
    assert (int(meets(his, ours).sum()), len(his)) == record["his_overlapped"]
    assert (int(meets(ours, his).sum()), len(ours)) == record["ours_overlapped"]
    assert (
        int(meets(his[significant], ours).sum()),
        int(significant.sum()),
    ) == record["significant_overlapped"]
    assert rec.lfp is None
    assert set(record["not_run"]) == {"pfeiffer_2013_ripples", "pfeiffer_2015"}


@pytest.mark.realdata
def test_his_missed_windows_are_not_population_bursts(detected):
    """The cause DETECTION_CHECK names, recomputed from the spikes independently."""
    from scipy.ndimage import gaussian_filter1d

    rec, grid, speed, ours = detected
    record = pfeiffer_2013_records.DETECTION_CHECK
    excitatory = [
        train
        for train, label in zip(rec.spike_times, rec.units["label"], strict=True)
        if label == "excitatory"
    ]
    spikes = np.concatenate(excitatory)
    histogram = np.histogram(spikes, np.append(grid, grid[-1] + 1e-3))[0]
    smoothed = gaussian_filter1d(histogram.astype(np.float64), 10.0)
    stopped = speed < pfeiffer_2013.MIN_SPEED
    z = (smoothed - smoothed[stopped].mean()) / smoothed[stopped].std()
    missed = rec.events["ripples"][~meets(rec.events["ripples"], ours)]
    peaks, fastest = [], []
    for start, stop in missed:
        first, last = np.searchsorted(grid, [start, stop])
        peaks.append(z[first : max(last, first + 1)].max())
        fastest.append(np.nanmax(speed[first : max(last, first + 1)]))
    assert int(np.sum(np.array(peaks) <= 3.0)) == record["missed_below_3_sd"]
    assert (
        int(np.sum(np.array(fastest) >= pfeiffer_2013.MIN_SPEED))
        == record["missed_reaching_5_cm_s"]
    )


def _decode_and_judge(rec, trains, rates, *, prior=None, presets=None):
    """Decode each of the 322 windows with ``rates``; judge it by each preset.

    Returns the verdicts by preset name and, per window, each row's MAP bin
    and its posterior mass.
    """
    from neurospatial.decoding import decode_position
    from neurospatial.replay import detect_replay
    from neurospatial.replay.methods import PFEIFFER_FOSTER_2013, PFEIFFER_FOSTER_2015

    from neurospatial_reproductions._ripple import event_rows

    params = rec.params
    if presets is None:
        presets = (PFEIFFER_FOSTER_2013, PFEIFFER_FOSTER_2015)
    verdicts = {method.name: [] for method in presets}
    maps = []
    for start, stop in rec.events["ripples"]:
        counts, centres = event_rows(
            trains,
            float(start),
            float(stop),
            time_bin=params["event_time_bin"],
            step=params["event_time_step"],
        )
        decoded = decode_position(
            rec.env,
            counts,
            rates,
            dt=params["event_time_bin"],
            times=centres,
            prior=prior,
        )
        for method in presets:
            verdicts[method.name].append(
                detect_replay(rec.env, decoded.posterior, centres, replay_method=method)
            )
        posterior = np.asarray(decoded.posterior)
        maps.append((posterior.argmax(axis=1), posterior.max(axis=1)))
    return verdicts, maps


#: nelpy 0.1.2's TuningCurve2D floors its rate map at minbgrate, default 0.01 Hz
#: ("background firing rate"), when it is built and before ``.smooth``
#: (nelpy/auxiliary/_tuningcurve.py at tag 0.1.2, lines 112-113 and 150).
NELPY_MIN_RATE = 0.01


def _unsmoothed_rate(unsmoothed, floor=NELPY_MIN_RATE):
    """Spike counts over occupancy, (n_units, n_bins), as nelpy builds it.

    Unvisited bins are NaN in ``unsmoothed``; nelpy divides by 1 where the
    occupancy is 0 (Krause's code: nan_to_num), so they are 0, and then every
    bin below ``floor`` Hz is raised to it.
    """
    rate = np.nan_to_num(np.asarray(unsmoothed.firing_rates))
    return np.maximum(rate, floor)


def _gaussian_smoothed_rate(rec, rate):
    """``rate`` (n_units, n_bins) smoothed with the 4 cm Gaussian.

    ``Environment.compute_gaussian_kernel``'s weights, each bin's renormalized
    to sum to 1 over the arena's bins: no rate is taken from beyond the walls.
    """
    weights = rec.env.compute_gaussian_kernel(bandwidth=rec.params["bandwidth"])
    return (rate @ weights.T) / weights.sum(axis=1)


@pytest.fixture(scope="module")
def judged():
    """Each of the 322 windows decoded once and judged by both presets (about 1 min).

    The place fields JUDGING_CHECK records, as in code by Pfeiffer's
    collaborators on his data (Maboudi et al. 2018 through nelpy; Krause &
    Drugowitsch 2022): spike counts divided by occupancy, unvisited bins 0,
    every bin floored at nelpy's 0.01 Hz, then the rate smoothed with a 4 cm
    Gaussian, and all bins decoded. The papers' rule then keeps the
    excitatory units whose field peaks above 1 Hz.
    """
    from neurospatial import compute_spatial_rates

    rec = load("pfeiffer_2013")
    params = rec.params
    trains = [
        train
        for train, label in zip(rec.spike_times, rec.units["label"], strict=True)
        if label == "excitatory"
    ]
    unsmoothed = compute_spatial_rates(
        rec.env,
        trains,
        rec.times,
        rec.positions,
        method="binned",
        bandwidth=None,
        min_speed=params["min_speed"],
    )
    rates = _gaussian_smoothed_rate(rec, _unsmoothed_rate(unsmoothed))
    placed = rates.max(axis=1) > pfeiffer_2013.MIN_PEAK_RATE
    kept = [train for train, keep in zip(trains, placed, strict=True) if keep]
    verdicts, maps = _decode_and_judge(rec, kept, rates[placed])
    return rec, trains, placed, unsmoothed, rates[placed], verdicts, maps


@pytest.mark.realdata
def test_presets_against_his_labels(judged):
    """The confusion tables JUDGING_CHECK records, for both presets."""
    rec, trains, _, unsmoothed, rates, verdicts, _ = judged
    record = pfeiffer_2013_records.JUDGING_CHECK
    labels = rec.params["significant"]
    assert (len(rates), len(trains)) == record["n_units"]
    # Every bin is decoded, the 3,679 the rat never visited above 5 cm/s too.
    assert np.all(np.isfinite(rates))
    visited = int(np.sum(np.asarray(unsmoothed.occupancy) > 0))
    assert (visited, rec.env.n_bins) == record["visited_bins"]
    for name, results in verdicts.items():
        is_replay = np.array([result.is_replay for result in results])
        assert _agreement(is_replay, labels) == record["presets"][name], name


@pytest.mark.realdata
def test_worked_result_criterion(judged):
    """Fixed before any window was decoded: 80% agreement and kappa >= 0.6.

    Met with the recorded place fields, a reading chosen after three others
    had been seen; the run fixed beforehand was not (``test_kernel_sensitivity``
    pins every reading), so the status stays "not possible yet".
    """
    rec, _, _, _, _, verdicts, _ = judged
    labels = rec.params["significant"]
    is_replay = np.array([r.is_replay for r in verdicts["pfeiffer_foster_2015"]])
    measured = _agreement(is_replay, labels)
    exact = _agreement(is_replay, labels, digits=None)
    assert (exact["agreement"] >= 0.8 and exact["kappa"] >= 0.6) is True
    assert f"kappa {exact['kappa']:.4f}" in pfeiffer_2013_records.WORKED_RESULT["why"]
    record = pfeiffer_2013_records.WORKED_RESULT
    assert record["status"] == "not possible yet"
    assert record["attempted"]["value"] == measured["agreement"]
    criterion = record["attempted"]["criterion"]
    sensitivity = pfeiffer_2013_records.JUDGING_CHECK["kernel_sensitivity_2015"]
    readings = (
        sensitivity["binned"],
        sensitivity["gaussian_kde"],
        sensitivity["rate_gaussian_all_bins_no_floor"],
        measured,
    )
    for row in readings:
        assert f"{row['agreement']:.1%}, kappa {row['kappa']}" in criterion


@pytest.mark.realdata
def test_his_labels_we_reject_decode_to_short_paths(judged):
    """What JUDGING_CHECK finds: those paths are short by the mean and by the MAP."""
    rec, _, _, _, _, verdicts, maps = judged
    record = pfeiffer_2013_records.JUDGING_CHECK["his_only_2015"]
    labels = rec.params["significant"]
    centers = rec.env.bin_centers
    short_distance, short_length, map_distance, mean_distance = 0, 0, [], []
    peak_his_only, peak_both = [], []
    for result, (map_bins, mass), labelled in zip(
        verdicts["pfeiffer_foster_2015"], maps, labels, strict=True
    ):
        if labelled:
            (peak_both if result.is_replay else peak_his_only).append(np.median(mass))
        if not labelled or result.is_replay:
            continue
        if result.segment is None:  # no time bin starts a segment
            short_length += 1
            continue
        segments = result.segments
        bins = int(segments.time_bin_counts[result.segment])
        short_length += bins < 11
        short_distance += bins >= 11
        first, stop = segments.segments[result.segment]  # rows [first, stop)
        ends = centers[map_bins[[first, stop - 1]]]
        map_distance.append(float(np.linalg.norm(ends[1] - ends[0])))
        mean_distance.append(float(segments.start_to_end_distances[result.segment]))
    measured = {
        "short_of_80_cm": short_distance,
        "short_of_11_bins": short_length,
        "mean_distance_median": round(float(np.median(mean_distance)), 1),
        "map_distance_median": round(float(np.median(map_distance)), 1),
        "map_reaching_80_cm": int(np.sum(np.array(map_distance) >= 80.0)),
        "peak_posterior_median": round(float(np.median(peak_his_only)), 3),
        "peak_posterior_median_both": round(float(np.median(peak_both)), 3),
    }
    assert measured == record


def _grid_smoothed(rec, values, *, mode):
    """``values`` (..., n_bins) smoothed on the arena's 2 cm lattice by scipy.

    ``gaussian_filter`` with its default truncation at 4 SD; lattice cells
    outside the arena hold 0, and ``mode`` sets what lies beyond the lattice.
    The sampled, truncated kernel a MATLAB or SciPy user would write.
    """
    from scipy.ndimage import gaussian_filter

    params = rec.params
    centers = rec.env.bin_centers
    position = (centers - centers.min(axis=0)) / params["bin_size"]
    index = np.round(position).astype(int)
    # The arena's bins are cells of one axis-aligned lattice.
    np.testing.assert_allclose(position, index, atol=1e-9)
    assert len(np.unique(index, axis=0)) == rec.env.n_bins
    grid = np.zeros((*values.shape[:-1], *(index.max(axis=0) + 1)))
    grid[..., index[:, 0], index[:, 1]] = values
    sigma = params["bandwidth"] / params["bin_size"]
    lead = (0.0,) * (values.ndim - 1)
    return gaussian_filter(grid, (*lead, sigma, sigma), mode=mode)[
        ..., index[:, 0], index[:, 1]
    ]


@pytest.mark.realdata
def test_kernel_sensitivity(judged):
    """PFEIFFER_FOSTER_2015 against his labels with eleven readings of the place fields.

    All use 5 cm/s and 4 cm, and the units whose field peaks above 1 Hz: all
    203 excitatory units in ``binned`` and the counts-and-occupancy rows, 202
    in the ``rate_`` rows. Rate smoothed after dividing: ``binned`` (the run
    fixed beforehand: the package's diffusion kernel, averaged over visited
    bins), ``rate_gaussian`` (the recorded fields, from the ``judged``
    fixture; ``_no_floor`` without nelpy's 0.01 Hz floor) and
    ``rate_truncated_gaussian`` (scipy's ``gaussian_filter`` with its
    defaults, the call in Pfeiffer's collaborators' code). Counts
    and occupancy smoothed apart, then divided: ``gaussian_kde``,
    ``diffusion_kde`` and scipy's ``truncated_gaussian``. ``_all_bins`` rows
    decode the unvisited bins too; the others leave them out of the prior.
    Also pins both presets under ``gaussian_kde`` and without the floor
    (recorded earlier) and the kappa differences the docs give.
    """
    from neurospatial import compute_spatial_rates
    from neurospatial.replay.methods import PFEIFFER_FOSTER_2015

    rec, trains, placed, unsmoothed, rates, verdicts, _ = judged
    kept = [train for train, keep in zip(trains, placed, strict=True) if keep]
    params = rec.params
    labels = params["significant"]
    record = pfeiffer_2013_records.JUDGING_CHECK

    def place_fields(method, bandwidth):
        fields = compute_spatial_rates(
            rec.env,
            trains,
            rec.times,
            rec.positions,
            method=method,
            bandwidth=bandwidth,
            min_speed=params["min_speed"],
        )
        # Every unit peaks above 1 Hz in these fields: the papers' rule keeps all.
        peaks = np.nanmax(np.asarray(fields.firing_rates), axis=1)
        assert np.all(peaks > pfeiffer_2013.MIN_PEAK_RATE)
        return fields

    def tables(found):
        return {
            name: _agreement(np.array([r.is_replay for r in results]), labels)
            for name, results in found.items()
        }

    def judged_2015(rates, prior=None, units=trains):
        found, _ = _decode_and_judge(
            rec, units, rates, prior=prior, presets=(PFEIFFER_FOSTER_2015,)
        )
        return np.array([r.is_replay for r in found[PFEIFFER_FOSTER_2015.name]])

    occupancy = np.asarray(unsmoothed.occupancy)
    unfloored = _unsmoothed_rate(unsmoothed, floor=0.0)
    rate = _unsmoothed_rate(unsmoothed)
    spikes = unfloored * occupancy
    np.testing.assert_allclose(spikes, np.round(spikes), atol=1e-9)
    truncated = _grid_smoothed(rec, spikes, mode="constant") / _grid_smoothed(
        rec, occupancy, mode="constant"
    )
    assert np.all(np.isfinite(truncated))
    assert np.all(truncated.max(axis=1) > pfeiffer_2013.MIN_PEAK_RATE)
    # The rate rows decode the units the recorded fields keep.
    rate_truncated = _grid_smoothed(rec, rate[placed], mode="reflect")
    assert np.all(rate_truncated.max(axis=1) > pfeiffer_2013.MIN_PEAK_RATE)
    visited = occupancy > 0
    # Unvisited bins out of the prior, as the rate results' support is.
    out = visited * rec.env.bin_sizes
    gaussian_kde = tables(
        _decode_and_judge(
            rec, trains, place_fields("gaussian_kde", params["bandwidth"])
        )[0]
    )
    assert gaussian_kde == record["presets_gaussian_kde"]
    no_floor = _gaussian_smoothed_rate(rec, unfloored[placed])
    # Without the floor, the papers' 1 Hz rule keeps the same units.
    assert np.all(
        (
            _gaussian_smoothed_rate(rec, unfloored).max(axis=1)
            > pfeiffer_2013.MIN_PEAK_RATE
        )
        == placed
    )
    no_floor_presets = tables(_decode_and_judge(rec, kept, no_floor)[0])
    assert no_floor_presets == record["presets_no_floor"]
    measured = {
        "binned": _agreement(
            judged_2015(place_fields("binned", params["bandwidth"])), labels
        ),
        "rate_gaussian": _agreement(
            judged_2015(np.where(visited, rates, 0.0), out, units=kept), labels
        ),
        "rate_gaussian_all_bins": tables(verdicts)[PFEIFFER_FOSTER_2015.name],
        "rate_gaussian_no_floor": _agreement(
            judged_2015(np.where(visited, no_floor, 0.0), out, units=kept), labels
        ),
        "rate_gaussian_all_bins_no_floor": no_floor_presets[PFEIFFER_FOSTER_2015.name],
        "rate_truncated_gaussian": _agreement(
            judged_2015(np.where(visited, rate_truncated, 0.0), out, units=kept),
            labels,
        ),
        "rate_truncated_gaussian_all_bins": _agreement(
            judged_2015(rate_truncated, units=kept), labels
        ),
        "gaussian_kde": gaussian_kde[PFEIFFER_FOSTER_2015.name],
        "diffusion_kde": _agreement(
            judged_2015(place_fields("diffusion_kde", params["bandwidth"])), labels
        ),
        "truncated_gaussian": _agreement(
            judged_2015(np.where(visited, truncated, 0.0), out), labels
        ),
        "truncated_gaussian_all_bins": _agreement(judged_2015(truncated), labels),
    }
    assert measured == record["kernel_sensitivity_2015"]

    def kappa(name):
        return measured[name]["kappa"]

    effects = {
        # The same kernel and unvisited bins, no floor, the order of smoothing
        # changed.
        "order_gaussian": kappa("gaussian_kde") - kappa("rate_gaussian_no_floor"),
        "order_diffusion": kappa("diffusion_kde") - kappa("binned"),
        # The same rate fields, the unvisited bins decoded too.
        "unvisited_decoded_gaussian": (
            kappa("rate_gaussian_all_bins") - kappa("rate_gaussian")
        ),
        "unvisited_decoded_truncated_gaussian": (
            kappa("rate_truncated_gaussian_all_bins") - kappa("rate_truncated_gaussian")
        ),
        "unvisited_decoded_gaussian_no_floor": (
            kappa("rate_gaussian_all_bins_no_floor") - kappa("rate_gaussian_no_floor")
        ),
        # The same rate fields and units, nelpy's 0.01 Hz floor added.
        "floor_gaussian_all_bins": (
            kappa("rate_gaussian_all_bins") - kappa("rate_gaussian_all_bins_no_floor")
        ),
        "floor_gaussian": kappa("rate_gaussian") - kappa("rate_gaussian_no_floor"),
    }
    assert {k: round(v, 3) for k, v in effects.items()} == record["kappa_effects_2015"]
