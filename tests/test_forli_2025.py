"""The ``forli_2025`` dataset's reproduction, recomputed from its recordings."""

from __future__ import annotations

import dataclasses

import numpy as np
import pytest
from neurospatial import compute_spatial_rates
from neurospatial._intervals import _merge
from neurospatial.datasets import forli_2025, load

from neurospatial_reproductions import forli_2025 as forli_2025_records


def _ripple_windows(rec):
    """Peak +/- 0.15 s of the SWRs, merged, in the recording, clear of flights."""
    peaks = rec.events[f"swr_probe{rec.params['ripple_probe']}"]
    half = forli_2025_records.OWN_3D_ANALYSIS["window_half_width"]
    rows = _merge(np.column_stack([peaks - half, peaks + half]))
    ((start, stop),) = rec.epochs["neural_recording"]
    flights = rec.epochs["flight"]
    in_flight = np.any(
        (rows[:, 0, None] < flights[:, 1]) & (rows[:, 1, None] > flights[:, 0]), axis=1
    )
    return rows[(rows[:, 0] >= start) & (rows[:, 1] <= stop) & ~in_flight]


def _decoding_units(rec):
    """Flight-active units below the script's interneuron rate, as spike trains."""
    flights = rec.params["analysis_epochs"]
    kept = []
    for train in rec.spike_times:
        n_flight = int(
            np.sum(np.searchsorted(train, flights[:, 1]))
            - np.sum(np.searchsorted(train, flights[:, 0]))
        )
        rate = 1 / np.mean(np.diff(train)) if train.size > 1 else 0.0
        if n_flight > len(flights) and rate <= forli_2025.INTERNEURON_RATE:
            kept.append(train)
    return kept


def _n_judged_trajectories(rec, trains, windows, rates):
    """How many windows the rule judges trajectories, decoding each in sliding bins."""
    from neurospatial.decoding import decode_position
    from neurospatial.replay import ReplayCriterion, ReplaySegmentation, detect_replay
    from neurospatial.replay.methods import PFEIFFER_FOSTER_2013

    from neurospatial_reproductions._ripple import event_rows

    record = forli_2025_records.OWN_3D_ANALYSIS
    time_bin, step = record["time_bin"], record["time_step"]
    method = dataclasses.replace(
        PFEIFFER_FOSTER_2013,
        name="bat_room",
        units="m",
        segmentation=ReplaySegmentation(
            {"max_jump": record["max_jump"], "method": "map", "min_time_bins": 11}
        ),
        criteria=(
            ReplayCriterion(
                "segment_start_to_end_distance", ">=", record["min_distance"]
            ),
        ),
    )
    n_judged = 0
    for start, stop in windows:
        counts, centres = event_rows(
            trains, float(start), float(stop), time_bin=time_bin, step=step
        )
        decoded = decode_position(rec.env, counts, rates, dt=time_bin, times=centres)
        verdict = detect_replay(
            rec.env, decoded.posterior, centres, replay_method=method
        )
        n_judged += bool(verdict.is_replay)
    return n_judged


def _shifted(trains, span, draw, *, common):
    """Spikes circularly shifted over ``span``, by at least 10 s: the fixed nulls."""
    start, stop = span
    length = stop - start
    rng = np.random.default_rng(np.random.SeedSequence(2026, spawn_key=(draw, common)))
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


@pytest.fixture(scope="module")
def own_analysis():
    """The session, its windows, its units and their 3-D flight fields."""
    rec = load("forli_2025")
    trains = _decoding_units(rec)
    rates = compute_spatial_rates(
        rec.env,
        trains,
        rec.times,
        rec.positions,
        epochs=rec.params["analysis_epochs"],
        bandwidth=forli_2025_records.OWN_3D_ANALYSIS["bandwidth"],
    )
    return rec, _ripple_windows(rec), trains, rates


@pytest.mark.realdata
def test_own_3d_analysis_recomputes_its_record(own_analysis):
    """The recorded count, windows and first null draws, recomputed.

    The record's verdict was fixed before the run. Every draw of both nulls takes
    about a minute and a half, so this reruns the first of each; the
    record keeps all twenty.
    """
    rec, windows, trains, rates = own_analysis
    record = forli_2025_records.OWN_3D_ANALYSIS
    assert len(windows) == record["n_windows"]
    assert len(trains) == record["n_units"]
    assert _n_judged_trajectories(rec, trains, windows, rates) == record["n_judged"]
    span = tuple(rec.epochs["neural_recording"][0])
    for common, recorded in ((0, "null_own_offsets"), (1, "null_common_offset")):
        shifted = _shifted(trains, span, 0, common=common)
        assert (
            _n_judged_trajectories(rec, shifted, windows, rates) == record[recorded][0]
        )


def test_own_3d_analysis_states_what_it_is_not():
    """It is ours: no claim on the paper's replay and no number of the paper's."""
    record = forli_2025_records.OWN_3D_ANALYSIS
    assert "not the paper's" in record["what"]
    assert "1-D" in record["watch_out"]
    assert "0.15" in record["watch_out"]
    verdict = record["n_judged"] > max(
        np.percentile(record["null_own_offsets"], 95),
        np.percentile(record["null_common_offset"], 95),
    )
    assert record["status"] == ("met" if verdict else "not met")


@pytest.mark.realdata
def test_held_out_flights_decode_barely_better_than_chance(own_analysis):
    """Why the verdicts mean little: the decoder hardly follows the bat in flight."""
    from neurospatial.decoding import bin_spikes_in_time, decode_position, map_position

    rec, _, trains, _ = own_analysis
    record = forli_2025_records.OWN_3D_ANALYSIS["held_out_flights"]
    rates = compute_spatial_rates(
        rec.env,
        trains,
        rec.times,
        rec.positions,
        epochs=rec.params["train_epochs"],
        bandwidth=forli_2025_records.OWN_3D_ANALYSIS["bandwidth"],
    )
    decoded, actual = [], []
    for start, stop in rec.params["test_epochs"]:
        if stop - start < 0.5:
            continue
        counts, centres = bin_spikes_in_time(
            trains, dt=0.1, t_start=float(start), t_stop=float(stop)
        )
        result = decode_position(
            rec.env, np.asarray(counts), rates, dt=0.1, times=centres
        )
        decoded.append(map_position(rec.env, result.posterior))
        actual.append(
            np.column_stack(
                [np.interp(centres, rec.times, axis) for axis in rec.positions.T]
            )
        )
    decoded, actual = np.vstack(decoded), np.vstack(actual)
    shuffled = np.random.default_rng(0).permutation(actual)
    assert np.median(np.linalg.norm(decoded - actual, axis=1)) == pytest.approx(
        record["median_error_m"], abs=0.005
    )
    assert np.median(np.linalg.norm(decoded - shuffled, axis=1)) == pytest.approx(
        record["shuffled_error_m"], abs=0.005
    )
