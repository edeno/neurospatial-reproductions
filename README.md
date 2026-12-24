# neurospatial-reproductions

Published results in spatial neuroscience, recomputed from open recordings with
[neurospatial](https://github.com/edeno/neurospatial).

neurospatial loads the recordings (`neurospatial.datasets`) and holds the
analysis methods. This repository holds what was done with them: each paper's
result, the criterion fixed before the run, what we got, and what could not be
matched. Attempts that failed are kept beside those that worked.

The numbers were last recomputed in full on 2026-12-04, with neurospatial
`094b6ec6e`. `pyproject.toml` pins a later commit, `f54bbd931`, which also
changed replay scoring, joint decoding and dataset loading. The numbers have not
been recomputed in full with it, so a `realdata` test that disagrees with its
record may be showing a real change.

## Results

- **Reproduced:** we matched a number (level A) or a finding (level B) of the paper.
- **Tested against chance:** our own analysis, with a pass mark fixed in advance,
  against the same analysis on data whose structure was broken on purpose. It is
  not a finding of the paper. *Not met* means it did not clear the mark.
- **Not possible yet:** the paper's result cannot be checked yet; the page says why.

| Dataset | Paper | Status |
| --- | --- | --- |
| [`bhattarai_2020`](docs/bhattarai_2020.md) | Bhattarai et al. (2020) | not possible yet; the paper's replay recipe on the archive's one LFP channel passes 37 candidates against the paper's 278 on the default set, and 11 judged replay (29.7%) only just clears its sanity check (27.3% at the 95th percentile with permuted cells); planted replay is judged 18.6% of the time, so this is no rate of replay; the complex-spike rule gives the paper's 648 of 698 units |
| [`carey_2019`](docs/carey_2019.md) | Carey et al. (2019) | tested against chance, **not met**: on the route of the paper's code, 40 sequences on 1,328 candidates against a null 95th percentile of 60.2, with 6.2% of planted replay found, so it cannot show whether these events hold replay. Detection matches: our score matches the paper's stored score (r = 0.9999997); 73.5% and 91.6% agreement with its 1,654 events, 98.6% and 97.2% with its speed and theta |
| [`comrie_2026`](docs/comrie_2026.md) | Comrie et al. (2026) | tested against chance, not a paper finding |
| [`diba_2007`](docs/diba_2007.md) | Diba & Buzsáki (2007) | not possible yet; hc-3 holds no positions, so one session is analysed: 89.1% of significant reverse events after the run (paper 85%) but 60.0% of forward events before it (paper 95%, p = 0.18), with the paper's template rule and significance cut, both set after the first results were seen (59.3% to 62.5% under the earlier readings), and with hc-3's units the significant events are not significantly more than chance; Diba's own sorting of the same session restores the excess (19.1% significant) but not the forward share (48.6%) |
| [`forli_2025`](docs/forli_2025.md) | Forli et al. (2025) | not possible yet; a 3-D attempt did not reproduce the paper (15.2% of flight-active units tuned against 71%), and our own 3-D decode of its ripple events failed its sanity check, with 0.3% of planted replay judged |
| [`gardner_2022`](docs/gardner_2022.md) | Gardner et al. (2022) | not possible yet |
| [`grieves_2020`](docs/grieves_2020.md) | Grieves et al. (2020) | not possible yet |
| [`grosmark_2016`](docs/grosmark_2016.md) | Grosmark and Buzsáki (2016) | reproduced (level B) |
| [`huszar_2022`](docs/huszar_2022.md) | Huszár et al. (2022) | tested against chance of our own analysis, not the paper's: 5 of 20 awake ripple candidates are judged trajectories, none in 40 shifted-spike draws (20 candidates give no rate, a null of zeros cannot show calibration, and this judge passes 8.7% of planted replay) |
| [`huszar_2026`](docs/huszar_2026.md) | Huszár et al. (2026) | not possible yet |
| [`igata_2021`](docs/igata_2021.md) | Igata et al. (2021) | not possible yet; nothing is presented as replay: on the default session the candidate events do not stand out from a shifted-spike baseline, and `IGATA_2021` judges none of the 596 events that pass it over four rats' sessions, which says little since it judges 0.7% of planted replay. Trials to the learning point match the paper (25.8 +/- 9.1 against 26 +/- 9) |
| [`kanter_2025`](docs/kanter_2025.md) | Kanter et al. (2025) | not possible yet |
| [`olafsdottir_2016`](docs/olafsdottir_2016.md) | Ólafsdóttir et al. (2016) | not possible yet: on the default day 61.5% of the rest's candidate events are judged replay with the line fit of the paper's own code (60.9% as first run, before the preset followed it) against the paper's pooled 41.7% (a band of 31.7% to 51.7% fixed beforehand), and a port of that code gives the same verdict on 29 of 30 of them; the paper gives no share per session. All of its replay is from the rest. Awake replay at the track's corners (Ólafsdóttir et al. 2017, `AWAKE_RESULT`): not possible yet, the band of 28.1% to 48.1% fixed beforehand is met only by readings made after earlier ones were seen: 29.8% as first run (20 cm fields), 26.6% with 40 cm fields, 34.1% with the paper's shuffle count and 38.7% (218 of 563) with the Barry lab's speed |
| [`peyrache_2015`](docs/peyrache_2015.md) | Peyrache et al. (2015) | reproduced (level A) |
| [`peyrache_rsc`](docs/peyrache_rsc.md) | Peyrache lab | not possible yet |
| [`pfeiffer_2013`](docs/pfeiffer_2013.md) | Pfeiffer & Foster (2013) | not possible yet; `PFEIFFER_FOSTER_2015` agrees with Pfeiffer's own labels on 83.9% of his 322 windows, kappa 0.610, meeting the criterion fixed beforehand (80%, 0.6), with place fields made as his collaborators' code makes them (rate divided, floored at 0.01 Hz, then smoothed with a 4 cm Gaussian); not counted as reproduced, because that reading was chosen after others were seen: the run fixed beforehand gave 82.0%, kappa 0.569, and kappa runs 0.569 to 0.624 across eleven readings of the place fields; all 44 he labels and it rejects decode here to paths shorter than 80 cm |
| [`sargolini_2006`](docs/sargolini_2006.md) | Sargolini et al. (2006) | not possible yet |
| [`shin_2019`](docs/shin_2019.md) | Shin et al. (2019) | not possible yet; the paper's per-visit counts on its six rats meet four of six marks fixed before the run: 11.51 s of immobility, 7.93 SWRs and 1.38 replay events per visit (paper 10.3, 7.3, 0.9) and 87.0% of visits with two or more SWRs (85.7%), but 3.65 candidates per visit (2.3) and 72.1% of visits with two or more (53.4%). The first run met five; its visit rule and place-cell peak were corrected after that result was seen. The second also met four; its templates (now correct trials, well to well) and shuffle count (now ties not counted, as the lab's code) were changed after it was seen. The beam times, interneuron labels and ripple tetrodes the paper used are not in the files |
| [`shipley_2026`](docs/shipley_2026.md) | Shipley et al. (2026) | not possible yet |
| [`tirole_2022`](docs/tirole_2022.md) | Tirole et al. (2022) | reproduced (level A): Fig. 3A RUN regression B = 0.0538, R² = 0.464 over 225 stable cells against the paper's 0.05 and 0.41 (the authors' code on the same files: 0.0502, 0.430). Against that code's output: the paper's detector finds 99.96% of its candidates with the file's speed (80.4% with the recording's), and `TIROLE_2022` finds 90.6% of its significant replays; 95.5% of ours are among them |
| [`valero_2022`](docs/valero_2022.md) | Valero et al. (2022) | not possible yet |
| [`vollan_2025`](docs/vollan_2025.md) | Vollan et al. (2025) | not possible yet; module grid scores match the authors' for modules 1 and 2, not module 3 (0.185 against 0.685) |

## Layout

| Path | Holds |
| --- | --- |
| `src/neurospatial_reproductions/<dataset>.py` | the record: finding, quote, criterion, our value, what is unmatched |
| `docs/<dataset>.md` | the same, explained |
| `tests/test_<dataset>.py` | code that recomputes the record from the recordings |
| `tests/data/` | output of the authors' own code, run in Octave |
| `scripts/<dataset>/` | longer runs, and the harness for the authors' code |

## Run

```bash
uv sync
uv run pytest                                        # no downloads
uv run pytest -m realdata tests/test_tirole_2022_replay.py  # downloads recordings
```

`-m realdata` tests download recordings into `$NEUROSPATIAL_DATA_DIR`. All of
them together take hours, and `test_shin_2019.py` streams tens of GB.

## Moving to a newer neurospatial

1. Change `rev` in `pyproject.toml` and run `uv lock`.
2. Run the `realdata` tests.
3. For each number that moved, find the change in neurospatial that moved it.
   Then update the record and its page, and keep the earlier value with the reason.

A result that moves without an explanation is a possible bug in neurospatial:
report it there before changing the record.
