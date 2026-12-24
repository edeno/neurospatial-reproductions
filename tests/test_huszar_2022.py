"""The ``huszar_2022`` dataset's reproduction, recomputed from its recordings."""

from __future__ import annotations

import numpy as np
import pytest
from neurospatial import compute_spatial_rates
from neurospatial.datasets import load

from neurospatial_reproductions import huszar_2022 as huszar_2022_records

# Real sessions -------------------------------------------------------------

NWB_DEVICE_DEPRECATION = pytest.mark.filterwarnings(
    "ignore:The 'manufacturer' field is deprecated:DeprecationWarning"
)

#: The dandiset's session with the fewest units: few enough for the
#: full-resolution call, whose float64 counts take 5.4 GB here.
SMALL_SESSION = "sub-e14-2m3_ses-e14-2m3-201017"


def _nrem_trigger_events(rec, peaks, *, eligible=None, code_bound=False):
    """``yang_2024``, its counts pooled so a session of 300 units fits in memory.

    ``ripple_detection`` keeps one float64 per sample per unit and copies the
    selection: 190 GB for 376 units over 7 hours at 1 kHz, twice that in the copy. Every step here is
    that method's, on one pooled column, except the five-cell rule, which counts
    units from their spike times. ``test_pooled_detection_is_yang_2024`` shows
    the two give the same events.

    Parameters
    ----------
    rec : Recording
    peaks : ndarray, shape (n_ripples,)
    eligible : ndarray, shape (n, 2), optional
    code_bound : bool, default False
        End events where ``find_HSE`` does, at the rate where the trace z-scored
        over all bins equals the mean raw count per bin, not at the NREM mean.

    Returns
    -------
    ndarray, shape (n_events, 2)
    """
    import ripple_detection as rd
    from ripple_detection import literature_methods as lm

    from neurospatial_reproductions._ripple import spike_counts

    grid = _one_ms_grid(rec)
    pooled = spike_counts(
        [np.sort(np.concatenate(rec.spike_times))], grid, sampling_rate=1000.0
    ).astype(np.float64)
    recording = lm.Recording.from_arrays(
        grid, 1000.0, multiunit=pooled, sleep_intervals=rec.epochs["nrem"]
    )
    trace = lm.population_trace(recording, bin_width=0.001, smoothing_sigma=0.015)
    mask = recording.intervals_to_mask(rec.epochs["nrem"])
    nrem = mask[rd.core.nearest_sample_index(grid, trace.time)]
    bound = 0.0
    if code_bound:
        data = np.asarray(trace.data).ravel()
        at_rate = np.nanmean(data) + pooled.mean() * np.nanstd(data, ddof=1)
        bound = (at_rate - np.nanmean(data[nrem])) / np.nanstd(data[nrem], ddof=1)
    found = trace.detect(
        threshold=3.0,
        bound_threshold=bound,
        normalization_mask=nrem,
        minimum_duration=0.0,
        minimum_event_duration=0.05,
        maximum_duration=0.5,
        speed_threshold=np.inf,
    )
    events = found[["start_time", "end_time"]].to_numpy()
    # A count belongs to its own millisecond, so the last sample's holds to its end.
    stops = events[:, 1] + 0.001
    active = sum(
        (np.searchsorted(train, stops) > np.searchsorted(train, events[:, 0])).astype(
            int
        )
        for train in rec.spike_times
    )
    events = rd.require_times_inside(events[active >= 5], peaks)
    return events if eligible is None else rd.require_inside(events, eligible)


def _one_ms_grid(rec):
    """A 1 kHz time grid from 0 s past the session's last spike, shape (n_time,)."""
    last = max(float(train[-1]) for train in rec.spike_times if train.size)
    return np.arange(int(np.ceil(last * 1000.0)) + 2) / 1000.0


def _awake_on_maze(rec):
    """The rows of ``epochs['maze']`` cut to the file's Awake rows, sorted, disjoint."""
    maze, awake = rec.epochs["maze"], rec.epochs["awake"]
    starts = np.maximum(maze[:, 0, None], awake[:, 0])
    stops = np.minimum(maze[:, 1, None], awake[:, 1])
    rows = np.column_stack([starts[stops > starts], stops[stops > starts]])
    return rows[np.argsort(rows[:, 0])]


def _overlapped(rows, others):
    """Whether each of ``rows`` touches one of the sorted, disjoint ``others``."""
    left = np.searchsorted(others[:, 0], rows[:, 1], side="right") - 1
    return (left >= 0) & (others[np.clip(left, 0, None), 1] >= rows[:, 0])


@pytest.mark.realdata
@NWB_DEVICE_DEPRECATION
def test_pooled_detection_is_yang_2024():
    """The pooled route finds the same events as ``run_method``, event by event.

    ``ripple_recording`` puts counts on the LFP's grid and this session has no
    LFP; ``yang_2024`` reads none, so the counts go on its own 1 ms grid with
    the adapter's ``spike_counts``.
    """
    pytest.importorskip("ripple_detection.literature_methods")
    from ripple_detection.literature_methods import Recording, run_method

    from neurospatial_reproductions._ripple import spike_counts

    rec = load("huszar_2022", SMALL_SESSION)
    eligible = _awake_on_maze(rec)
    peaks = rec.events["ripple_peaks"]
    grid = _one_ms_grid(rec)
    recording = Recording.from_arrays(
        grid,
        1000.0,
        multiunit=spike_counts(rec.spike_times, grid, sampling_rate=1000.0),
        pyramidal=np.ones(len(rec.spike_times), dtype=bool),
        sleep_intervals=rec.epochs["nrem"],
        external_ripples=np.column_stack(
            [rec.events["ripples"], rec.events["ripple_peaks"]]
        ),
    )
    expected = run_method("yang_2024", recording, behavior_intervals=eligible)
    pooled = _nrem_trigger_events(rec, peaks, eligible=eligible)
    assert len(expected) > 0
    np.testing.assert_allclose(
        pooled, expected[["start_time", "end_time"]].to_numpy(), atol=1e-9
    )


@pytest.fixture(scope="module")
def yang_events():
    """Yang et al.'s retained events on the session both archives hold, as rows.

    From the paper's GitHub repository, whose analysis file holds the 20 ms bins
    of the ripple events by event id (MATLAB 7.3, HDF5, no pickle). Each row runs
    from the first bin's timestamp to the end of the last bin, one bin wide
    either way, since the file does not say what a timestamp marks.

    Returns
    -------
    rows : ndarray, shape (n_events, 2)
    ids : ndarray, shape (n_events,)
    """
    h5py = pytest.importorskip("h5py")
    from neurospatial.datasets._fetch import fetch

    path = fetch(
        huszar_2022_records.YANG_VALIDATION["url"],
        huszar_2022_records.YANG_VALIDATION["file"],
        sha256=huszar_2022_records.YANG_VALIDATION["sha256"],
        subdir="huszar_2022/yang_2024",
    )
    with h5py.File(path, "r") as file:
        times = np.asarray(file["timestamps"]).ravel()
        labels = np.asarray(file["ripple_ind"]).ravel().astype(np.int64)
    ids = np.unique(labels[labels > 0])
    first = np.searchsorted(np.sort(labels), ids)
    order = np.argsort(labels, kind="stable")
    last = np.searchsorted(np.sort(labels), ids, side="right") - 1
    rows = np.column_stack([times[order[first]] - 0.01, times[order[last]] + 0.03])
    return rows, ids


@pytest.fixture(scope="module")
def validation_session():
    return load("huszar_2022", huszar_2022_records.YANG_VALIDATION["session"])


@pytest.fixture(scope="module")
def our_events(validation_session):
    return _nrem_trigger_events(
        validation_session, validation_session.events["ripple_peaks"]
    )


@pytest.mark.realdata
@NWB_DEVICE_DEPRECATION
def test_yang_analysis_file_is_on_this_clock_with_these_units(validation_session):
    """Its matrix has one column per unit of the file, in the file's order."""
    h5py = pytest.importorskip("h5py")
    from neurospatial.datasets._fetch import fetch

    path = fetch(
        huszar_2022_records.YANG_VALIDATION["url"],
        huszar_2022_records.YANG_VALIDATION["file"],
        sha256=huszar_2022_records.YANG_VALIDATION["sha256"],
        subdir="huszar_2022/yang_2024",
    )
    with h5py.File(path, "r") as file:
        matrix = np.asarray(file["data_noZ"], dtype=np.float64)  # (n_units, n_bins)
        times = np.asarray(file["timestamps"]).ravel()
        labels = np.asarray(file["ripple_ind"]).ravel()
    bins = labels > 0
    assert matrix.shape[0] == validation_session.n_units
    theirs = matrix[:, bins].sum(axis=1)
    ours = np.array(
        [
            np.sum(
                np.searchsorted(train, times[bins] + 0.03)
                - np.searchsorted(train, times[bins] - 0.01)
            )
            for train in validation_session.spike_times
        ],
        dtype=np.float64,
    )
    assert np.corrcoef(theirs, ours)[0, 1] > 0.999


@pytest.mark.realdata
@NWB_DEVICE_DEPRECATION
def test_agreement_with_yang_event_by_event(yang_events, our_events):
    """The measured agreement, pinned: a change that moves it fails here."""
    record = huszar_2022_records.YANG_VALIDATION
    rows, _ = yang_events
    assert len(rows) == record["n_theirs"]
    assert len(our_events) == record["n_ours"]
    theirs_found = _overlapped(rows, our_events).mean()
    ours_found = _overlapped(our_events, rows).mean()
    assert round(float(theirs_found), 3) == record["share_of_theirs_we_overlap"]
    assert round(float(ours_found), 3) == record["share_of_ours_they_overlap"]


@pytest.mark.realdata
@NWB_DEVICE_DEPRECATION
def test_the_gap_in_our_share_is_the_bound_and_the_four_bin_selection(
    yang_events, validation_session
):
    """Why only half of ours are theirs: their events end sooner, and short ones go.

    ``find_HSE`` ends an event at the raw rate where the z-score over all bins
    equals the mean count per bin, a units slip, and the file holds no event under
    four 20 ms bins. Our trigger with that bound and that selection closes the gap.
    """
    record = huszar_2022_records.YANG_VALIDATION
    rows, ids = yang_events
    assert ids.max() == record["largest_id"]
    assert len(ids) / ids.max() < 0.5
    events = _nrem_trigger_events(
        validation_session,
        validation_session.events["ripple_peaks"],
        code_bound=True,
    )
    long_enough = events[(events[:, 1] - events[:, 0]) + 0.001 >= 0.08 - 1e-9]
    pinned = record["under_the_code_bound"]
    assert len(events) == pinned["n_ours"]
    assert len(long_enough) == pinned["n_ours_four_bins"]
    assert (
        round(float(_overlapped(rows, long_enough).mean()), 3)
        == pinned["share_of_theirs_we_overlap"]
    )
    assert (
        round(float(_overlapped(long_enough, rows).mean()), 3)
        == pinned["share_of_ours_they_overlap"]
    )


def _find_hse(spikes, *, bin_width=0.001):
    """The rule of neurocode's ``find_HSE``, written from reading it.

    A 1 ms histogram, smoothed by its 150 sample Gaussian of SD 15 samples, is
    z-scored over all bins. An event starts at a rise past z = 3, and runs between
    the nearest bins on either side where z is below ``spkmean``, the histogram's
    mean count per bin. That is a count compared with a z-score, as the code does.

    Parameters
    ----------
    spikes : ndarray, shape (n_spikes,)
        Sorted spike times, seconds.

    Returns
    -------
    ndarray, shape (n_events, 2)
        Each event's start and end, seconds.
    """
    from scipy.signal import oaconvolve

    edges = np.arange(-bin_width / 2, spikes[-1] + 1.5 * bin_width, bin_width)
    counts = np.histogram(spikes, edges)[0].astype(np.float64)
    offsets = np.arange(150) - 74.5
    kernel = np.exp(-(offsets**2) / (2 * 15.0**2))
    smoothed = oaconvolve(counts, kernel / kernel.sum(), "same")
    z = (smoothed - smoothed.mean()) / smoothed.std(ddof=1)
    rises = np.flatnonzero(np.diff((z > 3.0).astype(np.int8)) == 1) + 1
    below = np.flatnonzero(z < counts.mean())
    bounds, last_stop = [], -1
    for rise in rises:
        left = np.searchsorted(below, rise, side="right") - 1
        start = below[left] if left >= 0 else 0
        if start > last_stop:
            right = np.searchsorted(below, rise)
            last_stop = below[right] if right < below.size else counts.size - 1
            bounds.append((start, last_stop))
    return np.array(bounds) * bin_width


@pytest.fixture(scope="module")
def stored_list():
    """The repository's ``e13_26m1_210913`` list, its spike times and cell types."""
    from neurospatial.datasets._fetch import fetch
    from scipy.io import loadmat

    record = huszar_2022_records.YANG_VALIDATION["e13_26m1_210913"]
    path = {
        kind: fetch(
            f"{record['url']}/{name}",
            name,
            sha256=sha256,
            subdir="huszar_2022/yang_2024",
        )
        for kind, (name, sha256) in record["files"].items()
    }
    options = {"squeeze_me": True, "struct_as_record": False, "mat_dtype": True}
    events = loadmat(path["events"], **options)["ripple_HSE"].timestamps
    trains = [
        np.atleast_1d(np.asarray(train, dtype=np.float64)).ravel()
        for train in loadmat(path["spikes"], **options)["spike_time"]
    ]
    types = loadmat(path["cell_types"], squeeze_me=True)["cell_type"]
    pyramidal = np.array([kind == "Pyramidal Cell" for kind in types])
    return events, trains, pyramidal


def _share_reproduced(events, trains):
    """The share of ``events`` whose start and end the rule finds within 1.5 ms."""
    found = _find_hse(np.sort(np.concatenate(trains)))
    index = np.searchsorted(found[:, 0], events[:, 0] - 0.0015)
    index = np.clip(index, 0, found.shape[0] - 1)
    return float(np.mean(np.all(np.abs(found[index] - events) <= 0.0015, axis=1)))


@pytest.mark.realdata
def test_authors_list_was_made_from_every_unit(stored_list):
    """The Methods say pyramidal cells; the stored list comes from all 482 units."""
    events, trains, pyramidal = stored_list
    record = huszar_2022_records.YANG_VALIDATION["e13_26m1_210913"]
    assert (len(events), len(trains), int(pyramidal.sum())) == (
        record["n_events"],
        record["n_units"],
        record["n_pyramidal"],
    )
    every_unit = _share_reproduced(events, trains)
    pyramidal_only = _share_reproduced(
        events, [train for train, keep in zip(trains, pyramidal, strict=True) if keep]
    )
    assert round(every_unit, 3) == record["reproduced_from_every_unit"]
    assert round(pyramidal_only, 3) == record["reproduced_from_pyramidal_cells"]


@pytest.fixture(scope="module")
def replay_analysis():
    """The session, its candidates, the units with a field and their rate maps."""
    pytest.importorskip("ripple_detection.literature_methods")
    from neurospatial.encoding import has_place_field

    record = huszar_2022_records.REPLAY_ANALYSIS
    rec = load("huszar_2022", record["session"])
    params = rec.params
    windows = _nrem_trigger_events(
        rec, rec.events["ripple_peaks"], eligible=_awake_on_maze(rec)
    )
    trains = [
        train
        for train in rec.spike_times
        if has_place_field(
            rec.env,
            train,
            rec.times,
            rec.positions,
            epochs=params["analysis_epochs"],
            min_speed=params["min_speed"],
            warn_on_drop=False,
        )
    ]
    rates = compute_spatial_rates(
        rec.env,
        trains,
        rec.times,
        rec.positions,
        epochs=params["analysis_epochs"],
        min_speed=params["min_speed"],
    )
    return rec, windows, trains, rates


def _n_judged(rec, trains, windows, rates):
    """How many windows ``PFEIFFER_FOSTER_2013`` judges trajectories."""
    from neurospatial.decoding import decode_position
    from neurospatial.replay import detect_replay
    from neurospatial.replay.methods import PFEIFFER_FOSTER_2013

    from neurospatial_reproductions._ripple import event_rows

    time_bin = PFEIFFER_FOSTER_2013.decoding["time_bin"]
    n_judged = 0
    for start, stop in windows:
        # A count belongs to its own millisecond, as in _nrem_trigger_events.
        counts, centres = event_rows(
            trains,
            float(start),
            float(stop) + 0.001,
            time_bin=time_bin,
            step=PFEIFFER_FOSTER_2013.decoding["time_step"],
        )
        decoded = decode_position(rec.env, counts, rates, dt=time_bin, times=centres)
        verdict = detect_replay(
            rec.env, decoded.posterior, centres, replay_method=PFEIFFER_FOSTER_2013
        )
        n_judged += bool(verdict.is_replay)
    return n_judged


def _shifted(trains, span, draw, *, common):
    """Spikes circularly shifted over ``span`` by at least 10 s: the fixed nulls."""
    start, stop = span
    length = stop - start
    rng = np.random.default_rng(np.random.SeedSequence(2022, spawn_key=(draw, common)))
    shared = rng.uniform(10.0, length - 10.0)
    return [
        np.sort(
            np.mod(
                train
                - start
                + (shared if common else rng.uniform(10.0, length - 10.0)),
                length,
            )
            + start
        )
        for train in trains
    ]


@pytest.mark.realdata
@NWB_DEVICE_DEPRECATION
def test_awake_candidates_are_judged_trajectories_above_shifted_spikes(replay_analysis):
    """Level B, our analysis: fixed before any event was decoded, and met."""
    rec, windows, trains, rates = replay_analysis
    record = huszar_2022_records.REPLAY_ANALYSIS
    assert len(windows) == record["n_events"]
    assert len(trains) == record["n_units"]
    observed = _n_judged(rec, trains, windows, rates)
    assert observed == record["n_judged"]
    span = (
        float(rec.params["analysis_epochs"][0, 0]),
        float(rec.params["analysis_epochs"][-1, 1]),
    )
    own = [
        _n_judged(rec, _shifted(trains, span, draw, common=False), windows, rates)
        for draw in range(20)
    ]
    shared = [
        _n_judged(rec, _shifted(trains, span, draw, common=True), windows, rates)
        for draw in range(20)
    ]
    assert tuple(own) == record["null_own_offsets"]
    assert tuple(shared) == record["null_common_offset"]
    assert observed > np.quantile(own, 0.95)
    assert observed > np.quantile(shared, 0.95)
    assert huszar_2022_records.WORKED_RESULT["ours"] == round(
        observed / len(windows), 3
    )


@pytest.mark.realdata
@NWB_DEVICE_DEPRECATION
def test_held_out_laps_decode_to_the_animal(replay_analysis):
    """The diagnostic fixed with the property: the maps can show a trajectory."""
    from neurospatial.behavior import compute_speed
    from neurospatial.decoding import bin_spikes_in_time, decode_position
    from neurospatial.ops.distance import pairwise_distances

    rec, _, trains, _ = replay_analysis
    params = rec.params
    record = huszar_2022_records.REPLAY_ANALYSIS["held_out_laps"]
    rates = compute_spatial_rates(
        rec.env,
        trains,
        rec.times,
        rec.positions,
        epochs=params["train_epochs"],
        min_speed=params["min_speed"],
    )
    decoded_bins, true_bins = [], []
    speed = compute_speed(rec.times, rec.positions)
    for start, stop in params["test_epochs"]:
        counts, _ = bin_spikes_in_time(
            trains, dt=params["dt"], t_start=float(start), t_stop=float(stop)
        )
        centres = start + params["dt"] / 2 + params["dt"] * np.arange(len(counts))
        decoded = decode_position(
            rec.env, np.asarray(counts), rates, dt=params["dt"], times=centres
        )
        index = np.clip(np.searchsorted(rec.times, centres), 0, rec.times.size - 1)
        running = speed[index] >= params["min_speed"]
        decoded_bins.append(decoded.posterior.argmax(axis=1)[running])
        true_bins.append(rec.env.bin_at(rec.positions[index[running]]))
    guess, truth = np.concatenate(decoded_bins), np.concatenate(true_bins)
    on_track = truth >= 0
    guess, truth = guess[on_track], truth[on_track]
    # The recorded errors were measured along the bin graph of the track.
    matrix = pairwise_distances(rec.env, np.arange(rec.env.n_bins), metric="bin_graph")
    error = float(np.median(matrix[guess, truth]))
    rng = np.random.default_rng(2022)
    shuffled = float(np.median(matrix[guess, rng.permutation(truth)]))
    assert error == pytest.approx(record["median_error_cm"], abs=0.01)
    assert shuffled == pytest.approx(record["shuffled_error_cm"], abs=0.01)
