---
id: tic-91638966-32d-candidate-hendrik
name: TIC 91638966 b (candidate)
batch_count: null
short_description: Three shallow TESS dips, years apart, on an F star; they fit one 32.2-day period. Sub-Saturn candidate, not confirmed
subtitle: TESS QLP + TGLC + TESS-SPOC + own TESScut photometry · P = 32.2273 d · 3 transits (S3, S30, S104) · Rp about 10 Rearth if on target
claim: 'TIC 91638966 (Tmag 12.53, Teff 6045 K, 1.48 Rsun in TIC 8.2) shows three 4 ppt dips of about 4.5 h at BTJD 1384.794 (sector 3), 2126.022 (sector 30) and 4188.572 (sector 104). The three mid-times
  fit one period P = 32.2273 d within 2 minutes (23 and 64 cycles apart). Periods P/2 to P/12 put transits into TESS data without a dip, and no longer period fits. Each dip is seen in two or three independent
  photometry sources (QLP, TGLC or TESS-SPOC, own TESScut photometry), with difference images on the star (0.2 to 0.35 px). No secondary eclipse is seen. The star is not in the TOI, CTOI, NASA Exoplanet
  Archive, Planet Hunters TESS, TESS EB, SIMBAD or Skydex lists (checked 2026-12-11). Each single dip is weak (box SNR 4 to 11), and the sector-3 dip, which fixes the period, is the weakest. If real, on
  target and undiluted, the companion is about 10 Rearth: a sub-Saturn candidate on a 32-day orbit.'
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
  figure: findings/assets/tic-91638966-32d-candidate-hendrik/tic-91638966-32d-candidate-hendrik.webp
  figure_caption: 'Top: the three dips, 30-minute bins, relative to each mid-time: TESS QLP (black), TGLC (red, sector 3), TESS-SPOC PDCSAP (blue, sector 30) and our own TESScut aperture photometry (green);
    sources offset by 8 ppt. Bottom: difference images (out of transit minus in transit, signal-to-noise), + marks the star. The sector-3 image is the noisiest.'
coords:
  ra_deg: 39.7296872
  dec_deg: -36.823204
  epoch_mjd: 57388.0
identifiers:
- TIC 91638966
- Gaia DR3 4953642797616088192
- 2MASS J02385512-3649234
- UCAC4 266-002708
- WISE J023855.14-364923.5
summary_rows:
- label: period
  value: 32.2273 d
  dim: straight line through 3 mid-times, formal error 0.0001 d, residuals +1.8, -0.6, +0.3 min
- label: mid-transit
  value: BTJD 1384.7937 +- 0.0035
- label: depth
  value: 4.2, 4.2 and 3.6 ppt
  dim: median of trapezoid fits over the photometry sources per dip; sources differ by up to 1 ppt; not corrected for dilution (TIC contamination ratio 0.0007)
- label: duration
  value: about 4.5 h
  dim: trapezoid fits 3.8 to 5.6 h; median 4.5 +- 1.0 h
- label: single-dip strength
  value: box SNR 4 to 11
  dim: 'S3: QLP 6.2, TGLC 9.0, own 4.4; S30: QLP 5.8, TESS-SPOC 11.0, own 7.6; S104: QLP 8.7, own 7.6'
- label: host
  value: Tmag 12.53, G 12.93, Teff 6045 K, 1.48 Rsun, 1.12 Msun (TIC 8.2)
  dim: F star, Gaia DR3 parallax 1.43 mas (about 700 pc)
- label: size if on target and undiluted
  value: about 10 Rearth = 0.9 Rjup
  dim: sqrt(depth) x TIC radius, +- 1.3 Rearth
- label: secondary eclipse
  value: 'none: -0.02 +- 0.16 ppt'
  dim: box of transit duration at phase 0.5, 7 measurements
- label: difference image
  value: 'on target in all three sectors: centroid 0.45, 0.21 and 0.20 px from the star'
- label: Gaia DR3
  value: RUWE 0.90, no NSS solution, no variability class
  dim: nearest Gaia source 76 arcsec away (G 13.7)
- label: status
  value: sub-Saturn candidate; the period rests on the weak sector-3 dip
viewer_data:
  plot:
    mode: phase
    x_label: Hours from mid-transit (P = 32.2273 d)
    y_label: Relative flux (ppt)
    series:
    - label: TESS QLP sector 3, 30-minute bins
      style: points
      points:
      - - -10.699
        - 0.78
      - - -10.199
        - 1.06
      - - -9.699
        - -0.0
      - - -9.199
        - -1.06
      - - -8.699
        - -1.48
      - - -8.199
        - 0.55
      - - -7.699
        - 1.5
      - - -6.699
        - 0.17
      - - -6.199
        - 1.86
      - - -5.699
        - 1.2
      - - -5.199
        - 0.13
      - - -4.699
        - 0.04
      - - -4.199
        - 1.55
      - - -3.699
        - -0.52
      - - -3.199
        - -1.35
      - - -2.699
        - -0.7
      - - -2.199
        - 0.01
      - - -1.699
        - -2.44
      - - -1.198
        - -2.9
      - - -0.698
        - -3.12
      - - -0.198
        - -4.65
      - - 0.302
        - -3.44
      - - 0.802
        - -3.18
      - - 1.302
        - -2.49
      - - 1.802
        - -2.21
      - - 2.302
        - -0.87
      - - 2.802
        - 2.34
      - - 3.302
        - 1.51
      - - 3.802
        - 1.4
      - - 4.302
        - -0.95
      - - 4.802
        - -0.27
      - - 5.302
        - 0.29
      - - 5.802
        - 1.21
      - - 6.302
        - -0.89
      - - 6.802
        - -1.72
      - - 7.302
        - -1.35
      - - 7.802
        - 1.61
      - - 8.302
        - 1.45
      - - 8.802
        - 1.13
      - - 9.802
        - -1.02
      - - 10.302
        - 1.26
      - - 10.802
        - -0.1
      - - 11.302
        - -0.69
      - - 11.802
        - 0.83
    - label: TESS QLP sector 30, 30-minute bins
      style: points
      points:
      - - -11.515
        - -0.6
      - - -11.015
        - 0.73
      - - -10.015
        - 0.51
      - - -9.515
        - -1.49
      - - -9.099
        - 0.03
      - - -8.515
        - -1.83
      - - -8.015
        - 0.25
      - - -7.515
        - -0.31
      - - -6.932
        - 0.08
      - - -6.515
        - 1.96
      - - -6.015
        - -2.09
      - - -5.515
        - -0.57
      - - -5.015
        - -0.89
      - - -4.432
        - -0.95
      - - -4.099
        - -1.93
      - - -3.515
        - 0.01
      - - -3.015
        - 1.66
      - - -2.515
        - 1.01
      - - -1.932
        - 0.62
      - - -1.515
        - -3.73
      - - -1.015
        - -2.94
      - - -0.015
        - -5.15
      - - 0.485
        - -2.62
      - - 0.901
        - -3.64
      - - 1.485
        - -4.63
      - - 1.985
        - 0.56
      - - 2.485
        - 1.45
      - - 2.985
        - 1.85
      - - 3.485
        - 2.87
      - - 3.985
        - 4.14
      - - 4.485
        - 1.44
      - - 4.901
        - 4.6
      - - 5.485
        - 4.18
      - - 5.985
        - -0.71
      - - 6.485
        - 0.34
      - - 6.985
        - 1.22
      - - 7.485
        - 1.96
      - - 7.901
        - 1.11
      - - 8.485
        - 1.8
      - - 8.985
        - 2.74
      - - 9.401
        - 4.66
      - - 9.985
        - 5.11
      - - 10.485
        - 5.27
      - - 11.068
        - 6.06
      - - 11.485
        - -2.22
      - - 11.985
        - 1.29
    - label: TESS QLP sector 104, 30-minute bins
      style: points
      points:
      - - -11.687
        - 0.88
      - - -11.194
        - 1.86
      - - -10.701
        - -0.71
      - - -10.194
        - -0.07
      - - -9.694
        - -0.96
      - - -9.194
        - 0.83
      - - -8.694
        - 1.4
      - - -8.194
        - 1.35
      - - -7.694
        - 0.4
      - - -7.187
        - -0.5
      - - -6.694
        - -0.04
      - - -6.194
        - -0.73
      - - -5.694
        - 1.87
      - - -5.194
        - 1.11
      - - -4.663
        - 0.2
      - - -4.194
        - -0.19
      - - -3.694
        - 1.18
      - - -3.194
        - 1.5
      - - -2.694
        - 0.66
      - - -2.194
        - 0.03
      - - -1.694
        - -3.77
      - - -1.194
        - -3.24
      - - -0.694
        - -3.59
      - - -0.194
        - -3.08
      - - 0.306
        - -3.66
      - - 0.806
        - -4.36
      - - 1.292
        - -3.3
      - - 1.806
        - -3.66
      - - 2.306
        - 0.3
      - - 2.806
        - -0.58
      - - 3.306
        - 0.39
      - - 3.806
        - 1.03
      - - 4.306
        - 1.68
      - - 4.806
        - -0.32
      - - 5.306
        - -0.33
      - - 5.806
        - 1.72
      - - 6.306
        - 1.38
      - - 6.806
        - 1.29
      - - 7.306
        - 0.76
      - - 7.806
        - 0.88
      - - 8.306
        - -0.52
      - - 8.806
        - 0.83
      - - 9.337
        - -0.96
      - - 9.806
        - 0.46
      - - 10.299
        - -1.16
      - - 10.806
        - -0.5
      - - 11.306
        - -0.79
      - - 11.827
        - 0.52
reproduce:
  command: python3 findings/code/tic-91638966-32d-candidate-hendrik/skfig.py out_assets out_code tic-91638966-32d-candidate-hendrik
  files:
  - path: findings/code/tic-91638966-32d-candidate-hendrik/transit_data.csv
    label: Light-curve points plotted in the figure (QLP, TGLC, TESS-SPOC, own TESScut photometry)
  - path: findings/code/tic-91638966-32d-candidate-hendrik/candidate.json
    label: Ephemeris, fits per dip and source, alias test, secondary eclipse, pixel and local differential tests, known-object checks, search counts, injection and TOI recovery
  - path: findings/code/tic-91638966-32d-candidate-hendrik/skfig.py
    label: Makes the figure and transit_data.csv from public MAST data
  - path: findings/code/tic-91638966-32d-candidate-hendrik/stsearch.py
    label: 'Search core: biweight detrending, box search 2-14 h, event metrics, injection'
  - path: findings/code/tic-91638966-32d-candidate-hendrik/run_sector.py
    label: Streamed search over all QLP light curves of a sector, with mirrored-flux control and injections
  - path: findings/code/tic-91638966-32d-candidate-hendrik/agg.py
    label: Common-mode time windows per camera/CCD and automatic cuts
  - path: findings/code/tic-91638966-32d-candidate-hendrik/calib.py
    label: Injection recovery and mirrored-flux control tables
  - path: findings/code/tic-91638966-32d-candidate-hendrik/recall.py
    label: Blind recovery of known TOIs
  - path: findings/code/tic-91638966-32d-candidate-hendrik/select_cands.py
    label: Single and double events per star, simultaneous events on neighbours
  - path: findings/code/tic-91638966-32d-candidate-hendrik/prefilter.py
    label: Pre-selection for vetting
  - path: findings/code/tic-91638966-32d-candidate-hendrik/fetch.py
    label: All QLP / TGLC / eleanor-lite / TESS-SPOC light curves of a star from MAST
  - path: findings/code/tic-91638966-32d-candidate-hendrik/vet.py
    label: Depth and SNR per source, further events in all sectors, plots
  - path: findings/code/tic-91638966-32d-candidate-hendrik/pixcheck.py
    label: TESScut difference image, centroid, momentum dumps, own photometry
  - path: findings/code/tic-91638966-32d-candidate-hendrik/vet_batch.py
    label: Batch vetting driver
  - path: findings/code/tic-91638966-32d-candidate-hendrik/summarize.py
    label: Vetting summary table
  - path: findings/code/tic-91638966-32d-candidate-hendrik/final_vet.py
    label: 'Final vetting: fits, secondary eclipse, odd/even, catalogues, asteroids'
  - path: findings/code/tic-91638966-32d-candidate-hendrik/fitcand.py
    label: Trapezoid fit with block bootstrap, radius
  - path: findings/code/tic-91638966-32d-candidate-hendrik/xmatch.py
    label: TOI, CTOI, NASA Exoplanet Archive, PHT, TESS EB, VSX and Gaia DR3 lookups
  - path: findings/code/tic-91638966-32d-candidate-hendrik/skydex.py
    label: Skydex lookup over main and pull-request heads
  - path: findings/code/tic-91638966-32d-candidate-hendrik/asteroid.py
    label: Asteroid check with JPL sb_ident and Horizons (observer TESS)
  repo: null
  data_inputs: TESS QLP, TGLC and TESS-SPOC FFI light curves from the MAST HLSP download API (no login); TESScut cutouts from mast.stsci.edu/tesscut; TIC 8 from s3://stpubdata/tess/public/hats/tic
credit:
  observed_by: NASA TESS mission
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic) as AI research assistant
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
data:
  survey: NASA TESS (FFI)
  release: QLP (Huang et al. 2020) sectors 3, 4, 30, 97 and 104; TGLC (Han & Brandt 2023) sector 3; TESS-SPOC FFI (Caldwell et al. 2020) sector 30
  usage_rules: Public MAST HLSP data; cite TESS, QLP, TGLC and TESS-SPOC.
known_check:
  date: '2026-12-11'
  sources:
  - 'ExoFOP target page (JSON): no TOI, no CTOI, no confirmed planet, no follow-up imaging, spectroscopy or time series, no files'
  - 'ExoFOP TOI list (8183 rows) and CTOI list (5139 rows), 42 arcsec: no match'
  - 'NASA Exoplanet Archive pscomppars, by TIC: no match'
  - 'Planet Hunters TESS: Eisner et al. 2021 table (arXiv 2011.13944) and PHT CTOIs: no match'
  - 'TESS EB catalogue (Prsa et al. 2022, VizieR J/ApJS/258/16 via CfA mirror): not listed'
  - 'SIMBAD (simbad.cfa.harvard.edu TAP, query path verified on SS Cyg): no object within 60 arcsec'
  - 'Gaia DR3: RUWE 0.90, non_single_star 0, no nss_two_body_orbit, nss_acceleration_astro, vari_classifier_result, vari_eclipsing_binary or vari_rotation_modulation entry'
  - 'AAVSO VSX via the CfA VizieR mirror: no entry within 60 arcsec (query during vetting); a repeat with an SS Cyg control at the end failed (mirror timeout), so this check is not fully verified'
  - 'JPL sb_ident + Horizons (observer TESS): no asteroid within the field at any of the three times'
  - 'Skydex (macrogrants/skydex) main at 5fcf38aa (2026-12-11 14:14 UTC) and all 372 pull-request heads: no match for the TIC, Gaia ID or coordinates'
  - 'NOT checked: MAST TCE lists, literature search, ground-based surveys (WASP, HATNet, KELT, ASAS-SN light curves)'
  result: Not in any planet-candidate list checked; no SIMBAD entry; Gaia shows no sign of binarity.
reported_to: not yet
---

## Evidence
- Found in a blind single-event search of 202,199 TESS QLP light curves of sector 104 (dwarfs with Tmag 12 to 13.5, southern ecliptic hemisphere). The sector-104 dip passed all automatic cuts at box SNR 10.7.
- Vetting searched all other QLP sectors of the star (3, 4, 30, 97) and the TGLC and TESS-SPOC light curves of the event sectors. It found two more dips of the same depth and duration: sector 3 (QLP and TGLC) and sector 30 (QLP and TESS-SPOC). Our own TESScut aperture photometry shows all three.
- The mid-times lie on one straight line within 2 minutes: 741.23 d = 23 x 32.2273 d and 2062.55 d = 64 x 32.2273 d. Periods P/2 to P/12 would put transits into QLP or TESS-SPOC data that show no dip (5 to 59 predicted transits each). A period found by the same fit at 13.48 d is excluded by flat data in sectors 3 and 30. No longer period fits all three times. The predicted transit in sector 97 (BTJD 3962.97) falls on a strong ramp at the start of a data segment and gives no information.
- Depths per dip (median over the sources): 4.2, 4.2 and 3.6 ppt. Odd and even transits (cycles 23 and 87 against cycle 0) agree within the errors.
- No secondary eclipse at phase 0.5: -0.02 +- 0.16 ppt from 7 measurements.
- Difference images are centred on the star in all three sectors (0.45, 0.21, 0.20 px; 1 px = 21 arcsec). The nearest Gaia DR3 source is 76 arcsec away. Momentum dumps are 3.0, 3.5 and 3.4 d from the dips. The background shows no change during the dips.
- Local control: the same 3x3-pixel photometry on 5 to 8 other stars in the same 41x41-pixel TESScut cutout shows no dip at any of the three times.

## Measured
- Position (TIC/Gaia DR3, J2000, epoch 2016.0): RA 39.7296872, Dec -36.8232040. Ecliptic latitude -48.9 deg.
- Mid-times BTJD (BJD - 2457000): 1384.794 (S3), 2126.022 (S30), 4188.572 (S104).
- Ephemeris: T0 = BTJD 1384.7937 +- 0.0035, P = 32.22733 +- 0.00007 d (residuals +1.8, -0.6, +0.3 min).
- Depth 4.0 +- 1.0 ppt, duration 4.5 +- 1.0 h (median of trapezoid fits over all sources and dips; the spread between sources is part of the error).
- Host from TIC 8.2: Tmag 12.53, Teff 6045 K, R 1.48 +- 0.07 Rsun, M 1.12 Msun, log g 4.14, contamination ratio 0.0007. Gaia DR3 G 12.93, BP-RP 0.77, parallax 1.43 mas, RUWE 0.90, radial velocity 54 km/s.

## Inferred
- Radius if the dips are on the star and undiluted: sqrt(depth) x R* = 10.2 +- 1.3 Rearth (0.9 Rjup).
- For a central transit at P = 32.2 d around this star the expected duration is about 8 h. The observed 4.5 h implies an impact parameter of about 0.8 for a circular orbit. With limb darkening at such an impact parameter the true radius ratio is somewhat larger than sqrt(depth).

## Confidence
- Judgment call: moderate to low. For: three dips of the same depth and shape, years apart, on one period that excludes all shorter aliases; each dip in two or three photometry sources; difference images on target; no secondary eclipse; no catalogue entry. Against: every single dip is weak (box SNR 4 to 11), and the sector-3 dip, which sets the period, is the weakest (2.2 sigma in a simple 3x3-pixel aperture). Early sector 3 also shows more dips across many stars than usual (386 events against a median of 41 per 0.2-d bin at that time), although the neighbouring stars in the same cutout are flat.

## Left out
- Without the sector-3 dip only two dips remain (sectors 30 and 104), and then many periods of 2062.55 d / n would be allowed.
- The search did not run on sectors 3, 4, 30 or 97 directly. The two earlier dips were found during vetting, which looks only at this star.
- Injected single transits were recovered at about 24 per cent at expected SNR 7.5 to 10 and about 70 per cent above SNR 15 (199,309 injections). Known TOI transits with expected SNR >= 10 were recovered at 73 per cent per transit and 95 per cent per TOI.
- The mirrored-flux control is dominated by asteroid crossings near the ecliptic and is not a clean false-alarm rate. This candidate rests on the individual checks above, not on the search statistics.
- No high-resolution imaging, no spectra, no radial velocities. No limb-darkened fit.

## Open questions
- Next transits: BTJD 1384.7937 + n x 32.22733. The timing error is about 0.004 d plus 0.00007 d per cycle (about 16 min at the end of 2027), if the period is right.
- A transit observed from the ground (4 ppt, 4.5 h, Tmag 12.5) at a predicted time would test the period directly.
- Radial velocities: a 0.9 Rjup planet at 32 d gives tens of m/s; a stellar companion would give km/s.

## Reproduce
`python3 findings/code/tic-91638966-32d-candidate-hendrik/skfig.py out_assets out_code tic-91638966-32d-candidate-hendrik` downloads the public light curves and TESScut cutouts and rebuilds the figure and transit_data.csv. The search and vetting pipeline is in the same folder; its numbers are in candidate.json.

## Corrections
- 2026-12-11: first draft (not submitted).
