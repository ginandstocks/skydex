---
id: tic-435235950-duotransit-candidate-hendrik
name: TIC 435235950 b (candidate)
batch_count: null
short_description: Two 2.5 per cent transits of a K dwarf 725.5 days apart in TESS; long-period giant-planet candidate
subtitle: TESS QLP + TESS-SPOC + own TESScut photometry · duo-transit · P = 725.5/n d (28 allowed, 26-726 d) · Rp about 1.2 Rjup if on target
claim: 'TIC 435235950 (Tmag 12.65, Teff 4600 K, 0.77 Rsun in TIC 8.2) shows one transit in TESS sector 56 (BTJD 2850.561) and one in sector 83 (BTJD 3576.058). Their depths agree: 24.8 +- 0.9 and 26.0 +- 0.7 ppt. Durations are 5.6 and 6.2 h and the shape is U-like. Seen in TESS QLP, TESS-SPOC (sector 56, partly in a gap) and our own TESScut photometry; difference images centre on the star. No secondary eclipse is seen. The separation of 725.50 d allows 28 periods P = 725.50/n between 25.9 and 725.5 d; the others would put transits into data without a dip. Not in the TOI, CTOI, NASA Exoplanet Archive or Skydex lists; SIMBAD lists the star only as UCAC4 523-151273 (checked 2026-12-11). If on target the companion is about 1.2 Rjup: a long-period giant-planet candidate; a brown dwarf, a small star and a blend are not excluded.'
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
  figure: findings/assets/tic-435235950-duotransit-candidate-hendrik/tic-435235950-duotransit-candidate-hendrik.webp
  figure_caption: 'Top: the two transits, 30-minute bins, from TESS QLP (black), TESS-SPOC PDCSAP (blue, sector 56 only, offset -25 ppt, gap after ingress) and our own 3x3-pixel TESScut photometry (green, offset -50 ppt). Bottom: difference images (out of transit minus in transit), + marks the star, x the difference-image centroid.'
coords:
  ra_deg: 351.891408
  dec_deg: 14.569037
  epoch_mjd: 57388.0
identifiers:
- TIC 435235950
- Gaia DR3 2813440493572665088
- 2MASS J23273393+1434092
- UCAC4 523-151273
summary_rows:
- label: transit times
  value: BTJD 2850.561 (S56) and 3576.058 (S83)
  dim: separation 725.50 d
- label: allowed periods
  value: 28 values, 25.9 to 725.5 d
  dim: P = 725.50/n; n excluded when a predicted transit falls into QLP data of S56 or S83
- label: depth
  value: 24.8 +- 0.9 and 26.0 +- 0.7 ppt
  dim: trapezoid fits to QLP SAP, 1.0 sigma apart; TIC contamination ratio 0.011
- label: duration
  value: 5.6 and 6.2 h
  dim: first to last contact; T23/T14 0.52 and 0.45
- label: host
  value: Tmag 12.65, G 13.35, Teff 4600 K, 0.77 Rsun, log g 4.53 (TIC 8.2)
  dim: K dwarf, Gaia DR3 parallax 4.45 mas (about 225 pc)
- label: size if on target and undiluted
  value: about 13.5 Rearth = 1.2 Rjup
  dim: sqrt(depth) x TIC radius, about +-15 per cent from the stellar radius alone
- label: secondary eclipse
  value: none above 3.1 sigma
  dim: at phase 0.5 of every allowed period that falls into data
- label: second pipeline / own photometry
  value: TESS-SPOC 22.7 ppt (24 sigma, S56, partial); own TESScut 26.7 and 24.6 ppt
- label: difference image
  value: 'on target: centroid 0.28 and 0.21 px from the star'
- label: Gaia DR3
  value: RUWE 1.31, no NSS orbit; variable, class SOLAR_LIKE (activity)
- label: status
  value: long-period giant-planet candidate; brown dwarf, small star or blend not excluded
viewer_data:
  plot:
    mode: phase
    x_label: Hours from mid-transit
    y_label: Relative flux (ppt)
    series:
    - label: TESS QLP sector 56, 30-minute bins
      style: points
      points:
      - - -11.524
        - 0.14
      - - -11.024
        - -0.29
      - - -10.524
        - -1.46
      - - -10.024
        - -0.18
      - - -9.524
        - 3.06
      - - -9.024
        - -4.58
      - - -8.524
        - 3.81
      - - -8.024
        - -3.02
      - - -7.524
        - -0.3
      - - -7.024
        - -0.36
      - - -6.524
        - 1.97
      - - -6.024
        - -6.15
      - - -5.524
        - -2.81
      - - -5.024
        - -1.15
      - - -4.524
        - -2.79
      - - -4.024
        - -1.09
      - - -3.524
        - -0.57
      - - -3.024
        - 0.07
      - - -2.524
        - -6.05
      - - -2.024
        - -15.03
      - - -1.524
        - -22.45
      - - -1.024
        - -26.12
      - - -0.524
        - -22.56
      - - -0.024
        - -23.01
      - - 0.476
        - -28.49
      - - 0.976
        - -23.54
      - - 1.476
        - -26.55
      - - 1.976
        - -13.94
      - - 2.476
        - -5.76
      - - 2.976
        - 4.45
      - - 3.476
        - -2.07
      - - 3.976
        - 3.58
      - - 4.476
        - 0.8
      - - 4.976
        - 3.35
      - - 5.476
        - 4.95
      - - 5.976
        - 1.46
      - - 6.476
        - 2.0
      - - 6.976
        - 1.73
      - - 7.476
        - 2.78
      - - 7.976
        - 1.3
      - - 8.476
        - 1.08
      - - 8.976
        - 1.79
      - - 9.476
        - 0.41
      - - 9.976
        - -0.62
      - - 10.476
        - -1.26
      - - 10.976
        - 0.18
      - - 11.476
        - -0.11
      - - 11.976
        - 1.02
    - label: TESS QLP sector 83, 30-minute bins
      style: points
      points:
      - - -11.946
        - -4.94
      - - -11.446
        - 1.83
      - - -10.946
        - -0.88
      - - -10.446
        - -0.99
      - - -9.946
        - -0.43
      - - -9.446
        - -0.48
      - - -8.946
        - 0.82
      - - -8.446
        - 1.12
      - - -7.946
        - -2.1
      - - -7.446
        - 3.54
      - - -6.946
        - 1.64
      - - -6.446
        - -0.32
      - - -5.946
        - 0.7
      - - -5.446
        - 0.27
      - - -4.946
        - 0.71
      - - -4.446
        - -3.75
      - - -3.946
        - 2.42
      - - -3.446
        - 2.15
      - - -2.946
        - -1.85
      - - -2.446
        - -11.1
      - - -1.946
        - -18.03
      - - -1.446
        - -24.39
      - - -0.946
        - -24.26
      - - -0.446
        - -26.6
      - - 0.054
        - -25.32
      - - 0.554
        - -26.61
      - - 1.054
        - -26.91
      - - 1.554
        - -23.82
      - - 2.054
        - -15.94
      - - 2.554
        - -8.9
      - - 3.054
        - 0.09
      - - 3.554
        - -1.0
      - - 4.054
        - -0.61
      - - 4.554
        - 0.83
      - - 5.054
        - -1.97
      - - 5.554
        - 0.63
      - - 6.054
        - 0.45
      - - 6.554
        - 0.47
      - - 7.054
        - -1.09
      - - 7.554
        - 0.2
      - - 8.054
        - -0.97
      - - 8.554
        - 1.02
      - - 9.054
        - 1.91
      - - 9.554
        - -1.26
      - - 10.054
        - -4.17
      - - 10.554
        - -2.89
      - - 11.054
        - 1.64
      - - 11.554
        - 1.43
reproduce:
  command: python3 findings/code/tic-435235950-duotransit-candidate-hendrik/skfig.py 435235950 out_assets out_code tic-435235950-duotransit-candidate-hendrik "[[56,2850.5608,5.6],[83,3576.0582,6.2]]"
  files:
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/transit_data.csv
    label: Light-curve points plotted on this page (QLP, TESS-SPOC, own TESScut photometry)
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/candidate.json
    label: Transit fits, allowed periods, secondary-eclipse test, pixel tests, known-object checks, search counts, injection recovery and TOI recovery
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/search.py
    label: 'Search core: binning, 1-day median detrending, box search 1-14 h, event metrics, injection'
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/search_qlp.py
    label: Streamed search over QLP light curves from the public AWS bucket
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/analyze.py
    label: Automatic cuts, common-mode clusters, mirrored-flux control, injection and TOI-recovery tables
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/toi_recall_qlp.py
    label: Blind recovery of known TOIs with the same pipeline
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/vet.py
    label: Second-source light curves, TESScut own photometry and difference image, Gaia cone
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/vet_run.py
    label: Per-event vetting driver
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/classify.py
    label: Trapezoid fit, minimum period, same search in the second sector
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/duo.py
    label: 'Two-transit analysis: depth comparison, allowed periods, secondary eclipse'
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/known.py
    label: ExoFOP, TOI/CTOI, NASA Exoplanet Archive, Gaia DR3 and Skydex lookups
  - path: findings/code/tic-435235950-duotransit-candidate-hendrik/skfig.py
    label: Makes the figure and transit_data.csv
  repo: null
  data_inputs: TESS QLP and TESS-SPOC FFI light curves from s3://stpubdata/mast/hlsp/ (HTTPS, no login); TESScut cutouts from mast.stsci.edu/tesscut
credit:
  observed_by: NASA TESS mission
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic) as AI research assistant
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
data:
  survey: NASA TESS (FFI)
  release: QLP (Huang et al. 2020) sectors 56 and 83; TESS-SPOC FFI (Caldwell et al. 2020) sector 56
  usage_rules: Public MAST HLSP data; cite TESS, QLP and TESS-SPOC.
known_check:
  date: '2026-12-11'
  sources:
  - 'ExoFOP target page (JSON): no TOI, no CTOI, no confirmed planet, no follow-up imaging, spectroscopy or time series, no files'
  - 'ExoFOP TOI list (8183 rows) and CTOI list (5139 rows), 60 arcsec: no match'
  - 'NASA Exoplanet Archive pscomppars, 60 arcsec: no match'
  - 'SIMBAD (simbad.cfa.harvard.edu TAP, query path verified on SS Cyg): only "UCAC4 523-151273", type * (no variable type), 0.56 arcsec'
  - 'Gaia DR3: RUWE 1.31, non_single_star 0, no nss_two_body_orbit; phot_variable_flag VARIABLE, vari_classifier_result SOLAR_LIKE; no vari_eclipsing_binary entry'
  - 'Planet Hunters TESS: published candidates are on the CTOI list (no match); the VizieR tables were not reachable'
  - 'Skydex (macrogrants/skydex) main at 5fcf38aa (2026-12-11 14:14 UTC) and all 372 pull-request heads: no match for the TIC, Gaia ID or coordinates'
  - 'NOT checked: AAVSO VSX (CDS VizieR blocked, AAVSO API behind Cloudflare, the CfA VizieR mirror returned nothing even for the SS Cyg control), MAST TCE lists, literature search, ground-based surveys (WASP, HATNet, KELT, ZTF light curves)'
  result: Not in any planet-candidate list checked; Gaia classifies the star as an active (solar-like) variable, not as an eclipsing binary.
reported_to: not yet
---

## Evidence
- Found in a blind single-event search of 502,409 TESS QLP light curves from the newest northern sectors (82 to 86 and the northern half of 91 and 92). The search used stars seen in only one or two QLP sectors, with Tmag 12 to 13.5. The sector-83 event passed all automatic cuts at box SNR 39. The same search on the star's only other QLP sector (56) found an event of the same depth (box SNR 29).
- Depths agree within 1.0 sigma (24.8 +- 0.9 and 26.0 +- 0.7 ppt). Durations are 5.6 and 6.2 h. Both transits are U-shaped (T23/T14 0.45 to 0.52), not V-shaped.
- Independent photometry: TESS-SPOC PDCSAP shows the sector-56 transit (ingress and bottom; the rest falls into a SPOC gap). Our own 3x3-pixel TESScut photometry shows both transits completely (26.7 and 24.6 ppt). Difference images are centred on the star within 0.3 px in both sectors.
- No secondary eclipse above 3.1 sigma at phase 0.5 of any allowed period that falls into the data. Momentum dumps are more than 40 h from both events. Common-mode check: neither event time is one where many stars dip at once.
- The only Gaia DR3 neighbour within 63 arcsec bright enough to make the dip if fully eclipsed is 44 arcsec away (G 16.6, 3.2 mag fainter). It is outside the difference-image peak.

## Measured
- Position (TIC/Gaia DR3, J2000, epoch 2016.0): RA 351.891408, Dec +14.569037. Ecliptic latitude +16.6 deg.
- Mid-times BTJD (BJD - 2457000): 2850.5608 (S56), 3576.0582 (S83). Separation 725.497 d.
- Allowed periods (d): 725.5, 362.7, 241.8, 181.4, 145.1, 120.9, 103.6, 90.7, 80.6, 72.5, 66.0, 60.5, ... down to 25.9 (28 in total, list in candidate.json).
- Host from TIC 8.2: Tmag 12.65, Teff 4597 K, R 0.77 Rsun, log g 4.53, contamination ratio 0.011. Gaia DR3 parallax 4.45 mas, RUWE 1.31.
- QLP covers this star only in sectors 56 and 83.

## Inferred
- Radius if on the star and undiluted: about 13.5 Rearth (1.2 Rjup), +-15 per cent from the stellar radius alone. That is typical for a giant planet, a brown dwarf or a very late M dwarf.
- Period preference (circular orbit, stellar density from TIC): a central transit would last 6.2 h at P of about 63 d. At the longest allowed periods (hundreds of days) the observed 6 h would need an impact parameter close to 1, which the U shape argues against. Periods of roughly 26 to 150 d are therefore more likely than the longest aliases. This is not a measurement.

## Confidence
- Judgment call: moderate. Two transits of equal depth and duration, three photometry sources and on-target difference images make a real astrophysical signal on this star likely. The nature of the companion and the period are open.

## Left out
- The search is sensitive only to deep events. Injected single transits of 4 to 10 ppt were recovered at 40 per cent in sectors 82 to 86, 10 to 20 ppt at 85 per cent.
- The mirrored-flux control is not clean (flares and asteroid crossings become dips) and yields more events than the real data. The population of automatically selected events is therefore not significant. This candidate rests on the individual checks above.
- Known TOIs were recovered by the same pipeline at 81 per cent (expected single-transit SNR 10 to 20, n = 312) and 88 per cent (SNR > 20, n = 90). The same pipeline also found the known duo-transit CTOI 150853645.01 (P = 730.5 d) without prior knowledge.
- Gaia flags the star as an active variable (SOLAR_LIKE). Spot modulation is visible in the light curves but does not mimic a 6 h, 2.5 per cent box.
- No high-resolution imaging, spectra or radial velocities.

## Open questions
- Which of the 28 periods is real? Future TESS sectors on this field, or ground-based photometry at the predicted times of the shorter aliases, can decide.
- Radial velocities to separate a planet from a brown dwarf or star.
- High-resolution imaging to rule out a nearby eclipsing binary within 6 arcsec.

## Reproduce
`python3 findings/code/tic-435235950-duotransit-candidate-hendrik/skfig.py 435235950 out_assets out_code tic-435235950-duotransit-candidate-hendrik "[[56,2850.5608,5.6],[83,3576.0582,6.2]]"` downloads the public light curves and TESScut cutouts and rebuilds the figure and transit_data.csv. The search pipeline is in the same folder; its counts are in candidate.json.

## Corrections
- 2026-12-11: first draft (not submitted).
