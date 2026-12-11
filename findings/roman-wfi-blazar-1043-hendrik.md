---
id: roman-wfi-blazar-1043-hendrik
name: "Roman WFI nuclear outburst 1043_42467 (blazar/AGN candidate)"
batch_count: 4
short_description: "A galaxy nucleus flared in all eight Roman filters in one day, plus three new Roman transients in the NEP field"
claim: "Candidates: an uncatalogued, probably radio-loud active nucleus (blazar/AGN candidate) at RA 294.79814 Dec +46.38084 that brightened by 0.78 mag (F062) to 0.29 mag (F213) on 2026-10-27 in all 8 Roman WFI filters, bluer when brighter, with a second maximum on 2026-11-06; plus three uncatalogued transients in Roman programme 1042 (S02 nuclear, S03 new, T05 fading). No spectra; types not determined."
claim_type: new discovery
status: candidate
kind: agn-variability-and-transient-candidates
moving: false
discoverer: "Hendrik (@Ginandstocks)"
discovered_date: "2026-12-10"
viewer: data-plot
images:
  cutout: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f087_diff.webp
  cutouts:
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f087_before.webp
    label: "1043_42467 · F087 · 2026-10-23 · quiescent"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f087_after.webp
    label: "1043_42467 · F087 · 2026-10-27 · outburst (−0.55 mag)"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f087_diff.webp
    label: "1043_42467 · F087 · 10-27 minus 10-23 · point source on nucleus"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f158_before.webp
    label: "1043_42467 · F158 · 2026-10-23"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f158_after.webp
    label: "1043_42467 · F158 · 2026-10-27 (−0.36 mag)"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/blazar_f158_diff.webp
    label: "1043_42467 · F158 · difference"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/S02_f062_before.webp
    label: "S02 · F062 · 2026-10-27 · before"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/S02_f062_after.webp
    label: "S02 · F062 · 2026-11-11 · nucleus brighter"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/S02_f062_diff.webp
    label: "S02 · F062 · difference"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/S03_f062_before.webp
    label: "S03 · F062 · 2026-11-18 + 12-01 · nothing"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/S03_f062_after.webp
    label: "S03 · F062 · 2026-12-06 · new"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/S03_f062_diff.webp
    label: "S03 · F062 · difference"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/T05_f062_before.webp
    label: "T05 · F062 · 2026-10-27 · bright"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/T05_f062_after.webp
    label: "T05 · F062 · 2026-11-11 · fainter"
  - src: findings/assets/roman-wfi-blazar-1043-hendrik/T05_f062_diff.webp
    label: "T05 · F062 · difference (negative = faded)"
  cutout_label: "Roman WFI L2 stamps, North up, East left; red circle = candidate position (before | after | difference)"
  fov_arcsec: 9
  survey: auto
  blink_surveys: []
  scale_label: "9\" across (1043_42467); 8.8\" (S02, S03, T05)"
coords:
  ra_deg: 294.79814
  dec_deg: 46.38084
  epoch_mjd: 61340.22
identifiers:
  - "Roman-1043-42467"
  - "AllWISE J193911.58+462251.7 (0.9\" from lead)"
  - "NVSS J193911+462251 (4.4\" from lead)"
  - "Roman-1042-S02"
  - "Roman-1042-S03"
  - "Roman-1042-T05"
summary_rows:
  - label: lead 1043_42467
    value: "RA 294.79814 · Dec +46.38084"
    dim: "nucleus of a compact galaxy · b = +13° · quiescent nuclear F087 20.4 / F158 19.2 AB (r = 0.4″)"
  - label: outburst 2026-10-27
    value: "−0.78 mag F062 … −0.29 mag F213"
    dim: "all 8 filters within 44 min · bluer when brighter · 2nd max 11-06 (−0.24 F062) · then ±0.1–0.2 mag"
  - label: counterparts
    value: "WISE AGN/blazar colours · NVSS radio 4.4″"
    dim: "AllWISE W1−W2 = 0.80 ± 0.06, W2−W3 = 2.97 · SIMBAD lists only the NVSS radio source · not in Milliquas, TNS · no Gaia DR3 star < 2.2″"
  - label: other candidates (1042)
    value: "S02 nuclear · S03 new · T05 fading"
    dim: "difference imaging over 648 slots · 14 h null test → 0 candidates · injection 97–99 % to 24.5 mag"
  - label: not new
    value: "1042 S01 = Skydex roman-wfi-transients-hendrik F"
    dim: "independent rediscovery by a second pipeline; not claimed again"
  - label: not done
    value: "no spectrum, no redshift"
    dim: "blazar vs. AGN flare vs. TDE vs. foreground flare not separated · radio offset 4.4″"
viewer_data:
  export_pill: "1043_42467 · Roman WFI nuclear light curve in 8 filters, 2026-10-18 to 2026-12-06"
  plot:
    mode: timeseries
    x_label: "Days since 2026-10-18 00:00 UTC"
    y_label: "Nuclear Δmag vs. own median (r = 0.4″; negative = brighter)"
    invert_y: true
    x_min: -1
    x_max: 51
    y_min: -0.85
    y_max: 0.25
    legend_pos: bottom-right
    annotations:
    - x: 9.2
      y: -0.82
      text: "2026-10-27 outburst"
      align: left
      color: '#2563eb'
    - x: 19.3
      y: -0.30
      text: "2nd max 11-06"
      align: center
      color: '#6b7280'
    series:
    - label: "F062"
      color: '#2563eb'
      style: line+points
      points: [[0.387, 0.124], [5.924, 0.16], [9.218, -0.779], [13.849, -0.167], [19.042, -0.24], [19.615, -0.187], [24.885, 0.145], [28.31, -0.123], [31.817, -0.0], [43.912, 0.058], [49.503, 0.184]]
    - label: "F087"
      color: '#0891b2'
      style: line+points
      points: [[0.412, 0.086], [5.95, 0.132], [9.244, -0.553], [13.876, -0.105], [19.069, -0.183], [19.642, -0.19], [24.913, 0.089], [28.337, -0.094], [31.843, -0.0], [43.938, 0.006], [49.529, 0.108]]
    - label: "F106"
      color: '#059669'
      style: line+points
      points: [[0.392, 0.084], [5.928, 0.13], [9.223, -0.439], [13.855, -0.096], [19.047, -0.158], [19.62, -0.14], [24.89, 0.07], [28.315, -0.074], [31.822, -0.0], [43.917, 0.016], [49.508, 0.115]]
    - label: "F129"
      color: '#65a30d'
      style: line+points
      points: [[0.396, 0.075], [5.933, 0.113], [9.227, -0.406], [13.859, -0.094], [19.051, -0.184], [19.624, -0.139], [24.895, 0.057], [28.319, -0.06], [31.826, -0.0], [43.922, 0.016], [49.512, 0.107]]
    - label: "F146"
      color: '#ca8a04'
      style: line+points
      points: [[0.408, 0.076], [5.946, 0.12], [9.24, -0.394], [13.872, -0.1], [19.065, -0.167], [19.637, -0.146], [24.908, 0.056], [28.333, -0.06], [31.839, -0.0], [43.934, 0.001], [49.525, 0.111]]
    - label: "F158"
      color: '#d97706'
      style: line+points
      points: [[0.4, 0.09], [5.938, 0.121], [9.232, -0.363], [13.863, -0.074], [19.056, -0.157], [19.629, -0.126], [24.899, 0.055], [28.324, -0.055], [31.831, 0.0], [43.926, -0.0], [49.517, 0.113]]
    - label: "F184"
      color: '#dc2626'
      style: line+points
      points: [[0.404, 0.083], [5.942, 0.125], [9.236, -0.329], [13.868, -0.081], [19.06, -0.16], [19.633, -0.133], [24.903, 0.037], [28.328, -0.045], [31.835, -0.0], [43.93, 0.002], [49.521, 0.104]]
    - label: "F213"
      color: '#9333ea'
      style: line+points
      points: [[0.417, 0.112], [5.955, 0.169], [9.249, -0.289], [9.251, -0.284], [13.881, -0.042], [19.074, -0.126], [19.647, -0.098], [24.92, 0.075], [28.341, -0.025], [31.848, 0.026], [43.943, 0.035], [49.533, 0.141]]
reproduce:
  command: "python3 findings/code/roman-wfi-blazar-1043-hendrik/build_tables.py"
  files:
    - path: findings/code/roman-wfi-blazar-1043-hendrik/catalog.csv
      label: "Lead plus S02, S03, T05: positions, filters, change, confidence"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/lightcurve_blazar_1043_42467.csv
      label: "Nuclear light curve of 1043_42467, all 8 filters, every visit"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/build_tables.py
      label: "Rebuilds tables, plot points and lead catalogue lookups from raw_results/ (stdlib, offline)"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/README.md
      label: "Reproduction notes, pipeline order, what is missing"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/tools_new_fields/diffpipe.py
      label: "1042 difference-imaging pipeline incl. fake injection"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/tools_new_fields/nf_group.py
      label: "Clustering, 14 h null test, completeness"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/raw_results/blackholes_result.json
      label: "1043 nuclear-variability search: candidate, funnel, swapped-epoch control, injection (German notes)"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/raw_results/new_fields_result.json
      label: "1042 candidates and rejected clusters (German notes)"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/known_checks/blazar_catalog_lookups.json
      label: "SIMBAD / NED / Milliquas / TNS / Gaia / Skydex results for the lead"
    - path: findings/code/roman-wfi-blazar-1043-hendrik/known_checks/tns_new_fields.json
      label: "TNS 1′ cones for the 1042 candidates incl. SN 2011fe canary"
  repo: null
  data_inputs: "Public NASA Roman WFI data from s3://stpubdata/roman/public/ (HTTPS https://stpubdata.s3.amazonaws.com/): L4 per-exposure source catalogues of programme 1043 and L2 *_cal.asdf images of programmes 1043 and 1042, 2026-10-18 to 2026-12-06."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument (public early-mission data, programmes 1043 and 1042)"
  measured_by: "Hendrik (@Ginandstocks) with Claude (Anthropic) as AI research assistant"
  found_by: "Hendrik (@Ginandstocks) with Claude (Anthropic)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Public MAST/STScI S3 archive, Level-2 calibrated exposures and Level-4 exposure catalogues, as of 2026-12-10"
  usage_rules: "Public NASA archive data; no proprietary period."
known_check:
  date: "2026-12-11"
  sources:
    - "Lead (2026-12-10): SIMBAD 10″ (Harvard mirror; CDS main server unreachable), NED (NVSS and WISEA counterparts, no redshift), Milliquas VII/294 10″ (VizieR CfA mirror, canary 3C 273), TNS 1′ (canary SN 2011fe), Gaia DR3 (ESA TAP), local Skydex copy"
    - "S02, S03, T05 (2026-12-11 00:36 UTC): TNS 1′ cones (canary SN 2011fe returned), Skydex findings/*.md 1′ (repo state 2026-12-10)"
    - "scripts/check_finding.py on 2026-12-11 (SIMBAD, NED, Gaia DR3/DR4, VSX, ALeRCE/ZTF, NASA Exoplanet Archive) for the lead; Skydex internal dedup over 103 findings: 0 matches"
  result: "Lead: SIMBAD (Harvard mirror, 2026-12-10, 10″) returned nothing; the skydex checker on 2026-12-11 finds in SIMBAD only the radio source NVSS J193911+462251 (5.6″ at SIMBAD position, type Rad, no AGN classification) and an unrelated 2MASS star at 21.8″. No Milliquas entry within 10″, no TNS object within 1′, no Gaia DR3 star within 2.2″ (nearest G = 20.17 at 14.2″); no VSX variable within 20″, no ALeRCE/ZTF object within 15″; NED lists only NVSS J193911+462251 (4.4″) and WISEA J193911.58+462251.7 (0.9″), no redshift. S02, S03, T05: 0 TNS objects within 1′, no Skydex entry within 1′. S01 of the same 1042 search coincides (0.1″) with candidate F of Skydex roman-wfi-transients-hendrik and is not claimed here."
reported_to: "not yet"
---

## Evidence
**Lead object 1043_42467 (programme 1043, 294.79814 +46.38084).**
- **Simultaneous change in all 8 filters.** On 2026-10-27 between 05:14 and 05:58 UTC the nuclear flux (r = 0.4″ aperture on the L4 exposure catalogues) was brighter than the object's own median in every filter: F062 −0.78, F087 −0.55, F106 −0.44, F129 −0.41, F146 −0.39, F158 −0.36, F184 −0.33, F213 −0.29 mag. The amplitude falls steadily with wavelength (bluer when brighter). Four days earlier (10-23) and four days later (10-31) the nucleus was near normal.
- **Repeatable within a visit.** Each visit has 4 exposures; their scatter is < 2 %, and the outburst is present in both halves of the exposures and in both filter blocks (F158 at 05:31, F087 at 05:50).
- **Second maximum confirmed twice.** 2026-11-06: −0.24 mag (F062) in a visit at 01:01 and −0.19 mag at 14:46 UTC, 14 h apart, same sign in all filters.
- **Not a detector effect.** On 2026-11-11 two pointings put the object on different detectors (WFI08 and WFI07, PA 191° and 168°) and gave the same brightness; the variability is also seen on WFI07 afterwards. The difference image shows a point source exactly on the nucleus (DQ = 0, or 4 = jump flag, in the core).
- **Control.** The whole search chain was rerun with the epoch labels randomly swapped per object and pointing. Real vs. control candidates at the end: 1043 14 vs. 3, 1084 6 vs. 0, 1042 1 vs. 0. Of the real hits only this object passed image inspection.
- **Counterparts.** AllWISE J193911.58+462251.7 lies 0.9″ away with W1−W2 = 0.80 ± 0.06 and W2−W3 = 2.97, in the AGN/blazar region of the WISE colour plane. NVSS J193911+462251 (1.4 GHz) lies 4.4″ away, within typical NVSS position errors for a faint source.

**Programme 1042 candidates (S02, S03, T05)** come from a separate difference-imaging search over all 648 slots (pointing × filter × detector, 2160 cal files, 9 days 2026-10-24 to 12-06). Each was seen at the same sky position on 4 different detector positions, in all exposures covering it, without DQ pixels nearby, away from bright stars, and point-like in all three filters.
- **Null test:** 2026-11-06 02 h vs. 16 h (14 h apart) through the same chain and the same vetting: **0 candidates**.
- **Injection:** artificial point sources (empirical PSF, 20.5–26.5 mag) inserted into the raw images before alignment on 6 of 18 detectors: recovered **97–99 % to 24.5 mag**, 91 % at 24.5–25.0, 64 % at 25.0–25.5, 15 % at 25.5–26.0 (≥ 2 exposures).
- **Independent rediscovery:** the same search found S01 (268.437716 +64.894932), 0.09″ from candidate F of Skydex `roman-wfi-transients-hendrik`, with consistent fluxes (F062 +4.19 µJy, 22.35 AB, on 12-06). This was found blind by a different code and is **not claimed again** here; it is a check that the pipeline works.

## Measured
Lead: Δmag relative to the median of all visits, nuclear aperture r = 0.4″, AB zero points per catalogue from an ensemble of bright sources. Quiescent nuclear aperture (10-23): F087 20.4, F158 19.2 AB; 10-27: F087 19.7, F158 18.7. The difference-image point source on 10-27 is F087 20.4, F158 19.8 AB. Full table: `lightcurve_blazar_1043_42467.csv` (11 visit days, 2026-10-18 to 12-06; the object is outside the pointings before 10-18).

| Date (UTC) | F062 | F087 | F106 | F129 | F146 | F158 | F184 | F213 |
|---|---|---|---|---|---|---|---|---|
| 10-18 | +0.12 | +0.09 | +0.08 | +0.08 | +0.08 | +0.09 | +0.08 | +0.11 |
| 10-23 | +0.16 | +0.13 | +0.13 | +0.11 | +0.12 | +0.12 | +0.13 | +0.17 |
| **10-27** | **−0.78** | **−0.55** | **−0.44** | **−0.41** | **−0.39** | **−0.36** | **−0.33** | **−0.29** |
| 10-31 | −0.17 | −0.11 | −0.10 | −0.09 | −0.10 | −0.07 | −0.08 | −0.04 |
| 11-06 01 h | −0.24 | −0.18 | −0.16 | −0.18 | −0.17 | −0.16 | −0.16 | −0.13 |
| 11-06 15 h | −0.19 | −0.19 | −0.14 | −0.14 | −0.15 | −0.13 | −0.13 | −0.10 |
| 11-11 | +0.15 | +0.09 | +0.07 | +0.06 | +0.06 | +0.06 | +0.04 | +0.08 |
| 11-15 | −0.12 | −0.09 | −0.07 | −0.06 | −0.06 | −0.06 | −0.05 | −0.03 |
| 11-18 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | +0.03 |
| 11-30 | +0.06 | +0.01 | +0.02 | +0.02 | 0.00 | 0.00 | 0.00 | +0.04 |
| 12-06 | +0.18 | +0.11 | +0.12 | +0.11 | +0.11 | +0.11 | +0.10 | +0.14 |

F062 time-lapse difference S/N (per-day median, reference = 10-18/10-23): 271.7 on 10-27, 78.0 on 10-31, 114.8 on 11-06.

1042 candidates (difference flux relative to the slot median, r = 3 px, 4 exposures unless noted):

| ID | RA, Dec (deg) | Change | Key numbers |
|---|---|---|---|
| **S02** | 268.073011, +64.907838 | nucleus of a compact galaxy brightened | rise from ~10-31, maximum ~11-15/18, fading to 12-06; F062 +2.94 ± 0.20 µJy (22.73 AB) on 11-18; F146 +2.96 ± 0.25 (22.72), F184 +2.20 ± 0.48 (23.04) on 11-11; F062 S/N 8.8 → 19.8 → 9.6 (11-06 … 12-06) |
| **S03** | 268.016941, +64.704163 | new point source ~1″ south of a small galaxy | nothing 10-24 to 11-30 (8 epochs, |S/N| < 1.1); 12-06: F062 +1.79 ± 0.11 µJy (23.27 AB), F146 +1.28 ± 0.11 (23.63), F184 +1.01 ± 0.36 (23.89); F062 S/N 27.9 |
| **T05** | 268.760002, +64.783428 | point source at the end of an elongated galaxy, fading | F062 falls monotonically 10-24 → 12-06; −3.15 ± 0.34 µJy (change ≙ 22.66 AB) between 10-27 and 11-11 (2 exposures each), −4.4 µJy by 12-06 (single exposure); F062 S/N vs. 12-06: 25.7, 25.4, 19.3, 16.3, 7.6 … ; F146/F184 no clear trend |

Limits of the 1042 search (median, 1.06 deg² with ≥ 2 epochs): no further change brighter than ≈ 24.2 (F062), 24.7 (F146), 23.2 (F184) mag at S/N 12.

## Inferred
- **1043_42467:** most likely a radio-loud AGN, probably a blazar. Arguments: a one-day, strongly chromatic (bluer-when-brighter) outburst followed by weeks of ±0.1–0.2 mag flickering; WISE colours in the AGN/blazar region; a NVSS radio source 4.4″ away. Alternatives we cannot exclude without a spectrum: a flare of a foreground star or cataclysmic variable superposed on the galaxy (b = +13°; against it: extended host, weeks of variability rather than a single flare, WISE/radio counterparts), or a tidal disruption event (against it: the fast return to near-quiescence within 4 days and the later flickering). No redshift is known, so no luminosity is derived.
- **S02:** a nuclear transient: supernova close to the nucleus, TDE or AGN flare; three filters and 44 days do not separate these.
- **S03:** probably a young supernova next to a small galaxy (one epoch only).
- **T05:** a supernova past maximum before 10-24, or a blue variable nucleus.

## Confidence
Judgment calls, not computed probabilities. **1043_42467:** variability real: high; AGN/blazar nature: probable, without spectrum. **S02:** high that the nucleus varied, nature open. **S03:** medium-high (one epoch, but 3 filters × 4 pointings on 4 detectors). **T05:** high that the fade is real, nature open. For the 1042 search the 14 h null test gave 0 candidates after vetting; for the 1043 nuclear search the swapped-epoch control left 3 of 14 hits before image inspection, and fake injection gives 50 % recovery only for one-day nuclear outbursts of a factor of 2 (+30 %: 25 %), so that search is far from complete.

## Left out
- **1042 S01** = candidate F of `roman-wfi-transients-hendrik` (0.09″): rediscovery only, not claimed.
- **1042 S08** (268.438648 +64.658151), unconfirmed (one filter, one epoch), and the other single-filter/single-epoch hits, 21 clusters inconsistent between pointings (detector artefacts) and 17 subtraction residuals: rejected (`raw_results/new_fields_vet_all.txt`).
- Rejected nuclear-search hits in 1043/1042/1084/1087 (hot pixels, pointing-bound steps, stray light) are listed in `raw_results/blackholes_result.json` (`verworfen`).
- The bulge microlensing part of the same result file (programme 1054) is not part of this claim.
- Raw clusters below S/N 12 in 1042 were not vetted individually; halos of bright stars were excluded.

## Open questions
- An optical spectrum of 1043_42467 (redshift, broad lines or a featureless blazar continuum) would settle its nature. A VLASS/higher-resolution radio position would test whether the NVSS source really belongs to the nucleus (4.4″ offset).
- Further Roman visits of 1043 and 1042: does 1043_42467 flare again; do S02 and T05 keep fading; is S03 a rising supernova?
- Optical survey light curves (ZTF/Rubin) of 1043_42467 before 2026-10, if any cover it.

## Reproduce
`findings/code/roman-wfi-blazar-1043-hendrik/README.md` lists files and pipeline order. `build_tables.py` rebuilds the light-curve table, the plot points, the catalogue and the lead's catalogue lookups offline from `raw_results/` (original result files, German notes). The 1042 difference-imaging pipeline (`tools_new_fields/`) reads the public cal files by HTTPS range request from `stpubdata.s3.amazonaws.com`. The scripts of the 1043 nuclear-variability search were not kept as standalone files; its method, counts, control and injection are recorded in `raw_results/blackholes_result.json`.

## Corrections
- 2026-12-11: first posting.
