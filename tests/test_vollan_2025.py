"""The ``vollan_2025`` dataset's reproduction, recomputed from its recordings."""

from __future__ import annotations

import numpy as np
import pytest
from neurospatial.datasets import load

from neurospatial_reproductions import vollan_2025 as vollan_2025_records


@pytest.fixture(scope="module")
def default_session():
    return load("vollan_2025")


@pytest.mark.realdata
def test_module_grid_scores_against_the_authors(default_session):
    """The attempted worked result: modules 1 and 2 agree, module 3 does not."""
    from neurospatial import compute_spatial_rates
    from neurospatial.encoding import grid_score, spatial_autocorrelation

    rec = default_session
    module = rec.params["module"]
    units = np.flatnonzero(module > 0)
    rates = compute_spatial_rates(
        rec.env,
        [rec.spike_times[i] for i in units],
        rec.times,
        rec.positions,
        method="binned",
        bandwidth=5.0,
        max_gap=rec.params["max_gap"],
    )
    scores = np.array(
        [
            grid_score(spatial_autocorrelation(rec.env, rate))
            for rate in np.asarray(rates.firing_rates)
        ]
    )
    medians = {
        int(k): float(np.nanmedian(scores[module[units] == k]))
        for k in rec.params["module_ids"]
    }
    authors = dict(
        zip(
            rec.params["module_ids"].tolist(),
            rec.params["module_median_grid_score"].tolist(),
            strict=True,
        )
    )
    record = vollan_2025_records.WORKED_RESULT
    assert record["paper"] == round(authors[3], 3)
    assert record["attempted"]["value"] == round(medians[3], 3)
    for k in (1, 2):
        assert abs(medians[k] - authors[k]) <= 0.15
        assert (
            f"{medians[k]:.3f} against {authors[k]:.3f}"
            in (record["attempted"]["criterion"])
        )
    # The criterion fails on module 3, the largest spacing.
    assert abs(medians[3] - authors[3]) > 0.15
