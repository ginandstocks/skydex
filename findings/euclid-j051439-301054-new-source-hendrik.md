---
id: euclid-j051439-301054-new-source-hendrik
name: 'EUCL J051439.6-301054: bright new source with a broad line at 1.52 micron'
short_description: New source in Euclid DR1, about 200 times brighter than older limits, one broad line, z about 1.31 if H-alpha
claim: Euclid imaged a 19.6 mag point source on 10 September 2024 at a place where DES shows nothing in g, r, i and z between 2014 and 2018. It is at least 5.7 mag brighter than the DES r limit. The NISP spectrum has one broad line at 1.518 micron. As H-alpha it gives z about 1.31 and an absolute magnitude near -24.4, about 100 times a normal supernova. A nearby supernova at z about 0.18 is not excluded.
claim_type: new discovery
status: candidate
kind: transient-candidate
uat:
- Transient sources
- Supernovae
- Active galactic nuclei
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/euclid-j051439-301054-new-source-hendrik/vis.webp
  cutouts:
  - src: findings/assets/euclid-j051439-301054-new-source-hendrik/vis.webp
    label: 'Euclid VIS, 10 September 2024: the new source at the centre, red star to the southeast, 16 arcsec wide, north up, east left'
  - src: findings/assets/euclid-j051439-301054-new-source-hendrik/des_r.webp
    label: 'DES r, 2014 to 2018: nothing at the centre, 16 arcsec wide, north up, east left'
  cutout_label: 'Euclid VIS, 10 September 2024: the new source at the centre, red star to the southeast, 16 arcsec wide, north up, east left'
  crosshair: false
  fov_arcsec: 16
  survey: auto
coords:
  ra_deg: 78.66504
  dec_deg: -30.18167
  epoch_mjd: 60563.0
identifiers:
- EUCL J051439.6-301054
summary_rows:
- label: Brightness
  value: VIS 19.6 mag
  dim: 10 September 2024
- label: Before
  value: nothing in DES g, r, i, z
  dim: 2014 to 2018, r below 0.27 microjansky (3 sigma)
- label: Line
  value: 1.518 micron, 3,800 km/s wide
  dim: 9 sigma
- label: Redshift
  value: 1.31 if H-alpha
  dim: single line, not confirmed
viewer_data:
  export_pill: Euclid NISP spectrum, smoothed
  plot:
    mode: timeseries
    x_label: Wavelength (micron)
    y_label: Flux (1e-18 erg/s/cm2/A)
    series:
    - label: Euclid NISP
      color: '#c8432b'
      style: line
      points:
      - - 1.2101
        - 17.19
      - - 1.2141
        - 16.39
      - - 1.2181
        - 15.51
      - - 1.2222
        - 16.46
      - - 1.2262
        - 14.8
      - - 1.2302
        - 14.64
      - - 1.2342
        - 14.51
      - - 1.2382
        - 14.77
      - - 1.2423
        - 14.36
      - - 1.2463
        - 14.39
      - - 1.2503
        - 15.15
      - - 1.2543
        - 14.07
      - - 1.2583
        - 13.25
      - - 1.2624
        - 12.92
      - - 1.2664
        - 13.47
      - - 1.2704
        - 12.76
      - - 1.2744
        - 11.71
      - - 1.2784
        - 11.63
      - - 1.2825
        - 13.78
      - - 1.2865
        - 12.89
      - - 1.2905
        - 12.63
      - - 1.2945
        - 13.22
      - - 1.2985
        - 13.21
      - - 1.3026
        - 12.18
      - - 1.3066
        - 11.93
      - - 1.3106
        - 11.08
      - - 1.3146
        - 11.31
      - - 1.3186
        - 11.77
      - - 1.3227
        - 12.27
      - - 1.3267
        - 11.31
      - - 1.3307
        - 11.66
      - - 1.3347
        - 11.4
      - - 1.3387
        - 11.5
      - - 1.3428
        - 11.43
      - - 1.3468
        - 10.99
      - - 1.3508
        - 11.14
      - - 1.3548
        - 9.98
      - - 1.3588
        - 10.6
      - - 1.3629
        - 10.24
      - - 1.3669
        - 9.99
      - - 1.3709
        - 9.54
      - - 1.3749
        - 9.84
      - - 1.3789
        - 9.94
      - - 1.383
        - 9.69
      - - 1.387
        - 9.71
      - - 1.391
        - 9.72
      - - 1.395
        - 9.61
      - - 1.399
        - 10.04
      - - 1.4031
        - 10.81
      - - 1.4071
        - 10.24
      - - 1.4111
        - 10.14
      - - 1.4151
        - 10.17
      - - 1.4191
        - 9.64
      - - 1.4232
        - 9.34
      - - 1.4272
        - 9.16
      - - 1.4312
        - 8.67
      - - 1.4352
        - 8.94
      - - 1.4392
        - 9.23
      - - 1.4433
        - 8.94
      - - 1.4473
        - 8.66
      - - 1.4513
        - 8.23
      - - 1.4553
        - 9.23
      - - 1.4593
        - 9.13
      - - 1.4634
        - 8.79
      - - 1.4674
        - 9.47
      - - 1.4714
        - 9.26
      - - 1.4754
        - 8.69
      - - 1.4794
        - 8.69
      - - 1.4835
        - 8.73
      - - 1.4875
        - 9.36
      - - 1.4915
        - 9.33
      - - 1.4955
        - 8.16
      - - 1.4995
        - 8.23
      - - 1.5036
        - 9.13
      - - 1.5076
        - 10.17
      - - 1.5116
        - 11.57
      - - 1.5156
        - 11.61
      - - 1.5196
        - 10.82
      - - 1.5237
        - 10.45
      - - 1.5277
        - 10.59
      - - 1.5317
        - 9.51
      - - 1.5357
        - 9.19
      - - 1.5397
        - 8.51
      - - 1.5438
        - 8.98
      - - 1.5478
        - 8.39
      - - 1.5518
        - 8.42
      - - 1.5558
        - 8.67
      - - 1.5598
        - 8.31
      - - 1.5639
        - 8.34
      - - 1.5679
        - 8.01
      - - 1.5719
        - 8.06
      - - 1.5759
        - 7.72
      - - 1.5799
        - 7.62
      - - 1.584
        - 7.7
      - - 1.588
        - 7.55
      - - 1.592
        - 7.47
      - - 1.596
        - 7.15
      - - 1.6
        - 7.7
      - - 1.6041
        - 7.2
      - - 1.6081
        - 6.99
      - - 1.6121
        - 7.05
      - - 1.6161
        - 6.88
      - - 1.6201
        - 6.84
      - - 1.6242
        - 7.22
      - - 1.6282
        - 6.75
      - - 1.6322
        - 6.61
      - - 1.6362
        - 6.49
      - - 1.6402
        - 6.1
      - - 1.6443
        - 6.22
      - - 1.6483
        - 5.86
      - - 1.6523
        - 5.84
      - - 1.6563
        - 6.7
      - - 1.6603
        - 6.81
      - - 1.6644
        - 6.3
      - - 1.6684
        - 6.27
      - - 1.6724
        - 6.05
      - - 1.6764
        - 5.94
      - - 1.6804
        - 6.02
      - - 1.6845
        - 5.84
      - - 1.6885
        - 5.66
      - - 1.6925
        - 5.61
      - - 1.6965
        - 5.23
      - - 1.7005
        - 5.09
      - - 1.7046
        - 5.23
      - - 1.7086
        - 5.15
      - - 1.7126
        - 5.07
      - - 1.7166
        - 5.17
      - - 1.7206
        - 4.85
      - - 1.7247
        - 4.87
      - - 1.7287
        - 4.49
      - - 1.7327
        - 4.69
      - - 1.7367
        - 5.06
      - - 1.7407
        - 4.42
      - - 1.7461
        - 6.17
      - - 1.7501
        - 6.05
      - - 1.7541
        - 5.18
      - - 1.7582
        - 5.65
      - - 1.7622
        - 5.29
      - - 1.7662
        - 5.0
      - - 1.7742
        - 5.7
      - - 1.7783
        - 5.87
      - - 1.7823
        - 4.95
      - - 1.7863
        - 4.31
      - - 1.7903
        - 4.76
      - - 1.7943
        - 4.76
      - - 1.7984
        - 5.14
      - - 1.8024
        - 4.69
      - - 1.8064
        - 5.24
      - - 1.8104
        - 5.3
      - - 1.8144
        - 4.63
      - - 1.8185
        - 4.47
      - - 1.8225
        - 4.24
      - - 1.8265
        - 4.55
      - - 1.8305
        - 4.17
      - - 1.8345
        - 4.16
      - - 1.8386
        - 4.2
      - - 1.8426
        - 4.47
      - - 1.8466
        - 4.73
      - - 1.8506
        - 4.24
      - - 1.8546
        - 3.98
      - - 1.8587
        - 4.21
      - - 1.8627
        - 4.22
      - - 1.8667
        - 4.6
      - - 1.8707
        - 4.71
      - - 1.8761
        - 3.74
reproduce:
  command: python3 findings/code/euclid-j051439-301054-new-source-hendrik/analyze.py
  files:
  - path: findings/code/euclid-j051439-301054-new-source-hendrik/analyze.py
    label: Brightening limit and line fit (needs numpy, scipy)
  - path: findings/code/euclid-j051439-301054-new-source-hendrik/photometry.csv
    label: Aperture photometry
  - path: findings/code/euclid-j051439-301054-new-source-hendrik/spectrum.csv
    label: Euclid spectrum
  - path: findings/code/euclid-j051439-301054-new-source-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Euclid DR1 mosaics and combined spectra, DES mosaics from the Euclid DR1 release.
credit:
  observed_by: Euclid and DES teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: Euclid; DES
  release: Euclid DR1
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main and pull requests, by position
  - Rochester supernova list
  - Gaia alerts
  - ASAS-SN
  - AAVSO VSX (mirror copy, not up to date)
  - ALeRCE
  - arXiv and web search
  result: Nothing found at this position. TNS, SIMBAD and NED could not be queried, so a report there is possible.
reported_to: not yet
---

## Plain-language summary
In September 2024 the Euclid space telescope saw a bright point of light where deep older images show nothing at all. Its spectrum has one broad line. If this is hydrogen, the light travelled almost 9 billion years, and the event was about 100 times brighter than a normal supernova. It could be an extreme stellar explosion or a black hole that suddenly swallows a lot of gas.

## Evidence
- **Empty before.** Four DES bands show no flux, with 3 sigma limits near 25.3 mag in r.
- **Clear in Euclid.** The source is a point in VIS, Y, J and H.
- **Not an asteroid.** Six VIS exposures show no motion above 0.005 arcsec per hour.
- **The line is real.** It is at the same wavelength in all four single dithers, with 6 to 9 sigma each.

## Measured
| Image | Flux (microjansky) |
|---|---|
| DES g, r, i, z (2014 to 2018) | -0.03 ± 0.06, -0.11 ± 0.09, 0.08 ± 0.16, -0.12 ± 0.29 |
| Euclid VIS | 53.6 |
| Euclid Y, J, H | 62.7, 58.6, 45.9 |

The line fit gives 1.5176 ± 0.0010 micron, a width of 3,800 km/s and an observed equivalent width of 65 Å.

## Inferred
- **H-alpha at z = 1.31** fits best. The absolute magnitude is then near -24.4 and the luminosity near 3e45 erg/s.
- **Paschen-beta at z = 0.18** would make it a bright but normal supernova. Helium at 1.28 micron would then be expected and is missing.
- **H-beta at z = 2.12** and **He I at z = 0.40** should show further lines that are not seen.

## Limits
- The redshift rests on a single line.
- There is one epoch only, so the duration is unknown.
- No host galaxy is visible.
- A red star lies 4.6 arcsec away. No connection is apparent.

## Confidence
Judgment calls, not computed probabilities.
- **A real new source:** very high.
- **Far away and extremely luminous:** medium.

## Open questions
- **A deep image today** would show whether it has faded and whether there is a host galaxy.
- **A spectrum in visible light** would settle the redshift.

## Reproduce
- `python3 findings/code/euclid-j051439-301054-new-source-hendrik/analyze.py` prints the brightening limit, the line fit and the possible redshifts.

## Corrections
- None yet.
