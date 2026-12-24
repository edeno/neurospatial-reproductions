"""The ``diba_2007`` dataset's reproduction, recomputed from its recordings."""

from __future__ import annotations

import numpy as np
import pytest
from neurospatial.datasets import diba_2007, load

from neurospatial_reproductions import diba_2007 as diba_2007_records


@pytest.fixture(scope="module")
def rec():
    """The default session, loaded once for the module's real-data tests."""
    return load("diba_2007")


@pytest.fixture(scope="module")
def both_rules(rec):
    """The pipeline on hc-3's units under both assignments, in one pass."""
    import diba_2007_replay as pipeline

    return pipeline.run_both(rec)


@pytest.fixture(scope="module")
def diba_sorting(rec):
    """The default session with Diba's own sorting (Maboudi et al.'s file)."""
    import dataclasses

    import pandas as pd
    from neurospatial.datasets._fetch import cache_root
    from neurospatial.datasets._pickled import inert_fields, read_dill_pickle

    path = cache_root() / "diba_2007" / diba_2007.POSITION_SESSION / "fig1.nel"
    root = inert_fields(
        read_dill_pickle(path, diba_2007.NELPY_CLASSES, diba_2007.STAND_INS)
    )
    st = inert_fields(root["exp_data"]["16-40-19"]["spikes_noIN"])
    ids = [f"diba.{unit}" for unit in st["_unit_ids"]]
    return dataclasses.replace(
        rec,
        spike_times=tuple(np.sort(np.asarray(t, float)) for t in st["_time"]),
        units=pd.DataFrame(
            {"brain_region": ["unknown"] * len(ids), "label": ["pyramidal"] * len(ids)},
            index=pd.Index(ids, name="unit_id"),
        ),
    )


@pytest.fixture(scope="module")
def replay(rec, both_rules, diba_sorting):
    """The worked result's pipeline on hc-3's units and on Diba's sorting."""
    import diba_2007_replay as pipeline

    return rec, pipeline, both_rules["paper"], pipeline.run(diba_sorting)


@pytest.fixture(scope="module")
def first_run(both_rules):
    """The pipeline with the assignment fixed before the run."""
    return both_rules["significant_first"]


@pytest.fixture(scope="module")
def earlier_cut(rec, diba_sorting):
    """The pipeline with the cut the results were first measured with (24 of 500).

    hc-3's units under both assignments, and Diba's sorting.
    """
    import diba_2007_replay as pipeline

    found = pipeline.run_both(rec, method=pipeline.EARLIER_CUT)
    found["diba_sorting"] = pipeline.run(diba_sorting, method=pipeline.EARLIER_CUT)
    return found


def _counts(pipeline, events, segment):
    chosen = [e for e in events if segment == "pooled" or e.segment == segment]
    found = pipeline.shares(chosen)
    return {
        "events": found["n_events"],
        "forward": found["n_forward"],
        "reverse": found["n_reverse"],
        "forward_before": found["forward_before"],
        "reverse_after": found["reverse_after"],
    }


@pytest.mark.realdata
def test_replay_check_counts(replay):
    rec, pipeline, hc3, theirs = replay
    record = diba_2007_records.REPLAY_CHECK
    for segment in ("long_track", "short_track"):
        inputs = pipeline.segment_inputs(rec, segment)
        assert {d: int(mask.sum()) for d, mask in inputs["place"].items()} == record[
            "place_cells"
        ][segment]
    for segment in ("long_track", "short_track", "pooled"):
        assert _counts(pipeline, hc3, segment) == record["hc3_units"][segment]
        assert _counts(pipeline, theirs, segment) == record["diba_sorting"][segment]


@pytest.mark.realdata
def test_worked_result_criterion_is_not_met(replay):
    """Fixed before the run: both shares above one half, one-sided binomial p < 0.05."""
    from scipy.stats import binomtest

    _, pipeline, hc3, _ = replay
    found = pipeline.shares(hc3)
    forward = binomtest(
        found["forward_before"], found["n_forward"], 0.5, alternative="greater"
    )
    reverse = binomtest(
        found["reverse_after"], found["n_reverse"], 0.5, alternative="greater"
    )
    met = (
        found["forward_before_share"] > 0.5
        and forward.pvalue < 0.05
        and found["reverse_after_share"] > 0.5
        and reverse.pvalue < 0.05
    )
    assert not met
    assert (found["forward_before"], found["n_forward"]) == (18, 30)
    assert (found["reverse_after"], found["n_reverse"]) == (41, 46)
    assert forward.pvalue == pytest.approx(0.1808, abs=1e-4)
    assert reverse.pvalue < 1e-7
    record = diba_2007_records.WORKED_RESULT
    assert record["status"] == "not possible yet"
    assert record["attempted"]["value"] == round(found["forward_before_share"], 3)
    criterion = record["attempted"]["criterion"]
    assert "18 of 30 forward before the run (60.0%, p = 0.18)" in criterion
    assert "41 of 46 reverse after it (89.1%, p < 1e-7)" in criterion


@pytest.mark.realdata
def test_first_run_with_significant_templates_first(first_run):
    """The result of the assignment fixed before the run, kept in the record."""
    import diba_2007_replay as pipeline
    from scipy.stats import binomtest

    found = pipeline.shares(first_run)
    assert (found["forward_before"], found["n_forward"]) == (20, 32)
    assert (found["reverse_after"], found["n_reverse"]) == (41, 46)
    forward = binomtest(20, 32, 0.5, alternative="greater")
    assert forward.pvalue == pytest.approx(0.1077, abs=1e-4)
    criterion = diba_2007_records.WORKED_RESULT["attempted"]["criterion"]
    assert "20 of 32 (62.5%, p = 0.11) and 41 of 46" in criterion
    short = pipeline.shares([e for e in first_run if e.segment == "short_track"])
    assert (short["forward_before"], short["n_forward"]) == (16, 24)
    assert (short["reverse_after"], short["n_reverse"]) == (30, 34)


@pytest.mark.realdata
def test_results_with_the_earlier_cut(earlier_cut):
    """The results first measured, at most 24 of 500 shuffles, kept in the record."""
    import diba_2007_replay as pipeline
    from scipy.stats import binomtest

    criterion = diba_2007_records.WORKED_RESULT["attempted"]["criterion"]
    first = pipeline.shares(earlier_cut["significant_first"])
    assert (first["forward_before"], first["n_forward"]) == (18, 29)
    assert (first["reverse_after"], first["n_reverse"]) == (40, 45)
    forward = binomtest(18, 29, 0.5, alternative="greater")
    assert forward.pvalue == pytest.approx(0.1325, abs=1e-4)
    assert "18 of 29 forward before the run (62.1%, p = 0.13)" in criterion
    paper = pipeline.shares(earlier_cut["paper"])
    assert (paper["forward_before"], paper["n_forward"]) == (16, 27)
    assert (paper["reverse_after"], paper["n_reverse"]) == (40, 45)
    forward = binomtest(16, 27, 0.5, alternative="greater")
    assert forward.pvalue == pytest.approx(0.2210, abs=1e-4)
    assert "16 of 27 forward before the run (59.3%, p = 0.22)" in criterion
    short = {
        rule: pipeline.shares(
            [e for e in earlier_cut[rule] if e.segment == "short_track"]
        )
        for rule in ("paper", "significant_first")
    }
    assert (short["paper"]["forward_before"], short["paper"]["n_forward"]) == (12, 19)
    assert (short["paper"]["reverse_after"], short["paper"]["n_reverse"]) == (29, 33)
    assert (
        short["significant_first"]["forward_before"],
        short["significant_first"]["n_forward"],
    ) == (14, 21)
    assert (
        "short track 12/19 and 29/33 (14/21"
        in (diba_2007_records.WORKED_RESULT["attempted"]["parameters"])
    )
    diba = pipeline.shares(earlier_cut["diba_sorting"])
    n_significant = diba["n_forward"] + diba["n_reverse"]
    assert (n_significant, diba["n_events"]) == (175, 956)
    assert round(diba["forward_before_share"], 3) == 0.495
    assert round(diba["reverse_after_share"], 3) == 0.912
    assert (paper["n_forward"] + paper["n_reverse"], paper["n_events"]) == (72, 714)
    why = diba_2007_records.REPLAY_CHECK["why"]
    assert "units gave 72 significant (27 forward, 45 reverse" in why
    assert "Diba's sorting 175 (18.3%" in why


@pytest.mark.realdata
def test_events_per_immobile_second(replay):
    """Events, grouped as the pipeline groups them, per second still on a platform."""
    rec, pipeline, hc3, _ = replay
    for segment, rate in diba_2007_records.REPLAY_CHECK[
        "events_per_immobile_second"
    ].items():
        inputs = pipeline.segment_inputs(rec, segment)
        n_events = sum(event.segment == segment for event in hc3)
        assert round(n_events / pipeline.immobile_seconds(rec, inputs), 2) == rate


@pytest.mark.realdata
def test_windows_silent_before_by_whose_silence(replay):
    """Windows after 60 ms of silence of their own, both or all pyramidal cells.

    Every window is silent over its own template's cells, which checks that
    the count reads silence as the detector does.
    """
    rec, pipeline, _, _ = replay
    record = diba_2007_records.REPLAY_CHECK["silent_before"]
    strict = {}
    for segment in ("long_track", "short_track"):
        inputs = pipeline.segment_inputs(rec, segment)
        found = pipeline.silent_before(inputs, pipeline.detect(rec, inputs))
        assert found == record[segment]
        assert found["own_template"] == found["windows"]
        strict[segment] = round(
            found["all_pyramidal"] / pipeline.immobile_seconds(rec, inputs), 2
        )
    total = {key: sum(record[s][key] for s in record) for key in record["long_track"]}
    assert total == {
        "windows": 892,
        "own_template": 892,
        "both_templates": 826,
        "all_pyramidal": 389,
    }
    why = diba_2007_records.REPLAY_CHECK["why"]
    assert "826 (92.6%)" in why
    assert "389 (43.6%)" in why
    assert strict == {"long_track": 0.33, "short_track": 0.28}
    assert "0.33 and 0.28 per second" in why


@pytest.mark.realdata
def test_significant_events_are_chance_with_hc3_units_not_with_diba_sorting(replay):
    """The cause REPLAY_CHECK names: hc-3's sorting, not the forward share."""
    from scipy.stats import binomtest

    _, pipeline, hc3, theirs = replay
    ours, diba = pipeline.shares(hc3), pipeline.shares(theirs)

    def excess(found, key):
        return binomtest(
            found[key], found["n_events"], 0.05, alternative="greater"
        ).pvalue

    assert excess(ours, "n_forward") == pytest.approx(0.86, abs=0.01)
    assert excess(ours, "n_reverse") == pytest.approx(0.0503, abs=1e-4)
    assert excess(diba, "n_forward") < 1e-15
    assert excess(diba, "n_reverse") == pytest.approx(0.0005, abs=1e-4)
    assert round(diba["forward_before_share"], 3) == 0.486
    assert round(diba["reverse_after_share"], 3) == 0.917
    forward_before = binomtest(
        diba["forward_before"], diba["n_forward"], 0.5, alternative="greater"
    )
    assert forward_before.pvalue == pytest.approx(0.65, abs=0.01)
    why = diba_2007_records.REPLAY_CHECK["why"]
    assert "76 of 714 events (10.6%)" in why
    assert "183 of 956 are significant (19.1%" in why
    assert "48.6% (paper 95%, p = 0.65" in why
