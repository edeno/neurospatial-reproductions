"""What neurospatial reproduces of the paper behind the ``valero_2022`` dataset."""

from __future__ import annotations

from typing import Any

#: The paper's finding this dataset reproduces, or why there is none yet.
WORKED_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": "most CA1 pyramidal neurons on the track are place cells",
    "quote": (
        '"With a standard definition of \u201cplace field\u201d (materials and '
        "methods) (18), more than half of the pyramidal neurons were "
        "classified as place cells [73% and 71% of light-responsive and "
        'nonresponsive neurons, respectively ...]"'
    ),
    "source": (
        "Valero et al. 2022, Science 375, 570-574, main text (author "
        "manuscript, PMC9632609), the paragraph on place cells; fig. S11"
    ),
    "paper": "73% and 71% of pyramidal neurons",
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (),
    "attempted": None,
    "why": (
        "Three things are missing. The place-field definition is in the "
        "paper's Materials and methods, in the Supplementary Materials, "
        "which were not read. The share is of pyramidal neurons, and the "
        "file's units table holds no cell type (clu_id and unit_name only). "
        'And each track session interleaves "three blocks of 10 baseline '
        'runs" with "two blocks of 40 to 50 stimulation runs" (main text), '
        "where light unmasks place fields in non-place cells, the paper's "
        "own finding; the default file holds no stimulation times (its "
        "stimulus group is empty, as in 26 of the 28 files; two store "
        "optogenetic series that are not loaded), so its baseline runs "
        "cannot be told apart."
    ),
}
