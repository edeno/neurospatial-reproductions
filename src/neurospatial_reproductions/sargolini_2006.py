"""What neurospatial reproduces of the paper behind the ``sargolini_2006`` dataset."""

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
        "The paper (Sargolini et al. 2006, Science 312, 758-762) was not "
        "read. Its full text was not available to read: science.org refuses "
        "access (HTTP 403) and Europe PMC lists it without full text. The "
        "candidate result, the grid scores of the session's grid "
        "cells, waits for the paper's text, since only what was read is "
        "cited."
    ),
}
