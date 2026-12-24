"""What neurospatial reproduces of the paper behind the ``huszar_2026`` dataset."""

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
        "The numbers the paper's text gives are pooled over its 42 sessions "
        '(for example "34.8 ± 2.5 trials (mean ± SEM)" per learning '
        "session, and 123.5 CA1 and 88.3 CA3 neurons per session), and its "
        "per-session results (memory retrieval, Figure 2D; subspace "
        "expression, Figure 4) are shown as plotted points without their "
        "values or rest on the authors' contrastive-PCA pipeline. One "
        "session's number cannot be checked against them."
    ),
}
