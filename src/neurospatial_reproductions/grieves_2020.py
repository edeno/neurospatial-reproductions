"""What neurospatial reproduces of the paper behind the ``grieves_2020`` dataset."""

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
        "Every result read in the paper pools sessions: the main text over "
        "the 57 sessions of 13 rats, and Supplementary Table 1 per rat over "
        "all of its sessions (rat 926: 9 sessions, 295 cells, 232 place "
        "cells in the tilted lattice). A cluster is a place cell by its "
        "waveform's peak-to-trough width, its mean rate and its spatial "
        "information in the session with the most spikes (Methods, 'Place "
        "cell criteria'); the loader gives one session at a time and reads "
        "no waveforms, so no published result can be reproduced from one "
        "session yet. The cell counts per rat do match Supplementary Table 1 "
        "when every session of the rat is loaded; that checks the units "
        "the loader keeps, not a finding."
    ),
}
