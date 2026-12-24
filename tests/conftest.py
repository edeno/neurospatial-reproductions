"""Settings and simulated sessions the reproductions share."""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest
from neurospatial.datasets import Provenance


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Let a realdata test download into a cold cache: its DownloadWarning is shown.

    Everywhere else a DownloadWarning is an error (the suite's warnings filter),
    so a synthetic test that downloads must expect it.
    """
    for item in items:
        if item.get_closest_marker("realdata"):
            item.add_marker(
                pytest.mark.filterwarnings(
                    "default::neurospatial.datasets.DownloadWarning"
                )
            )


PROVENANCE = Provenance(
    archive="Synthetic 0",
    url="file:///synthetic/session.npz",
    sha256="0" * 64,
    size_bytes=1024,
    neurospatial_version="0.0",
    fetched_at="2026-11-03T00:00:00+00:00",
)


def unit_table(n_units: int) -> pd.DataFrame:
    """CA1 units labelled by the authors as pyramidal, ids 0 to n_units - 1."""
    return pd.DataFrame(
        {"brain_region": ["CA1"] * n_units, "label": ["pyramidal"] * n_units},
        index=pd.Index(np.arange(n_units), name="unit_id"),
    )


def _identity(session: str) -> dict:
    return {
        "dataset": "synthetic_2026",
        "session": session,
        "paper": "Synthetic et al. (2026)",
        "animal": "simulated rat s1",
        "apparatus": "simulated apparatus",
        "brain_regions": ("CA1",),
        "license": "CC0-1.0",
        "citation": "Synthetic A, Simulated B (2026) A simulated session. "
        "neurospatial test data.",
        "provenance": PROVENANCE,
        "clock": "the simulation's clock, from 0 s",
    }


@pytest.fixture
def session_entry():
    """``session_entry(dataset, session=None)``: a registry entry, the default's by default."""
    from neurospatial.datasets._load import _session_entry

    def entry(dataset: str, session: str | None = None):
        return _session_entry(dataset, session)

    return entry
