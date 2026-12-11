---
id: tic-60649942-warm-giant-candidate-hendrik
name: TIC 60649942 b (candidate)
batch_count: null
short_description: A 1.1 per cent dip every 20.37 days on a G star, three TESS transits; giant-planet candidate, not confirmed
subtitle: TESS QLP + TESS-SPOC + own TESScut photometry · P = 20.3705 d · 3 transits · Rp about 1.6 Rjup if on target
claim: 'TIC 60649942 (Tmag 12.08, Teff 5690 K, 1.55 Rsun in TIC 8.2) shows three flat-bottomed transits of 1.10 to 1.18 per cent depth and 5.2 to 5.7 h duration at BTJD 2799.626, 2819.997 (sector 55) and 3553.336 (sector 82), consistent with one period P = 20.37054 d (37 cycles between sectors 55 and 82; P/2 to P/5 excluded by data without a dip). The dips are seen in TESS QLP, TESS-SPOC (sector 55) and our own TESScut aperture photometry, and difference images centre on the star (0.1 to 0.2 px). No secondary eclipse is seen (< 3 sigma at phase 0.5). The star is not in the TOI, CTOI, NASA Exoplanet Archive or Skydex lists and has no SIMBAD object type (checked 2026-12-11). If on target and undiluted the companion is about 1.6 Rjup: a warm giant planet candidate; a low-mass star or brown dwarf of that size and a blend are not excluded.'
claim_type: new discovery
status: candidate
kind: transiting planet candidate
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-11'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 120
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/tic-60649942-warm-giant-candidate-hendrik/tic-60649942-warm-giant-candidate-hendrik.webp
  figure_caption: 'Top: the three transits, 30-minute bins, from TESS QLP (black), TESS-SPOC PDCSAP (blue, sector 55 only, offset -25 ppt) and our own 3x3-pixel TESScut photometry (green, offset -50 ppt). The second sector-55 transit falls partly into a TESS-SPOC gap. Bottom: difference images (out of transit minus in transit), + marks the star.'
coords:
  ra_deg: 329.530968
  dec_deg: 14.878586
  epoch_mjd: 57388.0
identifiers:
- TIC 60649942
- Gaia DR3 1768638601593132032
- 2MASS J21580741+1452427
- UCAC4 525-145147
summary_rows:
- label: period
  value: 20.37054 d
  dim: straight line through 3 transit mid-times, residuals < 2 min; no formal error
- label: mid-transit
  value: BTJD 2799.6257
- label: depth
  value: 11.4, 11.8 and 11.0 ppt
  dim: trapezoid fits per transit, +- 0.4, 0.6, 0.3 ppt; QLP SAP, not corrected for dilution (TIC contamination ratio 0.008)
- label: duration
  value: 5.6, 5.2 and 5.6 h
  dim: first to last contact; flat-bottom fraction T23/T14 0.63 to 0.74
- label: host
  value: Tmag 12.08, G 12.54, Teff 5690 K, 1.55 Rsun, log g 4.06 (TIC 8.2)
  dim: slightly evolved G star
- label: size if on target and undiluted
  value: about 18 Rearth = 1.6 Rjup
  dim: sqrt(depth) x TIC radius, about +-15 per cent from the stellar radius alone
- label: secondary eclipse
  value: none above 3 sigma
  dim: box of transit duration at phase 0.5
- label: second pipeline / own photometry
  value: TESS-SPOC 11.1 ppt (43 sigma, sector 55); own TESScut 11.2 and 11.7 ppt
- label: difference image
  value: 'on target in both sectors: centroid 0.17 and 0.06 px from the star'
- label: Gaia DR3
  value: RUWE 0.99, no NSS orbit, no variability class
- label: status
  value: giant-planet candidate; a stellar or brown-dwarf companion and a blend are not excluded
viewer_data:
  plot:
    mode: phase
    x_label: Hours from mid-transit (P = 20.37054 d)
    y_label: Relative flux (ppt)
    series:
    - label: TESS QLP sector 55, 30-minute bins
      style: points
      points:
      - - -11.652
        - 0.57
      - - -11.235
        - -1.15
      - - -10.735
        - 2.08
      - - -10.152
        - 0.97
      - - -9.652
        - -2.37
      - - -9.235
        - 0.41
      - - -8.652
        - 0.48
      - - -8.152
        - 0.01
      - - -7.652
        - -0.3
      - - -7.152
        - 1.39
      - - -6.068
        - -0.71
      - - -5.735
        - -0.5
      - - -5.235
        - -2.06
      - - -4.568
        - 0.69
      - - -3.651
        - -1.84
      - - -3.151
        - 0.35
      - - -2.651
        - -2.08
      - - -2.235
        - -6.9
      - - -1.651
        - -10.34
      - - -0.651
        - -13.12
      - - -0.235
        - -10.67
      - - 0.265
        - -11.44
      - - 0.849
        - -11.93
      - - 1.432
        - -10.85
      - - 1.849
        - -9.62
      - - 2.349
        - -6.67
      - - 2.765
        - 0.47
      - - 3.265
        - -1.2
      - - 3.849
        - 0.98
      - - 4.349
        - -0.7
      - - 4.849
        - 1.19
      - - 5.349
        - 0.28
      - - 5.849
        - 1.18
      - - 6.265
        - -1.12
      - - 7.849
        - -0.26
      - - 8.349
        - 0.44
      - - 8.849
        - 1.17
      - - 9.932
        - -1.99
      - - 10.349
        - 0.1
      - - 10.849
        - 0.97
      - - 11.266
        - -2.18
      - - -11.647
        - -1.64
      - - -11.064
        - 0.13
      - - -10.647
        - 1.3
      - - -10.147
        - 0.54
      - - -9.481
        - -2.08
      - - -9.064
        - 2.03
      - - -8.564
        - 1.28
      - - -8.064
        - -4.05
      - - -7.564
        - -0.14
      - - -7.147
        - -2.57
      - - -6.564
        - 1.65
      - - -6.064
        - 0.23
      - - -5.564
        - 0.46
      - - -4.647
        - 1.27
      - - -4.147
        - -1.48
      - - -3.064
        - 0.99
      - - -2.564
        - -0.92
      - - -2.064
        - -9.11
      - - -0.564
        - -14.97
      - - -0.064
        - -10.06
      - - 0.936
        - -12.95
      - - 1.519
        - -8.96
      - - 1.936
        - -11.93
      - - 2.436
        - -2.59
      - - 3.019
        - -1.16
      - - 3.436
        - -0.62
      - - 3.936
        - 1.05
    - label: TESS QLP sector 82, 30-minute bins
      style: points
      points:
      - - -11.781
        - 1.45
      - - -11.281
        - -0.41
      - - -10.781
        - -0.93
      - - -10.281
        - -0.04
      - - -9.781
        - 0.76
      - - -9.281
        - 0.98
      - - -8.781
        - -1.09
      - - -8.281
        - -0.17
      - - -7.781
        - -0.5
      - - -7.281
        - 0.88
      - - -6.781
        - -0.82
      - - -6.281
        - 2.34
      - - -5.781
        - -0.72
      - - -5.281
        - 1.97
      - - -4.781
        - -0.47
      - - -4.281
        - -0.08
      - - -3.781
        - -0.58
      - - -3.281
        - -0.37
      - - -2.781
        - 0.55
      - - -2.281
        - -6.04
      - - -1.781
        - -11.35
      - - -1.281
        - -11.17
      - - -0.781
        - -10.07
      - - -0.281
        - -11.63
      - - 0.219
        - -11.39
      - - 0.719
        - -12.01
      - - 1.219
        - -11.52
      - - 1.719
        - -9.19
      - - 2.219
        - -6.54
      - - 2.719
        - -0.98
      - - 3.219
        - 0.26
      - - 3.719
        - 0.72
      - - 4.219
        - -0.4
      - - 4.719
        - -0.05
      - - 5.219
        - -0.59
      - - 5.719
        - 0.03
      - - 6.219
        - -0.29
      - - 6.719
        - 1.14
      - - 7.219
        - -1.39
      - - 7.719
        - 0.32
      - - 8.219
        - 0.4
      - - 8.719
        - 0.24
      - - 9.219
        - -0.47
      - - 9.719
        - -0.17
      - - 10.219
        - 0.55
      - - 10.719
        - 0.04
      - - 11.219
        - 0.03
      - - 11.719
        - -0.43
reproduce:
  command: python3 findings/code/tic-60649942-warm-giant-candidate-hendrik/skfig.py 60649942 out_assets out_code tic-60649942-warm-giant-candidate-hendrik "[[55,2799.6257,5.6],[55,2819.9974,5.2],[82,3553.3358,5.6]]" 20.37054
  files:
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/transit_data.csv
    label: Light-curve points plotted on this page (QLP, TESS-SPOC, own TESScut photometry)
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/candidate.json
    label: Transit fits, ephemeris, period aliases, pixel tests, known-object checks, search counts, injection recovery and TOI recovery
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/search.py
    label: 'Search core: binning, 1-day median detrending, box search 1-14 h, event metrics, injection'
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/search_qlp.py
    label: Streamed search over QLP light curves from the public AWS bucket
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/analyze.py
    label: Automatic cuts, common-mode clusters, mirrored-flux control, injection and TOI-recovery tables
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/toi_recall_qlp.py
    label: Blind recovery of known TOIs with the same pipeline
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/vet.py
    label: Second-source light curves, TESScut own photometry and difference image, Gaia cone
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/vet_run.py
    label: Per-event vetting driver
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/classify.py
    label: Trapezoid fit, minimum period, same search in the second sector
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/duo.py
    label: 'Two-transit analysis: depth comparison, allowed periods, secondary eclipse'
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/known.py
    label: ExoFOP, TOI/CTOI, NASA Exoplanet Archive, Gaia DR3 and Skydex lookups
  - path: findings/code/tic-60649942-warm-giant-candidate-hendrik/skfig.py
    label: Makes the figure and transit_data.csv
  repo: null
  data_inputs: TESS QLP and TESS-SPOC FFI light curves from s3://stpubdata/mast/hlsp/ (HTTPS, no login); TESScut cutouts from mast.stsci.edu/tesscut
credit:
  observed_by: NASA TESS mission
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic) as AI research assistant
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
data:
  survey: NASA TESS (FFI)
  release: QLP (Huang et al. 2020) sectors 55 and 82; TESS-SPOC FFI (Caldwell et al. 2020) sector 55
  usage_rules: Public MAST HLSP data; cite TESS, QLP and TESS-SPOC.
known_check:
  date: '2026-12-11'
  sources:
  - 'ExoFOP target page (JSON): no TOI, no CTOI, no confirmed planet, no follow-up imaging, spectroscopy or time series, no files'
  - 'ExoFOP TOI list (8183 rows) and CTOI list (5139 rows), 60 arcsec: no match'
  - 'NASA Exoplanet Archive pscomppars, 60 arcsec: no match'
  - 'SIMBAD (simbad.cfa.harvard.edu TAP, query path verified on SS Cyg): no object within 60 arcsec'
  - 'Gaia DR3: RUWE 0.99, non_single_star 0, no nss_two_body_orbit, vari_classifier_result or vari_eclipsing_binary entry'
  - 'Planet Hunters TESS: published candidates are on the CTOI list (no match); the VizieR tables were not reachable'
  - 'Skydex (macrogrants/skydex) main at 5fcf38aa (2026-12-11 14:14 UTC) and all 372 pull-request heads: no match for the TIC, Gaia ID or coordinates'
  - 'NOT checked: AAVSO VSX (CDS VizieR blocked, AAVSO API behind Cloudflare, the CfA VizieR mirror returned nothing even for the SS Cyg control), MAST TCE lists, literature search, ground-based surveys (WASP, HATNet, KELT, ZTF light curves)'
  result: Not in any planet-candidate list checked; no SIMBAD type; Gaia shows no sign of binarity.
reported_to: not yet
---

## Evidence
- Found in a blind single-event search of 502,409 TESS QLP light curves from the newest northern sectors (82 to 86 and the northern half of 91 and 92). The search used stars seen in only one or two QLP sectors, with Tmag 12 to 13.5. The event in sector 82 passed all automatic cuts at box SNR 31. The same search run on the star's only other QLP sector (55) found two more events of the same depth 20.37 d apart.
- All three transits have the same depth within 0.8 sigma and the same duration within the errors. They have flat bottoms (T23/T14 0.63 to 0.74).
- The 733.7 d between the second sector-55 transit and the sector-82 transit is 36 x 20.3708 d. The three mid-times lie on one line within 2 minutes. Periods of P/2 to P/5 would put transits into data that show no dip.
- Independent photometry: TESS-SPOC PDCSAP shows the first transit at 43 sigma. Our own 3x3-pixel TESScut photometry, with its own background, shows all three. Difference images are centred on the star within 0.2 px (4 arcsec) in both sectors.
- No secondary eclipse above 3 sigma at phase 0.5. The nearest momentum dump is 23 h from the sector-82 transit. Common-mode check: the event time is not among the times where many stars dip at once.
- The only Gaia DR3 neighbour bright enough to cause an 11 ppt dip (if fully eclipsed) is 50 arcsec away (G 16.8, 4.3 mag fainter). It lies outside the difference-image peak.

## Measured
- Position (TIC/Gaia DR3, J2000, epoch 2016.0): RA 329.530968, Dec +14.878586. Ecliptic latitude +25.5 deg.
- Transit mid-times BTJD (BJD - 2457000): 2799.6257 (S55), 2819.9974 (S55), 3553.3358 (S82).
- Depths from trapezoid fits to QLP SAP: 11.4 +- 0.4, 11.8 +- 0.6, 11.0 +- 0.3 ppt. Durations: 5.66, 5.21, 5.56 h.
- Ephemeris: T0 = BTJD 2799.6257, P = 20.37054 d (no formal error; residuals -1.6, +1.7, 0.0 min).
- Host from TIC 8.2: Tmag 12.08, Teff 5690 K, R 1.55 Rsun, log g 4.06, contamination ratio 0.008. Gaia DR3 parallax 1.93 mas (about 520 pc), RUWE 0.99.

## Inferred
- Radius if the signal is on the star and undiluted: sqrt(depth) x R* = about 18 Rearth (1.6 Rjup). The error is about +-15 per cent from the stellar radius alone. That is large for a planet around a G subgiant but within the range of inflated warm Jupiters. A late-M dwarf or brown dwarf has the same radius.
- For a central transit at P = 20.37 d around this star (mass about 1.0 Msun from log g), the expected duration is about 7.7 h. The observed 5.6 h implies an impact parameter of about 0.7 for a circular orbit.

## Confidence
- Judgment call: moderate. That the signal is real, periodic and on this star is likely: three transits, three photometry sources, difference images on target. Whether the companion is a planet is open. The size alone (1.6 Rjup) does not separate a giant planet from a small star.

## Left out
- The search is sensitive only to deep events. Injected single transits of 4 to 10 ppt were recovered at 40 per cent in sectors 82 to 86, 10 to 20 ppt at 85 per cent. Smaller planets in this star sample were not searched effectively.
- The mirrored-flux control is not clean: flares, asteroid crossings and scattered light become dips when mirrored, and the control yields more events than the real data. The population of automatically selected events is therefore not significant. This candidate rests on the individual checks above, not on the search statistics.
- Known TOIs were recovered by the same pipeline at 81 per cent (expected single-transit SNR 10 to 20, n = 312) and 88 per cent (SNR > 20, n = 90).
- No high-resolution imaging, no spectra, no radial velocities. No limb-darkened fit and no Gaia DR4 epoch photometry were used.

## Open questions
- Radial velocities: a 1.6 Rjup planet at 20 d gives tens to a few hundred m/s, a stellar companion km/s.
- Next transits: BTJD 2799.6257 + n x 20.37054. The timing error grows by roughly 0.1 d per year, because the period has no formal error yet.
- High-resolution imaging to rule out a bound or background eclipsing binary within 4 arcsec.

## Reproduce
`python3 findings/code/tic-60649942-warm-giant-candidate-hendrik/skfig.py 60649942 out_assets out_code tic-60649942-warm-giant-candidate-hendrik "[[55,2799.6257,5.6],[55,2819.9974,5.2],[82,3553.3358,5.6]]" 20.37054` downloads the public light curves and TESScut cutouts and rebuilds the figure and transit_data.csv. The search pipeline is in the same folder (search_qlp.py, analyze.py, vet_run.py, classify.py, duo.py, known.py). Its counts are in candidate.json.

## Corrections
- 2026-12-11: first draft (not submitted).
