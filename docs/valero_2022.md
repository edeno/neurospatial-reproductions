# Valero et al. (2022): mouse CA1 on a linear track, filmed from above

What was recorded, the conversions and the pitfalls are on the
[dataset page](https://edeno.github.io/neurospatial/datasets/valero_2022/).

## Worked result

**Status: not possible yet.**

The finding to reproduce: most CA1 pyramidal neurons on the track are place
cells. The paper: "With a standard definition of "place field" (materials and
methods) (18), more than half of the pyramidal neurons were classified as place
cells [73% and 71% of light-responsive and nonresponsive neurons, respectively
...]" (main text, the paragraph on place cells; fig. S11).

Three things are missing:

1. The place-field definition is in the paper's Materials and methods, in the
   Supplementary Materials, which were not read.
2. The share is of pyramidal neurons, and the file's units table holds no cell
   type (`clu_id` and `unit_name` only).
3. Each track session interleaves "three blocks of 10 baseline runs" with "two
   blocks of 40 to 50 stimulation runs" (main text), where light unmasks place
   fields in non-place cells, the paper's own finding. The default file holds
   no stimulation times (its stimulus group is empty, as in 26 of the 28
   files), so its baseline runs cannot be told apart.

Source: Valero et al. 2022, Science 375, 570-574, main text (author
manuscript, PMC9632609).
