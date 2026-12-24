"""What neurospatial reproduces of the paper behind the ``shipley_2026`` dataset."""

from __future__ import annotations

from typing import Any

#: The paper's finding this dataset reproduces, or why there is none yet.
WORKED_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": None,
    "quote": None,
    "source": None,
    "paper": None,
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (),
    "attempted": None,
    "why": (
        "The paper's numbers pool many mice and days (for example the peak "
        "firing rates of 232 wild-type and 222 NL-G-F place cells, or "
        "spatial information from the second session of each day with "
        "adaptive binning), and its replay results need a replay analysis "
        "of the rest recordings; none is a single-day number this session "
        "can reproduce. A pooled result over the 36 offered days is left for later."
    ),
}
