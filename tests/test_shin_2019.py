"""The ``shin_2019`` dataset's reproduction, recomputed from its recordings."""

from __future__ import annotations

import warnings

import numpy as np
import pytest
from neurospatial._intervals import run_sample_bounds, times_in_intervals

from neurospatial_reproductions import shin_2019 as shin_2019_records


@pytest.fixture
def entry(session_entry):
    return session_entry("shin_2019")


# --------------------------------------------------------------------------
# Real sessions (DANDI 000978, read by byte range)
# --------------------------------------------------------------------------

#: "positions within 15 cm of reward wells" (STAR Methods): the template cut,
#: and here also the radius of a well visit's arrival and departure.
WELL_RADIUS = 15.0

#: Stretches within 15 cm of a well joined into one stay when the tracked point
#: stays within this distance of the well between them, cm. In the six rats'
#: trial windows the head LED leaves the 15 cm circle and comes back reaching at
#: most 33 cm from the well, or goes 76 to 108 cm down an arm and back; none
#: reaches between. 50 cm lies in that gap, about half an arm (87-99 cm on JS14).
STAY_RADIUS = 50.0

#: The paper's immobility (<= 4 cm/s) and movement (> 5 cm/s) speeds, cm/s.
IMMOBILE = 4.0

MOVING = 5.0

#: Unit inclusion and place cells: >= 100 spikes in each session, peak >= 3 Hz.
MIN_SPIKES = 100

PLACE_PEAK = 3.0

#: Linearized maps: Gaussian 4 cm SD, occupancy > 20 ms (2 cm bins: params).
MAP_BANDWIDTH = 4.0

MIN_OCCUPANCY = 0.02

#: Replay: 10 ms bins; the four W-maze trajectories by start and end well.
REPLAY_BIN = 0.01

PATHS = {"1-2": (1, 2), "2-1": (2, 1), "1-3": (1, 3), "3-1": (3, 1)}

SEED = 2019

#: The lab code's sampling: 10,000 samples, R-squared averaged over 500
#: draws, 1,500 shuffles.
LAB_SAMPLES = 10_000

LAB_RESAMPLES = 500

LAB_SHUFFLES = 1500


def _stays(distance):
    """Each stay at a well, as positions in ``distance`` of its samples within 15 cm.

    A stay is a stretch of samples within 50 cm of the well (``STAY_RADIUS``)
    that comes within 15 cm of it (``WELL_RADIUS``): the head LED swings out of
    the 15 cm circle and back during a stay, while a rat that goes down the arm
    passes 50 cm. Its first and last sample within 15 cm are its arrival and
    departure.
    """
    near = np.flatnonzero(distance <= WELL_RADIUS)
    stays = [
        near[(near >= lo) & (near < stop)]
        for lo, stop in run_sample_bounds(distance <= STAY_RADIUS)
    ]
    return [stay for stay in stays if stay.size]


def _entry_exit(speed, arrival, departure):
    """Samples of well entry and exit for a stay from ``arrival`` to ``departure``.

    Entry is the first sample from arrival with speed <= 4 cm/s ("the first
    time point when the speed fell below 4 cm/s before the arrival trigger"),
    exit the first sample of the last stretch above 4 cm/s that reaches
    departure, or the first above 4 cm/s after it ("the first time point when
    the speed rose above 4 cm/s after the departure trigger"). A stay with no
    sample at or below 4 cm/s has entry and exit at its arrival.
    """
    still = np.flatnonzero(speed[arrival : departure + 1] <= IMMOBILE)
    if not still.size:
        return arrival, arrival
    begin = arrival + still[0]
    if speed[departure] <= IMMOBILE:
        after = np.flatnonzero(speed[departure:] > IMMOBILE)
        end = departure + after[0] if after.size else speed.size - 1
    else:
        end = begin + run_sample_bounds(speed[begin : departure + 1] > IMMOBILE)[-1, 0]
    return begin, end


def _search_starts(rec, table):
    """Each trial's run epoch, and where the search for its start-well stay begins.

    The previous trial's start, or the run epoch's start for an epoch's first
    trial.
    """
    run = np.asarray(rec.epochs["run"])
    starts = table["start_time"].to_numpy()
    epoch_of = np.searchsorted(run[:, 0], starts, side="right") - 1
    same = np.r_[False, epoch_of[1:] == epoch_of[:-1]]
    return epoch_of, np.where(same, np.r_[starts[0], starts[:-1]], run[epoch_of, 0])


def _well_visits(rec, speed):
    """The immobility period at the start well of each trial (our reading).

    The infrared beam times are not in the file. The rat's stay at the well is
    its last stay (``_stays``) before the trial starts, searched from the
    previous trial's start (or the run epoch's); entry and exit are
    ``_entry_exit``'s. An epoch's first trial starts at the epoch's start, so
    nothing is searched and it has no visit: no time on the maze comes before
    it.

    Returns
    -------
    pandas.DataFrame
        One row per trial: ``epoch``, ``well``, ``correct``, ``entry``, ``exit``
        (s, NaN where the rat is never within 15 cm of the well) and
        ``duration``.
    """
    import pandas as pd

    t, pos = rec.times, rec.positions
    table = rec.trials.intervals_table().sort_values("start_time")
    table = table.reset_index(drop=True)
    epoch_of, firsts = _search_starts(rec, table)
    rows = []
    for j, trial in table.iterrows():
        well = int(trial["start_well"])
        k = np.flatnonzero((t >= firsts[j]) & (t < trial["start_time"]))
        entry = leave = np.nan
        centre = rec.env.regions[f"well_{well}"].data
        if stays := _stays(np.linalg.norm(pos[k] - centre, axis=1)):
            begin, end = _entry_exit(speed, k[stays[-1][0]], k[stays[-1][-1]])
            entry, leave = t[begin], t[end]
        rows.append(
            {
                "epoch": int(epoch_of[j]),
                "well": well,
                "correct": bool(trial["correct"] == 1),
                "entry": entry,
                "exit": leave,
            }
        )
    visits = pd.DataFrame(rows)
    visits["duration"] = visits["exit"] - visits["entry"]
    return visits


def _trajectory_windows(rec, speed):
    """Each correct trial's run from its start well to its end well (our reading).

    "Completed trials ..., i.e., linearized trajectories starting from and
    ending at reward wells, were used for replay and reactivation analyses",
    and "Only behaviorally correct trials were included for replay and
    reactivation analyses" (STAR Methods). The file's trial rows run from
    leaving one well to leaving the next, so they are not used as windows. A
    window runs from the well exit at the start well to the well entry at the
    end well, the paper's exit and entry with the beam replaced as for the
    visits (``_stays``, ``_entry_exit``): the end well's stay is the first one
    that begins after the rat first comes within 15 cm of the start well, and
    the start well's stay the last one that ends before it. The search runs
    from the previous trial's start (or the run epoch's) to the trial's stop,
    so an epoch's first trial, which starts at the epoch's start, is included.
    A correct trial outside the four trajectories (five of the six rats have
    one from the centre well back to it, an epoch's first trial) has none.

    Returns
    -------
    pandas.DataFrame
        One row per correct trial of the four paths with both stays: ``epoch``, ``path``
        (``PATHS`` key), ``start`` and ``stop`` (s).
    """
    import pandas as pd

    t, pos = rec.times, rec.positions
    table = rec.trials.intervals_table().sort_values("start_time")
    table = table.reset_index(drop=True)
    epoch_of, firsts = _search_starts(rec, table)
    names = {wells: name for name, wells in PATHS.items()}
    rows = []
    for j, trial in table.iterrows():
        a, b = int(trial["start_well"]), int(trial["end_well"])
        if trial["correct"] != 1 or (a, b) not in names:
            continue
        k = np.flatnonzero((t >= firsts[j]) & (t <= trial["stop_time"]))
        at_start, at_end = (
            _stays(np.linalg.norm(pos[k] - rec.env.regions[f"well_{w}"].data, axis=1))
            for w in (a, b)
        )
        if not at_start:
            continue
        ends = [stay for stay in at_end if stay[0] > at_start[0][0]]
        if not ends:
            continue
        before = [stay for stay in at_start if stay[-1] < ends[0][0]]
        if not before:
            continue
        _, leave = _entry_exit(speed, k[before[-1][0]], k[before[-1][-1]])
        arrive, _ = _entry_exit(speed, k[ends[0][0]], k[ends[0][-1]])
        rows.append(
            {
                "epoch": int(epoch_of[j]),
                "path": names[(a, b)],
                "start": t[leave],
                "stop": t[arrive],
            }
        )
    return pd.DataFrame(rows, columns=["epoch", "path", "start", "stop"])


def _trajectory_envs(rec, cut):
    """Each trajectory from well to well on the loader's W-maze, ``cut`` cm off each end."""
    import networkx as nx
    from neurospatial import Environment
    from neurospatial.datasets import shin_2019
    from neurospatial.datasets._recording import tracked_mask
    from neurospatial.datasets._tracks import nearest_segment

    run = np.asarray(rec.epochs["run"])
    samples = rec.positions[
        times_in_intervals(run, rec.times) & tracked_mask(rec.positions)
    ]
    nodes = shin_2019._fit_w_maze(samples)  # the loader's fit, deterministic
    distance = nearest_segment(
        samples,
        np.array([nodes[a] for a, _ in shin_2019._EDGES]),
        np.array([nodes[b] for _, b in shin_2019._EDGES]),
    ).distance
    width = max(2 * float(np.quantile(distance, 0.99)), shin_2019.TRACK_WIDTH)
    envs = {}
    for name, (start, end) in PATHS.items():
        a, b = nodes[f"well_{start}"], nodes[f"base_{start}"]
        c, d = nodes[f"base_{end}"], nodes[f"well_{end}"]
        corners = [
            a + (b - a) * cut / np.linalg.norm(b - a),
            b,
            c,
            d + (c - d) * cut / np.linalg.norm(c - d),
        ]
        graph = nx.Graph()
        for k, xy in enumerate(corners):
            graph.add_node(k, pos=tuple(float(v) for v in xy))
        edges = [(0, 1), (1, 2), (2, 3)]
        for u, v in edges:
            graph.add_edge(
                u, v, distance=float(np.linalg.norm(corners[u] - corners[v]))
            )
        envs[name] = Environment.from_graph(
            graph, edges, bin_size=rec.params["bin_size"], units="cm", track_width=width
        )
    return envs


def _stable_ca1(rec):
    """Positions of CA1 units with >= 100 spikes in every run epoch."""
    run = np.asarray(rec.epochs["run"])
    kept = [
        k
        for k, (train, area) in enumerate(
            zip(rec.spike_times, rec.units["brain_region"], strict=True)
        )
        if area == "CA1"
        and np.all(
            np.searchsorted(train, run[:, 1]) - np.searchsorted(train, run[:, 0])
            >= MIN_SPIKES
        )
    ]
    return np.array(kept, dtype=int)


def _templates(rec, envs, speed, cells, epoch, swrs, windows):
    """Each trajectory's linearized rate maps in one run epoch, where it was run.

    The trajectory's windows in the epoch (``windows``, from
    ``_trajectory_windows``), without the epoch's SWRs (``swrs``, sorted
    ``(start, stop)`` rows, s): "all SWR times excluded" (STAR Methods).
    """
    from neurospatial import compute_spatial_rates
    from neurospatial._intervals import intersect_intervals

    start, stop = np.asarray(rec.epochs["run"])[epoch]
    between = np.column_stack([np.r_[start, swrs[:, 1]], np.r_[swrs[:, 0], stop]])
    between = between[between[:, 1] > between[:, 0]]
    rates = {}
    for name in PATHS:
        rows = windows[(windows["epoch"] == epoch) & (windows["path"] == name)][
            ["start", "stop"]
        ].to_numpy(dtype=float)
        if not len(rows):  # not run correctly in this session: no template
            continue
        rates[name] = compute_spatial_rates(
            envs[name],
            [rec.spike_times[k] for k in cells],
            rec.times,
            rec.positions,
            epochs=intersect_intervals(rows, between),
            method="binned",
            bandwidth=MAP_BANDWIDTH,
            min_occupancy=MIN_OCCUPANCY,
            speed=speed,
            min_speed=MOVING,
        )
    return rates


def _lab_code_p(posterior, positions, counts, rng):
    """The line-fit p-value of the Jadhav lab's code, for one trajectory.

    ``ProcessData/jds_replay_decoding_CA1_M.m`` of JadhavLab/PrefrontalRipples
    at 72f0f3e841117c5979d0f68624ed8f4a1a17b550 (written for Shin & Jadhav
    2024; no code of the 2019 paper is public) is a sleep-replay script (15 ms
    bins, no well cut, sleep SWRs). Only its line-fit sampling and p-value are
    reproduced here, to measure how they change verdicts: the
    posterior of the bins with spikes, normalized within the trajectory;
    10,000 samples in all, each time bin drawn in proportion to its spike
    count and a position from its posterior; R-squared of position on bin
    number averaged over 500 such draws; 1,500 shuffles of the order of the
    bins with spikes, each drawn once; p the share of shuffles with a larger
    R-squared, with no +1. Drawing the samples is drawing how many fall in
    each time bin, then in each position bin; R-squared needs only their sums.

    Parameters
    ----------
    posterior : ndarray, shape (n_time, n_bins)
        The trajectory's conditional posterior.
    positions : ndarray, shape (n_bins,)
        Each bin's position along the trajectory, cm.
    counts : ndarray, shape (n_time,)
        Spikes per time bin.
    rng : numpy.random.Generator

    Returns
    -------
    float
    """
    keep = (counts > 0) & (posterior.sum(axis=1) > 0)
    if keep.sum() < 2:
        return 1.0
    rows = posterior[keep] / posterior[keep].sum(axis=1, keepdims=True)
    weights = counts[keep] / counts[keep].sum()
    times = np.flatnonzero(keep).astype(float)

    def r2(n_draws, order):
        samples = rng.multinomial(LAB_SAMPLES, weights, size=n_draws)
        placed = rng.multinomial(samples, rows)
        sy, syy = placed @ positions, placed @ positions**2
        sx, sxx = (samples * order).sum(axis=1), (samples * order**2).sum(axis=1)
        sxy = (sy * order).sum(axis=1)
        sy, syy = sy.sum(axis=1), syy.sum(axis=1)
        cov = sxy - sx * sy / LAB_SAMPLES
        spread = (sxx - sx**2 / LAB_SAMPLES) * (syy - sy**2 / LAB_SAMPLES)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.nan_to_num(cov**2 / spread)

    observed = float(np.mean(r2(LAB_RESAMPLES, times[None, :])))
    orders = np.array([rng.permutation(times) for _ in range(LAB_SHUFFLES)])
    return float(np.mean(r2(LAB_SHUFFLES, orders) > observed))


def _judge(job):
    """SHIN_2019 on one candidate's joint decode, and the lab code's verdict."""
    from neurospatial.decoding import decode_jointly
    from neurospatial.replay import detect_replay
    from neurospatial.replay.methods import SHIN_2019

    envs, rates, counts, centers, seed = job
    joint = decode_jointly(envs, counts, rates, dt=REPLAY_BIN, times=centers)
    result = detect_replay(
        envs,
        joint,
        centers,
        replay_method=SHIN_2019,
        spike_counts=counts,
        rng=np.random.default_rng(seed),
    )
    rng = np.random.default_rng([*seed, 72])
    lab = [
        _lab_code_p(
            np.asarray(joint.conditional[name].posterior),
            env.to_linear(env.bin_centers),
            counts.sum(axis=1),
            rng,
        )
        for name, env in envs.items()
        if name in rates
    ]
    return bool(result.is_replay), min(lab) < SHIN_2019.alpha


def _per_visit(session, *, workers=3):
    """Shin et al. 2019's per-visit counts on one rat, as the worked result defines them.

    Returns
    -------
    dict
        ``visits`` (the correct trials' visits, with ``swrs``, ``candidates``
        and ``replay`` counted by event start), ``n_place_cells`` per run
        epoch, the session's ``n_swrs``, ``n_candidates`` and ``n_judged``,
        ``n_windows`` (the template windows, ``_trajectory_windows``) and
        ``untraveled`` (the (epoch, path) pairs with no template).
    """
    import dataclasses
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor

    import ripple_detection as rd
    from neurospatial.behavior import compute_speed
    from neurospatial.datasets import load
    from neurospatial.datasets import shin_2019 as loader
    from neurospatial.datasets._load import _session_entry, _stream_url
    from ripple_detection.literature_methods import Recording as Signals
    from ripple_detection.literature_methods import bounds, shin_2019

    from neurospatial_reproductions._ripple import event_rows, spike_counts

    rec = load("shin_2019", session)
    speed = np.asarray(
        compute_speed(
            rec.times, rec.positions, smooth_window=rec.params["speed_smooth_window"]
        )
    )
    visits = _well_visits(rec, speed)
    visits = visits[visits["correct"] & visits["entry"].notna()].reset_index(drop=True)
    trajectories = _trajectory_windows(rec, speed)
    envs = _trajectory_envs(rec, WELL_RADIUS)
    # The 3 Hz peak is read from the whole linearized maps, before the 15 cm cut
    # (the lab code tests max(linfield_hp) >= 3 before zeroing the well bins).
    whole = _trajectory_envs(rec, 0.0)
    stable = _stable_ca1(rec)
    ca1 = rec.units[rec.units["brain_region"] == "CA1"]
    channels = tuple(f"tetrode{k} Ref ON" for k in sorted(set(ca1["tetrode"])))
    run = np.asarray(rec.epochs["run"])
    windows = loader._read_lfp_windows(
        _stream_url(_session_entry("shin_2019", session)), channels, run
    )
    swrs, candidates, unbounded, jobs, n_place, missing = [], [], [], [], [], []
    for epoch, (samples, times) in enumerate(windows):
        counts = spike_counts(
            [rec.spike_times[k] for k in stable], times, sampling_rate=loader.LFP_RATE
        )
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            signals = Signals.from_arrays(
                times,
                loader.LFP_RATE,
                lfps=samples,
                multiunit=counts,
                speed=np.interp(times, rec.times, speed),
            )
            found = bounds(shin_2019(signals))
            rates = _templates(rec, whole, speed, stable, epoch, found, trajectories)
            peak = np.nanmax(
                [np.nanmax(r.firing_rates, axis=1) for r in rates.values()], axis=0
            )
            place = np.flatnonzero(peak >= PLACE_PEAK)
            n_place.append(int(place.size))
            missing.extend((epoch, name) for name in PATHS if name not in rates)
            chosen = bounds(
                shin_2019(
                    dataclasses.replace(signals, place_cells=peak >= PLACE_PEAK),
                    stage="decoding_candidates",
                )
            )
            # The paper states no minimum time above 3 SD; the detector's 15 ms
            # is Karlsson & Frank 2009's.
            unbounded.append(
                bounds(
                    rd.Karlsson_ripple_detector(
                        signals.time,
                        signals.filtered((150.0, 250.0)),
                        signals.speed,
                        signals.fs,
                        speed_threshold=IMMOBILE,
                        minimum_duration=0.0,
                    )
                )
            )
        del signals, counts
        swrs.append(found)
        candidates.append(chosen)
        inside = np.zeros(len(chosen), dtype=bool)
        mine = visits[visits["epoch"] == epoch]
        for entry, leave in zip(mine["entry"], mine["exit"], strict=True):
            inside |= (chosen[:, 0] >= entry) & (chosen[:, 0] < leave)
        place_rates = _templates(
            rec, envs, speed, stable[place], epoch, found, trajectories
        )
        trains = [rec.spike_times[stable[k]] for k in place]
        for index, (start, stop) in enumerate(chosen[inside]):
            spikes, centers = event_rows(
                trains, start, stop, time_bin=REPLAY_BIN, step=REPLAY_BIN
            )
            jobs.append(
                (
                    {name: envs[name] for name in place_rates},
                    place_rates,
                    spikes,
                    centers,
                    [SEED, epoch, index],
                    start,
                )
            )
    with ProcessPoolExecutor(
        workers, mp_context=multiprocessing.get_context("fork")
    ) as pool:
        verdicts = list(pool.map(_judge, [job[:5] for job in jobs]))
    starts = np.array([job[5] for job in jobs])
    ours = np.array([verdict[0] for verdict in verdicts], dtype=bool)
    lab = np.array([verdict[1] for verdict in verdicts], dtype=bool)

    def count(starts):
        return [
            int(np.sum((starts >= a) & (starts < b)))
            for a, b in zip(visits["entry"], visits["exit"], strict=True)
        ]

    visits["swrs"] = count(np.concatenate(swrs)[:, 0])
    visits["candidates"] = count(np.concatenate(candidates)[:, 0])
    visits["replay"] = count(starts[ours])
    visits["replay_lab_code"] = count(starts[lab])
    visits["swrs_no_minimum"] = count(np.concatenate(unbounded)[:, 0])
    return {
        "visits": visits,
        "ours_only": int(np.sum(ours & ~lab)),
        "lab_code_only": int(np.sum(lab & ~ours)),
        "n_place_cells": n_place,
        "n_swrs": int(sum(len(e) for e in swrs)),
        "n_candidates": int(sum(len(e) for e in candidates)),
        "n_judged": len(jobs),
        "n_windows": len(trajectories),
        "untraveled": missing,
        "swr_rows": np.concatenate(swrs),
        "rec": rec,
    }


def _swr_modulation(rec, swrs):
    """Each unit's rate inside the SWRs over its rate in the run epochs."""
    run = np.asarray(rec.epochs["run"])
    inside = float(np.sum(swrs[:, 1] - swrs[:, 0]))
    total = float(np.sum(run[:, 1] - run[:, 0]))

    def spikes_in(train, rows):
        return int(
            np.sum(
                np.searchsorted(train, rows[:, 1]) - np.searchsorted(train, rows[:, 0])
            )
        )

    return np.array(
        [
            (spikes_in(train, swrs) / inside)
            / max(spikes_in(train, run) / total, 1e-12)
            for train in rec.spike_times
        ]
    )


# The files' devices carry the empty 'manufacturer' field pynwb now deprecates.
NWB_DEVICE_DEPRECATION = pytest.mark.filterwarnings(
    "ignore:The 'manufacturer' field is deprecated:DeprecationWarning"
)


def _summary(visits):
    """The per-visit means and SDs and the shares with two or more events."""
    return {
        "n_visits": len(visits),
        **{
            name: (
                round(float(visits[column].mean()), 3),
                round(float(visits[column].std()), 3),
            )
            for name, column in (
                ("immobility_s", "duration"),
                ("swrs", "swrs"),
                ("candidates", "candidates"),
                ("replay", "replay"),
                ("replay_lab_code", "replay_lab_code"),
                ("swrs_no_minimum", "swrs_no_minimum"),
            )
        },
        "share_two_swrs": round(float(np.mean(visits["swrs"] >= 2)), 3),
        "share_two_candidates": round(float(np.mean(visits["candidates"] >= 2)), 3),
    }


def _criterion(summary):
    """Which of the six fixed conditions hold, by name."""

    paper = shin_2019_records.PAPER_PER_VISIT
    held = {
        name: abs(summary[name][0] - paper[name][0]) <= paper[name][1] / 2
        for name in ("immobility_s", "swrs", "candidates", "replay")
    }
    for name in ("share_two_swrs", "share_two_candidates"):
        held[name] = abs(summary[name] - paper[name]) <= 0.10
    return held


@pytest.fixture(scope="module")
def js14():
    pytest.importorskip("ripple_detection.literature_methods")
    return _per_visit("sub-JDS-SingleDay-JS14")


@pytest.mark.realdata
@NWB_DEVICE_DEPRECATION
@pytest.mark.filterwarnings("ignore::UserWarning")
def test_per_visit_counts_on_js14(js14):
    """JS14's per-visit numbers, as recorded; reads 5.5 GB of LFP by byte range."""

    recorded = shin_2019_records.PER_VISIT["JS14"]
    summary = _summary(js14["visits"])
    assert summary == recorded["summary"]
    assert js14["n_place_cells"] == recorded["n_place_cells"]
    assert js14["n_swrs"] == recorded["n_swrs"]
    assert js14["n_candidates"] == recorded["n_candidates"]
    assert js14["n_judged"] == recorded["n_judged"]
    assert js14["n_windows"] == recorded["n_windows"]
    assert _criterion(summary) == recorded["criterion"]


@pytest.mark.realdata
@NWB_DEVICE_DEPRECATION
@pytest.mark.filterwarnings("ignore::UserWarning")
def test_lab_code_changes_verdicts_both_ways_on_js14(js14):
    """The Jadhav lab's line-fit p-value against SHIN_2019 on the same candidates."""

    recorded = shin_2019_records.PER_VISIT["JS14"]
    assert js14["ours_only"] == recorded["ours_only"]
    assert js14["lab_code_only"] == recorded["lab_code_only"]


@pytest.mark.realdata
@NWB_DEVICE_DEPRECATION
@pytest.mark.filterwarnings("ignore::UserWarning")
def test_ca1_units_fire_in_swrs_and_pfc_units_do_not(js14):
    """With the units' areas read by tetrode, CA1 units fire more in SWRs, PFC units not.

    Pins the median ratio by area under the tetrode reading only; it does not
    compare with the row reading (see
    ``test_units_read_as_rows_would_sit_on_the_reference_tetrode``).
    """

    rec = js14["rec"]
    ratio = _swr_modulation(rec, js14["swr_rows"])
    area = rec.units["brain_region"].to_numpy()
    recorded = shin_2019_records.PER_VISIT["JS14"]["swr_modulation"]
    assert np.median(ratio[area == "CA1"]) == pytest.approx(recorded["CA1"], abs=1e-3)
    assert np.median(ratio[area == "PFC"]) == pytest.approx(recorded["PFC"], abs=1e-3)
    assert np.max(ratio[area == "PFC"]) < 2.0


@pytest.mark.realdata
@pytest.mark.slow
@NWB_DEVICE_DEPRECATION
@pytest.mark.filterwarnings("ignore::UserWarning")
def test_per_visit_counts_of_the_six_rats():
    """The worked result: the paper's six rats pooled; reads about 40 GB by byte range."""
    import pandas as pd
    from neurospatial.datasets import shin_2019

    pytest.importorskip("pynwb")
    pytest.importorskip("ripple_detection.literature_methods")
    frames = []
    for rat in shin_2019.PAPER_RATS:
        result = _per_visit(f"sub-JDS-SingleDay-{rat}")
        recorded = shin_2019_records.PER_VISIT[rat]
        summary = _summary(result["visits"])
        assert summary == recorded["summary"], rat
        assert _criterion(summary) == recorded["criterion"], rat
        for key in (
            "n_place_cells",
            "n_swrs",
            "n_candidates",
            "n_judged",
            "n_windows",
            "ours_only",
            "lab_code_only",
        ):
            assert result[key] == recorded[key], (rat, key)
        ratio = _swr_modulation(result["rec"], result["swr_rows"])
        area = result["rec"].units["brain_region"].to_numpy()
        for region in ("CA1", "PFC"):
            assert np.median(ratio[area == region]) == pytest.approx(
                recorded["swr_modulation"][region], abs=1e-3
            ), (rat, region)
        frames.append(result["visits"])
    summary = _summary(pd.concat(frames))
    recorded = shin_2019_records.PER_VISIT["pooled"]
    assert summary == recorded["summary"]
    assert _criterion(summary) == recorded["criterion"]
    assert shin_2019_records.WORKED_RESULT["attempted"]["value"] == summary["replay"][0]
