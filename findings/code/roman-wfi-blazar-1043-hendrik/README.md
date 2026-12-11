# roman-wfi-blazar-1043-hendrik: reproduction notes

Public NASA Roman WFI data (s3://stpubdata/roman/public/, HTTPS https://stpubdata.s3.amazonaws.com/), programmes 1043 and 1042, 2026-10-18 to 2026-12-06.

## Offline (seconds, stdlib only)
```bash
python3 findings/code/roman-wfi-blazar-1043-hendrik/build_tables.py
```
Rebuilds from `raw_results/`:
- `lightcurve_blazar_1043_42467.csv`: nuclear light curve of the lead object in all 8 filters (delta mag vs. the object's median, r = 0.4" nuclear aperture on L4 exposure catalogues)
- `plot_points_blazar.json`: the points shown in the viewer (x = days since 2026-10-18 00:00 UTC)
- `catalog.csv`: lead object plus S02, S03, T05
- `known_checks/blazar_catalog_lookups.json`: SIMBAD / NED / Milliquas / TNS / Gaia DR3 / Skydex results for the lead

## Files
| Path | Content |
|---|---|
| `raw_results/blackholes_result.json` | Original result file of the nuclear-variability search (German notes). The lead is the entry at RA 294.79814; funnel counts, swapped-epoch control and fake injection are under `hinweise.teil2_agn`. The file also contains the separate bulge microlensing search (not claimed here). |
| `raw_results/new_fields_result.json`, `new_fields_stats.json`, `new_fields_limits.json`, `new_fields_vet_all.txt` | Programme 1042 difference-imaging search: candidates, rejected clusters, injection completeness, 14 h null test, limiting magnitudes |
| `raw_results/S02/S03/T05_lichtkurve.csv` | Per-exposure difference photometry (µJy) of the 1042 candidates |
| `tools_new_fields/` | 1042 pipeline: `diffpipe.py` (per slot = pointing x filter x detector: background, WCS + centroid alignment, flux scaling, median reference of epochs with |dt| > 3 d, 1/f row/channel offsets, matched-filter S/N, fake injection), `nf_group.py` (clustering, null test, completeness), `nf_lc.py` (light curves), `nf_vet.py`/`nf_summ.py` (vetting), `nf_limits.py`, `nf_png.py`/`nf_fundseite.py` (stamps), `tns_check.py`, `skydex_match.py`, `make_result.py` |
| `known_checks/tns_new_fields.json` | TNS 1' cone results for the 1042 candidates incl. the SN 2011fe canary |

## Order (1042, full rerun; hours, needs network)
`footprints.py` -> `diffpipe.py` (all 648 slots, plus injection run) -> `nf_group.py` -> `nf_lc.py` -> `nf_summ.py` / `nf_vet.py` -> `nf_limits.py` -> `tns_check.py`, `skydex_match.py` -> `nf_png.py`, `nf_fundseite.py` -> `make_result.py`.
Cal files are read by HTTP range request (first ~76 MB of each `*_cal.asdf`, kept in RAM only).

## 1043 nuclear-variability search (`tools_blackholes/`)
See `tools_blackholes/README.md` for order and inputs: `agn/` (fetch, var, stats/comb incl. shuffled-epoch control, post/npt, inj, stamp, two_ep/nbcorr, ps/ps2, xm, final/final2, lc42467, lc42467_csv), `fundseite/` (stamps), `ergebnis/build_result.py`. Paths inside the scripts are relative: `./work` stands for the original scratch directory, `./roman-scan/...` for the layout of the original search repository.
`lc_1043_42467.csv`: all 89 points in 8 filters, nuclear-aperture (r = 0.4″) flux in µJy ± σ and Δmag ± σ (σ = max(scatter/√n, catalogue error), typically 0.006–0.016 mag; ~1 % zero-point systematic not included).

## Not included
- Raw images, catalogue caches and cutout arrays (size).
- Cutouts on the page are crops of our stamp PNGs (North up, East left; before | after | difference).
