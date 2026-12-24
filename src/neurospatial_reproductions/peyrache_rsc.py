"""What neurospatial reproduces of the paper behind the ``peyrache_rsc`` dataset."""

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
        "DANDI's description says the files were used for Figure 5F of the "
        "Current Biology paper, which was not read; the bioRxiv preprint, "
        "which was, analyses the RSC units' sleep dynamics (UP and DOWN "
        "states, activation sequences) pooled over sessions and gives no "
        "spatial or head-direction number for one session to check."
    ),
}
