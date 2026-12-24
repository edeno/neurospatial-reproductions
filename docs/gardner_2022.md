# Gardner et al. (2022): rat grid modules in a 1.5 m open field

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/gardner_2022/).

## Worked result

**Status: not possible yet.**

The paper's result is the toroidal topology of each module's population
activity, found by persistent cohomology, which neurospatial does not compute.
The one grid score the text states (mean 0.677 ± 0.017 over 618 cells,
Extended Data Fig. 2f) is of open-field maps masked to the bins visited on the
wagon-wheel track, pooled over all four recordings; that masking and the
paper's rate-map interpolation are not neurospatial steps, and two of the
recordings have no wagon-wheel session in their file.
