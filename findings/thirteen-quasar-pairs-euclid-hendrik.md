---
id: thirteen-quasar-pairs-euclid-hendrik
name: Thirteen pairs of quasars at the same distance in Euclid DR1
short_description: Two active nuclei 0.8 to 3.0 arcsec apart in each system, same redshift, no lensing galaxy visible
claim: In thirteen systems at redshift 1.0 to 1.7 the Euclid spectra show the H-alpha line at the same redshift in two point-like nuclei that are 7 to 26 kpc apart in projection. In several pairs the lines have clearly different widths, and in one pair the redshifts differ by about 1200 km/s, which argues against two images of one lensed quasar. No galaxy bright enough to act as the lens is seen between the nuclei. They are probably merging galaxies in which both black holes are accreting.
claim_type: new discovery
status: candidate
kind: dual-agn-candidates
uat:
- Double quasars
- Quasars
- Active galactic nuclei
- Galaxy mergers
- Supermassive black holes
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
batch_count: 13
viewer: data-plot
images:
  cutout: findings/assets/thirteen-quasar-pairs-euclid-hendrik/pair1.webp
  cutouts:
  - src: findings/assets/thirteen-quasar-pairs-euclid-hendrik/pair1.webp
    label: Pair 1, Euclid, 10 arcsec wide
  - src: findings/assets/thirteen-quasar-pairs-euclid-hendrik/pair5.webp
    label: Pair 5 with a tidal tail, 10 arcsec wide
  - src: findings/assets/thirteen-quasar-pairs-euclid-hendrik/pair3.webp
    label: Pair 3, 10 arcsec wide
  - src: findings/assets/thirteen-quasar-pairs-euclid-hendrik/all.webp
    label: All thirteen pairs, sorted as in pairs.csv
  - src: findings/assets/thirteen-quasar-pairs-euclid-hendrik/field.webp
    label: Pair 1, Legacy Survey, 60 arcsec wide
  cutout_label: Pair 1, Euclid visible and near infrared
  crosshair: false
  survey: auto
coords:
  ra_deg: 63.83416
  dec_deg: -35.73118
identifiers:
- WISEA J041520.26-354352.3
- WISEA J124011.42+725949.1
- WISEA J040356.46-422637.6
summary_rows:
- label: Pairs
  value: '13'
  dim: redshift 1.02 to 1.72
- label: Separation
  value: 0.78 to 3.04 arcsec
  dim: 7 to 26 kpc in projection
- label: Best pair
  value: 63.83416 -35.73118, z 1.527
  dim: H-alpha widths 3180 and 1730 km/s
- label: Largest offset
  value: 60.98530 -42.44357, z 1.12
  dim: about 1200 km/s between the nuclei
- label: Line detection
  value: S/N 10 to 54
  dim: in both nuclei of every pair
viewer_data:
  export_pill: Euclid NISP
  plot:
    mode: line
    x_label: Wavelength in microns
    y_label: Signal divided by its median
    series:
    - label: Nucleus 1
      color: '#d9a441'
      style: line
      points:
      - - 1.5692
        - 0.84
      - - 1.5706
        - 0.88
      - - 1.5719
        - 0.85
      - - 1.5732
        - 0.95
      - - 1.5746
        - 0.93
      - - 1.5759
        - 0.95
      - - 1.5773
        - 0.82
      - - 1.5786
        - 0.81
      - - 1.5799
        - 1.0
      - - 1.5813
        - 0.97
      - - 1.5826
        - 0.66
      - - 1.584
        - 0.73
      - - 1.5853
        - 0.78
      - - 1.5866
        - 0.58
      - - 1.588
        - 1.08
      - - 1.5893
        - 0.86
      - - 1.5907
        - 0.91
      - - 1.592
        - 1.13
      - - 1.5933
        - 1.01
      - - 1.5947
        - 0.78
      - - 1.596
        - 0.93
      - - 1.5974
        - 0.97
      - - 1.5987
        - 0.56
      - - 1.6
        - 0.8
      - - 1.6014
        - 0.68
      - - 1.6027
        - 0.7
      - - 1.6041
        - 0.79
      - - 1.6054
        - 0.81
      - - 1.6067
        - 0.67
      - - 1.6081
        - 1.06
      - - 1.6094
        - 1.16
      - - 1.6108
        - 0.84
      - - 1.6121
        - 0.78
      - - 1.6134
        - 1.14
      - - 1.6148
        - 1.03
      - - 1.6161
        - 1.18
      - - 1.6175
        - 0.99
      - - 1.6188
        - 0.96
      - - 1.6201
        - 1.05
      - - 1.6215
        - 1.05
      - - 1.6228
        - 0.81
      - - 1.6242
        - 0.91
      - - 1.6255
        - 1.21
      - - 1.6268
        - 0.9
      - - 1.6282
        - 1.07
      - - 1.6295
        - 0.9
      - - 1.6309
        - 1.08
      - - 1.6322
        - 0.91
      - - 1.6335
        - 1.26
      - - 1.6349
        - 0.95
      - - 1.6362
        - 1.17
      - - 1.6376
        - 1.12
      - - 1.6389
        - 1.44
      - - 1.6402
        - 1.19
      - - 1.6416
        - 1.36
      - - 1.6429
        - 1.38
      - - 1.6443
        - 1.45
      - - 1.6456
        - 1.68
      - - 1.6469
        - 1.83
      - - 1.6483
        - 1.95
      - - 1.6496
        - 2.23
      - - 1.651
        - 2.91
      - - 1.6523
        - 3.19
      - - 1.6536
        - 3.5
      - - 1.655
        - 3.77
      - - 1.6563
        - 4.0
      - - 1.6577
        - 4.1
      - - 1.659
        - 4.21
      - - 1.6603
        - 4.44
      - - 1.6617
        - 3.34
      - - 1.663
        - 3.93
      - - 1.6644
        - 3.86
      - - 1.6657
        - 3.21
      - - 1.667
        - 2.35
      - - 1.6684
        - 2.4
      - - 1.6697
        - 1.95
      - - 1.6711
        - 1.84
      - - 1.6724
        - 1.71
      - - 1.6737
        - 1.53
      - - 1.6751
        - 1.67
      - - 1.6764
        - 1.84
      - - 1.6778
        - 1.42
      - - 1.6791
        - 1.19
      - - 1.6804
        - 0.97
      - - 1.6818
        - 1.08
      - - 1.6831
        - 1.0
      - - 1.6845
        - 0.96
      - - 1.6858
        - 0.92
      - - 1.6871
        - 1.22
      - - 1.6885
        - 0.93
      - - 1.6898
        - 0.95
      - - 1.6912
        - 0.9
      - - 1.6925
        - 0.86
      - - 1.6938
        - 0.75
      - - 1.6952
        - 0.82
      - - 1.6965
        - 0.97
      - - 1.6979
        - 0.83
      - - 1.6992
        - 1.33
      - - 1.7005
        - 1.5
      - - 1.7019
        - 1.07
      - - 1.7032
        - 1.76
      - - 1.7046
        - 1.04
      - - 1.7059
        - 0.9
      - - 1.7072
        - 1.3
      - - 1.7086
        - 1.03
      - - 1.7099
        - 1.01
      - - 1.7113
        - 0.98
      - - 1.7126
        - 0.48
      - - 1.7139
        - 0.73
      - - 1.7153
        - 0.92
      - - 1.7166
        - 0.74
      - - 1.718
        - 1.03
      - - 1.7193
        - 0.91
      - - 1.7206
        - 0.89
      - - 1.722
        - 1.0
      - - 1.7233
        - 0.84
      - - 1.7247
        - 0.93
      - - 1.726
        - 1.25
      - - 1.7273
        - 0.9
      - - 1.7287
        - 0.77
      - - 1.73
        - 0.99
      - - 1.7314
        - 0.99
      - - 1.7327
        - 1.01
      - - 1.734
        - 1.04
      - - 1.7354
        - 1.07
      - - 1.7367
        - 1.09
      - - 1.7381
        - 1.15
      - - 1.7394
        - 0.9
      - - 1.7407
        - 0.94
      - - 1.7421
        - 0.96
      - - 1.7434
        - 0.8
      - - 1.7448
        - 1.05
      - - 1.7461
        - 0.51
      - - 1.7474
        - 0.41
      - - 1.7488
        - 0.53
    - label: Nucleus 2
      color: '#7fae8e'
      style: line
      points:
      - - 1.5692
        - 0.74
      - - 1.5706
        - 0.04
      - - 1.5719
        - 1.0
      - - 1.5732
        - 1.2
      - - 1.5746
        - 1.29
      - - 1.5759
        - 1.06
      - - 1.5773
        - 0.75
      - - 1.5786
        - 1.05
      - - 1.5799
        - 1.32
      - - 1.5813
        - 0.76
      - - 1.5826
        - 0.68
      - - 1.584
        - 1.03
      - - 1.5853
        - 0.92
      - - 1.5866
        - 0.99
      - - 1.588
        - 0.35
      - - 1.5893
        - 0.73
      - - 1.5907
        - 0.78
      - - 1.592
        - 0.87
      - - 1.5933
        - 1.06
      - - 1.5947
        - 0.92
      - - 1.596
        - 1.12
      - - 1.5974
        - 0.88
      - - 1.5987
        - 1.04
      - - 1.6
        - 0.76
      - - 1.6014
        - 1.19
      - - 1.6027
        - 1.19
      - - 1.6041
        - 0.75
      - - 1.6054
        - 0.9
      - - 1.6067
        - 0.75
      - - 1.6081
        - 1.41
      - - 1.6094
        - 1.06
      - - 1.6108
        - 0.86
      - - 1.6121
        - 0.91
      - - 1.6134
        - 1.0
      - - 1.6148
        - 0.28
      - - 1.6161
        - 1.04
      - - 1.6175
        - 0.62
      - - 1.6188
        - 0.89
      - - 1.6201
        - 0.6
      - - 1.6215
        - 1.17
      - - 1.6228
        - 1.38
      - - 1.6242
        - 1.15
      - - 1.6255
        - 1.07
      - - 1.6268
        - 1.26
      - - 1.6282
        - 0.01
      - - 1.6295
        - 1.2
      - - 1.6309
        - 0.82
      - - 1.6322
        - 1.2
      - - 1.6335
        - 1.22
      - - 1.6349
        - 0.54
      - - 1.6362
        - 1.07
      - - 1.6376
        - 1.29
      - - 1.6389
        - 1.43
      - - 1.6402
        - 0.51
      - - 1.6416
        - 0.61
      - - 1.6429
        - 1.37
      - - 1.6443
        - 0.6
      - - 1.6456
        - 0.92
      - - 1.6469
        - 1.27
      - - 1.6483
        - 1.4
      - - 1.6496
        - 0.96
      - - 1.651
        - 1.95
      - - 1.6523
        - 1.67
      - - 1.6536
        - 2.04
      - - 1.655
        - 2.98
      - - 1.6563
        - 4.04
      - - 1.6577
        - 4.78
      - - 1.659
        - 4.44
      - - 1.6603
        - 4.17
      - - 1.6617
        - 3.43
      - - 1.663
        - 2.84
      - - 1.6644
        - 2.87
      - - 1.6657
        - 1.89
      - - 1.667
        - 1.11
      - - 1.6684
        - 1.55
      - - 1.6697
        - 1.3
      - - 1.6711
        - 0.89
      - - 1.6724
        - 1.02
      - - 1.6737
        - 0.82
      - - 1.6751
        - 0.94
      - - 1.6764
        - 0.84
      - - 1.6778
        - 1.14
      - - 1.6791
        - 1.0
      - - 1.6804
        - 0.77
      - - 1.6818
        - 0.57
      - - 1.6831
        - 1.08
      - - 1.6845
        - 1.05
      - - 1.6858
        - 0.62
      - - 1.6871
        - 0.51
      - - 1.6885
        - 0.95
      - - 1.6898
        - 0.44
      - - 1.6912
        - 1.28
      - - 1.6925
        - 1.16
      - - 1.6938
        - 1.11
      - - 1.6952
        - 0.98
      - - 1.6965
        - 1.03
      - - 1.6979
        - 0.78
      - - 1.6992
        - 0.98
      - - 1.7005
        - 1.15
      - - 1.7019
        - 1.26
      - - 1.7032
        - 0.85
      - - 1.7046
        - 0.7
      - - 1.7059
        - 1.34
      - - 1.7072
        - 0.67
      - - 1.7086
        - 0.64
      - - 1.7099
        - 0.89
      - - 1.7113
        - 1.28
      - - 1.7126
        - 0.83
      - - 1.7139
        - 0.71
      - - 1.7153
        - 0.88
      - - 1.7166
        - 1.29
      - - 1.718
        - 0.62
      - - 1.7193
        - 0.87
      - - 1.7206
        - 0.73
      - - 1.722
        - 0.62
      - - 1.7233
        - 1.0
      - - 1.7247
        - 1.09
      - - 1.726
        - 0.63
      - - 1.7273
        - 1.04
      - - 1.7287
        - 1.03
      - - 1.73
        - 0.9
      - - 1.7314
        - 0.77
      - - 1.7327
        - 0.57
      - - 1.734
        - 0.58
      - - 1.7354
        - 0.71
      - - 1.7367
        - 0.91
      - - 1.7381
        - 0.76
      - - 1.7394
        - 1.0
      - - 1.7407
        - 0.75
      - - 1.7421
        - 0.71
      - - 1.7434
        - 1.16
      - - 1.7448
        - 1.13
      - - 1.7461
        - 1.13
      - - 1.7474
        - 1.18
      - - 1.7488
        - 1.0
reproduce:
  command: python3 findings/code/thirteen-quasar-pairs-euclid-hendrik/analyze.py
  files:
  - path: findings/code/thirteen-quasar-pairs-euclid-hendrik/analyze.py
    label: Line fits for all pairs
  - path: findings/code/thirteen-quasar-pairs-euclid-hendrik/pairs.csv
    label: Positions, separations, redshifts
  - path: findings/code/thirteen-quasar-pairs-euclid-hendrik/spectra.csv
    label: Euclid spectra around H-alpha
  - path: findings/code/thirteen-quasar-pairs-euclid-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Euclid DR1 MER catalogue, NISP combined spectra and images from the public ESA archive, Legacy Survey images.
credit:
  observed_by: ESA Euclid, DESI Legacy Surveys
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching Euclid DR1 for close pairs of point sources that both show quasar lines
data:
  survey: Euclid
  release: DR1
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position
  - SIMBAD
  - NED
  - He et al. 2023 lensed quasar candidates
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex
  - Zenodo
  result: Pairs 2, 3, 4 and 5 are ground-based lensed quasar candidates in He et al. 2023. The reading as physical pairs is new to our knowledge. Pair 4 also appears in data tables of two Skydex entries (euclid-dr1-three-subarcsecond-quasar-pairs, euclid-dr1-nisp-gpu-tensor-slitless-survey), not as a finding. Nothing found for the other nine as pairs. The Skydex entry euclid-dr1-three-broadline-dual-quasars covers three different systems. SIMBAD lists pair 4 as a possible lens and the first nucleus of pair 1 as an active galaxy, and nothing else within 10 arcsec.
reported_to: not yet
---

## Plain-language summary
When two galaxies merge, each brings its own black hole. In these thirteen systems both black holes seem to be feeding at the same time, so two bright points sit close together. The light has traveled for eight to ten billion years. Such pairs are rare because usually only one of the two is active. They show an early step on the way to a merger of two giant black holes.

## Evidence
- **Same distance.** The H-alpha line appears in both nuclei at the same redshift, with a signal-to-noise ratio of at least 10.
- **Two different quasars.** Line widths, line strengths or colors differ between the nuclei. Two images of one lensed quasar should look alike.
- **No lens.** Euclid shows no galaxy between the nuclei that is bright enough to split the image this far.
- **Both directions agree.** The line is seen in spectra taken with opposite dispersion directions, so light spilling over from the neighbor is unlikely.
- **A tidal tail.** Pair 5 shows a curved tail, as expected for merging galaxies.

Output of the script:
- Pair 1 (63.83416 -35.73118): z 1.5271 and 1.5272, difference +4 +- 69 km/s, width 3184 +- 140 and 1733 +- 85 km/s, line S/N 25 and 21
- Pair 2 (190.04810 72.99727): z 1.6667 and 1.6685, difference +201 +- 118 km/s, width 3307 +- 235 and 5679 +- 194 km/s, line S/N 17 and 37
- Pair 3 (60.98530 -42.44357): z 1.1172 and 1.1259, difference +1230 +- 127 km/s, width 4950 +- 113 and 4341 +- 286 km/s, line S/N 54 and 19
- Pair 4 (53.67240 -45.06392): z 1.3606 and 1.3585, difference -260 +- 59 km/s, width 3035 +- 80 and 5589 +- 125 km/s, line S/N 42 and 53
- Pair 5 (187.74096 70.33122): z 1.0158 and 1.0173, difference +226 +- 177 km/s, width 3492 +- 433 and 3739 +- 180 km/s, line S/N 10 and 24
- Pair 6 (176.33354 75.67651): z 1.4985 and 1.4971, difference -166 +- 143 km/s, width 3479 +- 163 and 6978 +- 349 km/s, line S/N 26 and 26
- Pair 7 (43.55965 -53.24740): z 1.4576 and 1.4532, difference -537 +- 50 km/s, width 2907 +- 99 and 641 +- 71 km/s, line S/N 36 and 10
- Pair 8 (65.68989 -42.31171): z 1.1105 and 1.1116, difference +149 +- 106 km/s, width 3248 +- 137 and 5916 +- 224 km/s, line S/N 27 and 32
- Pair 9 (13.02287 -53.24467): z 1.4267 and 1.4253, difference -175 +- 82 km/s, width 2955 +- 91 and 2563 +- 178 km/s, line S/N 37 and 17
- Pair 10 (90.64436 -38.79086): z 1.7229 and 1.7277, difference +537 +- 156 km/s, width 3419 +- 112 and 4240 +- 370 km/s, line S/N 34 and 14
- Pair 11 (208.67238 74.32934): z 1.1850 and 1.1875, difference +353 +- 59 km/s, width 1882 +- 59 and 1570 +- 126 km/s, line S/N 34 and 13
- Pair 12 (3.10699 -61.09201): z 1.3497 and 1.3514, difference +224 +- 78 km/s, width 4721 +- 169 and 3318 +- 89 km/s, line S/N 32 and 41
- Pair 13 (80.64592 -49.26251): z 1.5314 and 1.5302, difference -141 +- 139 km/s, width 2321 +- 254 and 2312 +- 226 km/s, line S/N 10 and 11

## Limits
- Pairs 3, 4, 5, 8, 9, 11 and 12 show only one clear line in the measured range.
- In pair 4 the colors are almost the same and there is an arc next to one nucleus. A lens without a visible galaxy remains possible.
- In pair 7 the second nucleus has only narrow lines. It could be a star-forming galaxy instead of a quasar.
- For small separations, below about 1 arcsec, the test for a lensing galaxy is weaker.
- The distances between the nuclei are projected, the true separations can be larger.

## Confidence
- **Two sources at the same redshift:** very high for pairs 1 to 3, high for the others.
- **Physical pairs, not lenses:** very likely for pairs 1 to 3, likely for the others.

## What would help now
Spatially resolved spectra from a large ground-based telescope, first for pairs 1, 2 and 3.
