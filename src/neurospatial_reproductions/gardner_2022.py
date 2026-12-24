"""What neurospatial reproduces of the paper behind the ``gardner_2022`` dataset."""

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
        "The paper's result is the toroidal topology of each module's "
        "population activity, found by persistent cohomology, which "
        "neurospatial does not compute. The one grid score the text read "
        "states (mean 0.677 +/- 0.017 over 618 cells, Extended Data Fig. 2f) "
        "is of open-field maps masked to the bins visited on the wagon-wheel "
        "track, pooled over all four recordings; the masking and the paper's "
        "rate-map interpolation are not neurospatial steps, and two of the "
        "recordings have no wagon-wheel session in their file."
    ),
}
