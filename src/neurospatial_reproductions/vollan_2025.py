"""What neurospatial reproduces of the paper behind the ``vollan_2025`` dataset."""

from __future__ import annotations

from typing import Any

#: The comparison with the authors' module grid scores, attempted on the
#: default session and not met by module 3
#: (``tests/test_vollan_2025.py`` recomputes it).
WORKED_RESULT: dict[str, Any] = {
    "status": "not possible yet",
    "level": None,
    "finding": (
        "the median unit grid score of each of the authors' three grid "
        "modules in this session, which the file stores from the authors' own "
        "rate maps and scorer: 1.114, 0.986 and 0.685 for modules 1 to 3"
    ),
    "quote": (
        '"Spatial autocorrelations and grid scores were calculated as '
        "described previously, based on the individual cells' rate maps\" "
        "(Methods, \u201cRate maps and angular tuning curves\u201d), on 2.5 x 2.5 cm "
        "rate maps smoothed by a cross-validated Gaussian kernel (1 cm < "
        "sigma < 50 cm); the file's unitAcorrClus.grid(k).medianGridScore is the "
        '"median gridness score of units in this cluster" (mat_files.md)'
    ),
    "source": (
        "Vollan et al. 2025, Nature 639, 995, Methods; the dataset's "
        "documentation/mat_files.md; of_26018_2.mat"
    ),
    "paper": 0.685,
    "ours": None,
    "criterion": None,
    "parameters": None,
    "unmatched": (),
    "attempted": {
        "value": 0.185,
        "criterion": (
            "every module's median within 0.15 of the authors'; a tolerance we "
            "chose after the survey had reported these medians, so not a blind "
            "criterion. Modules 1 and 2 meet it (1.176 against 1.114, 0.981 "
            "against 0.986); module 3 does not (0.185 against 0.685, the value "
            "above)"
        ),
        "parameters": (
            "of_26018_2, the 233 units the authors place in a grid module "
            "(48, 90 and 95); compute_spatial_rates on rec.env (the declared "
            "150 cm circle, 2.5 cm bins), method='binned' with a 5 cm "
            "bandwidth (our choice), max_gap=params['max_gap']; "
            "neurospatial.encoding.grid_score of spatial_autocorrelation per "
            "unit, the median over each module's units (one module 2 unit's "
            "score is undefined and left out)"
        ),
        "differs": (
            "module 3 has the largest spacing (93 cm by the authors): "
            "spatial_autocorrelation leaves undefined every lag where fewer "
            "than a quarter of the visited bins overlap, and the ring of "
            "peaks its grid score reads lies at such lags in a 150 cm arena "
            "(the survey's FINDINGS, grid-score section, G-006)",
            "the authors smooth each map with its own cross-validated kernel "
            "(1 to 50 cm); ours is one 5 cm kernel",
            "the authors' grid score follows their reference 37, whose text "
            "was not read; neurospatial's grid_score may differ in its "
            "annulus and rotations",
        ),
    },
    "why": (
        "neurospatial's grid score does not reproduce the authors' module 3 "
        "(the largest spacing) on this session: 0.185 against 0.685, while "
        "modules 1 and 2 agree within 0.07. The gap is the autocorrelogram's "
        "overlap rule, an open question for the grid-score code, which this "
        "dataset records but does not change."
    ),
}
