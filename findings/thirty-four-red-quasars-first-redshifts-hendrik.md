---
id: thirty-four-red-quasars-first-redshifts-hendrik
name: Thirty-four dust-reddened quasars with first redshifts from SPHEREx, among them one of the most luminous in the infrared
batch_count: 34
short_description: Bright red WISE sources without redshift turn out to be quasars at redshifts from 0.4 to 3.4
claim: We measured 1,429 bright and very red WISE sources in SPHEREx data and found first redshifts for 34 quasars, from 0.40 to 3.38. The brightest, WISEA J115329.48-343544.4 at z = 3.15, reaches 10^47.8 erg/s at 22 microns. WISEA J113324.32-012738.8 at z = 2.38 lies 6 arcsec from the brightest galaxy of a cluster, which probably magnifies its light.
claim_type: new analysis of known objects
status: candidate
kind: quasar
uat:
- Quasars
- Redshift surveys
- Infrared sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/thirty-four-red-quasars-first-redshifts-hendrik/field.webp
  cutouts:
  - src: findings/assets/thirty-four-red-quasars-first-redshifts-hendrik/field.webp
    label: WISEA J113324.32-012738.8 in the box, next to the brightest galaxy of a cluster, Legacy Surveys, 79 arcsec wide
  cutout_label: WISEA J113324.32-012738.8 in the box, next to the brightest galaxy of a cluster, Legacy Surveys, 79 arcsec wide
  crosshair: true
  fov_arcsec: 79
  survey: auto
coords:
  ra_deg: 173.35135
  dec_deg: -1.46078
  epoch_mjd: 61030.0
identifiers:
- WISEA J115329.48-343544.4
- WISEA J012332.54-224852.7
- WISEA J113324.32-012738.8
- WISEA J054829.41-384231.1
- WISEA J110731.22+340944.1
summary_rows:
- label: J1153-3435
  value: z 3.15, 22 micron luminosity 10^47.8 erg/s
  dim: H alpha 29 sigma, H beta, [O III] and He I at the same redshift
- label: J1133-0127
  value: z 2.38, 6 arcsec from the brightest galaxy of a cluster
  dim: probably magnified by the cluster
- label: All 34
  value: z from 0.40 to 3.38, 30 of them very likely
  dim: positions and redshifts in redshifts.csv
viewer_data:
  export_pill: SPHEREx spectra of five quasars
  plot:
    mode: scatter
    x_label: Rest wavelength (microns)
    y_label: Flux (peak of H alpha = 1)
    series:
    - label: J1153, z 3.15
      color: '#c98a1b'
      style: line
      points:
      - - 0.4544
        - 0.105
      - - 0.4646
        - 0.123
      - - 0.4653
        - 0.121
      - - 0.4758
        - 0.118
      - - 0.4867
        - 0.21
      - - 0.4978
        - 0.307
      - - 0.5094
        - 0.111
      - - 0.521
        - 0.143
      - - 0.5332
        - 0.105
      - - 0.5451
        - 0.125
      - - 0.5463
        - 0.113
      - - 0.5581
        - 0.12
      - - 0.5705
        - 0.133
      - - 0.594
        - 0.189
      - - 0.6061
        - 0.16
      - - 0.6143
        - 0.21
      - - 0.6225
        - 0.175
      - - 0.6367
        - 0.275
      - - 0.6483
        - 0.721
      - - 0.6564
        - 1.0
      - - 0.6658
        - 0.708
      - - 0.6743
        - 0.295
      - - 0.6913
        - 0.218
      - - 0.7025
        - 0.208
      - - 0.7115
        - 0.26
      - - 0.7218
        - 0.222
      - - 0.7309
        - 0.275
      - - 0.7461
        - 0.237
      - - 0.7576
        - 0.23
      - - 0.7715
        - 0.234
      - - 0.783
        - 0.267
      - - 0.7925
        - 0.277
      - - 0.8042
        - 0.275
      - - 0.8182
        - 0.292
      - - 0.8355
        - 0.332
      - - 0.8482
        - 0.332
      - - 0.858
        - 0.308
      - - 0.8808
        - 0.279
      - - 0.889
        - 0.3
      - - 0.9042
        - 0.334
      - - 0.9177
        - 0.326
      - - 0.9341
        - 0.337
      - - 0.9455
        - 0.39
      - - 0.9602
        - 0.339
      - - 0.9783
        - 0.353
      - - 0.9944
        - 0.366
      - - 1.01
        - 0.465
      - - 1.0269
        - 0.416
      - - 1.0415
        - 0.421
      - - 1.0582
        - 0.41
      - - 1.0781
        - 0.896
      - - 1.0937
        - 0.799
      - - 1.1097
        - 0.565
      - - 1.126
        - 0.504
      - - 1.1474
        - 0.463
      - - 1.1676
        - 0.513
      - - 1.1839
        - 0.579
      - - 1.2022
        - 0.591
    - label: J0123, z 3.07
      color: '#c2513f'
      style: line
      points:
      - - 0.4584
        - 0.212
      - - 0.469
        - 0.199
      - - 0.4792
        - 0.207
      - - 0.4804
        - 0.268
      - - 0.4908
        - 0.292
      - - 0.5023
        - 0.256
      - - 0.514
        - 0.202
      - - 0.5258
        - 0.23
      - - 0.5377
        - 0.212
      - - 0.5505
        - 0.212
      - - 0.5619
        - 0.217
      - - 0.564
        - 0.269
      - - 0.5764
        - 0.218
      - - 0.5885
        - 0.223
      - - 0.5911
        - 0.264
      - - 0.6019
        - 0.247
      - - 0.6165
        - 0.281
      - - 0.6221
        - 0.301
      - - 0.638
        - 0.39
      - - 0.6447
        - 0.576
      - - 0.6547
        - 1.0
      - - 0.6653
        - 0.645
      - - 0.6774
        - 0.367
      - - 0.6901
        - 0.345
      - - 0.6983
        - 0.304
      - - 0.7089
        - 0.318
      - - 0.7216
        - 0.329
      - - 0.7345
        - 0.344
      - - 0.7497
        - 0.332
      - - 0.757
        - 0.381
      - - 0.769
        - 0.39
      - - 0.7777
        - 0.368
      - - 0.7931
        - 0.4
      - - 0.81
        - 0.397
      - - 0.8169
        - 0.377
      - - 0.8354
        - 0.434
      - - 0.8428
        - 0.484
      - - 0.8596
        - 0.464
      - - 0.8793
        - 0.43
      - - 0.8888
        - 0.42
      - - 0.9045
        - 0.46
      - - 0.9121
        - 0.471
      - - 0.9342
        - 0.496
      - - 0.9456
        - 0.505
      - - 0.9611
        - 0.452
      - - 0.9765
        - 0.463
      - - 0.9932
        - 0.539
      - - 1.0101
        - 0.577
      - - 1.0278
        - 0.527
      - - 1.0431
        - 0.57
      - - 1.0597
        - 0.564
      - - 1.0772
        - 0.669
      - - 1.0923
        - 0.737
      - - 1.1135
        - 0.639
      - - 1.1278
        - 0.663
      - - 1.1472
        - 0.753
      - - 1.1671
        - 0.722
      - - 1.1859
        - 0.787
      - - 1.2038
        - 0.723
      - - 1.2223
        - 0.745
    - label: J1133, z 2.38
      color: '#7a8090'
      style: line
      points:
      - - 0.451
        - 0.442
      - - 0.4606
        - 0.515
      - - 0.4701
        - 0.505
      - - 0.4731
        - 0.421
      - - 0.4835
        - 0.504
      - - 0.4937
        - 0.412
      - - 0.4957
        - 0.504
      - - 0.5058
        - 0.504
      - - 0.5174
        - 0.475
      - - 0.5273
        - 0.605
      - - 0.5312
        - 0.55
      - - 0.5422
        - 0.441
      - - 0.546
        - 0.557
      - - 0.5571
        - 0.482
      - - 0.5698
        - 0.487
      - - 0.5827
        - 0.472
      - - 0.5963
        - 0.484
      - - 0.6087
        - 0.55
      - - 0.6119
        - 0.572
      - - 0.6242
        - 0.538
      - - 0.6373
        - 0.586
      - - 0.6407
        - 0.61
      - - 0.6535
        - 1.0
      - - 0.6684
        - 0.586
      - - 0.6767
        - 0.546
      - - 0.6869
        - 0.446
      - - 0.7006
        - 0.525
      - - 0.724
        - 0.554
      - - 0.7298
        - 0.749
      - - 0.7474
        - 0.6
      - - 0.7581
        - 0.549
      - - 0.7677
        - 0.572
      - - 0.783
        - 0.627
      - - 0.7903
        - 0.581
      - - 0.8086
        - 0.582
      - - 0.8307
        - 0.629
      - - 0.852
        - 0.653
      - - 0.8563
        - 0.517
      - - 0.8764
        - 0.571
      - - 0.9006
        - 0.557
      - - 0.9237
        - 0.508
      - - 0.9283
        - 0.49
      - - 0.9506
        - 0.502
      - - 0.9762
        - 0.461
      - - 1.0011
        - 0.542
      - - 1.006
        - 0.475
      - - 1.0294
        - 0.512
      - - 1.0395
        - 0.457
      - - 1.0604
        - 0.555
      - - 1.077
        - 0.543
      - - 1.0962
        - 0.591
      - - 1.1137
        - 0.564
      - - 1.1278
        - 0.562
      - - 1.1483
        - 0.561
      - - 1.1645
        - 0.555
      - - 1.1799
        - 0.618
      - - 1.2016
        - 0.593
      - - 1.2236
        - 0.627
    - label: J0548, z 2.03
      color: '#3f8f5a'
      style: line
      points:
      - - 0.4522
        - 0.103
      - - 0.4624
        - 0.121
      - - 0.4719
        - 0.076
      - - 0.4776
        - 0.171
      - - 0.4832
        - 0.176
      - - 0.4932
        - 0.177
      - - 0.5019
        - 0.208
      - - 0.507
        - 0.181
      - - 0.5167
        - 0.178
      - - 0.5266
        - 0.188
      - - 0.5319
        - 0.234
      - - 0.5418
        - 0.202
      - - 0.5532
        - 0.146
      - - 0.5543
        - 0.174
      - - 0.5665
        - 0.208
      - - 0.5795
        - 0.22
      - - 0.5932
        - 0.257
      - - 0.6069
        - 0.246
      - - 0.6217
        - 0.3
      - - 0.6374
        - 0.367
      - - 0.6496
        - 0.98
      - - 0.6542
        - 1.0
      - - 0.6684
        - 0.664
      - - 0.68
        - 0.369
      - - 0.6847
        - 0.377
      - - 0.6999
        - 0.368
      - - 0.7177
        - 0.375
      - - 0.7341
        - 0.379
      - - 0.7503
        - 0.397
      - - 0.7534
        - 0.413
      - - 0.7683
        - 0.422
      - - 0.785
        - 0.47
      - - 0.7881
        - 0.454
      - - 0.8096
        - 0.513
      - - 0.8263
        - 0.509
      - - 0.8319
        - 0.591
      - - 0.8487
        - 0.528
      - - 0.8545
        - 0.564
      - - 0.8751
        - 0.572
      - - 0.8948
        - 0.59
      - - 0.9014
        - 0.61
      - - 0.9323
        - 0.615
      - - 0.9511
        - 0.595
      - - 0.9648
        - 0.649
      - - 0.9772
        - 0.6
      - - 0.9928
        - 0.701
      - - 1.0094
        - 0.701
      - - 1.0262
        - 0.707
      - - 1.0437
        - 0.689
      - - 1.0516
        - 0.864
      - - 1.0744
        - 0.935
      - - 1.1008
        - 1.006
      - - 1.1308
        - 0.886
      - - 1.1613
        - 0.942
      - - 1.1929
        - 0.896
      - - 1.2253
        - 0.973
    - label: J1107, z 1.47
      color: '#8e5fa8'
      style: line
      points:
      - - 0.4529
        - 0.159
      - - 0.4643
        - 0.169
      - - 0.4651
        - 0.238
      - - 0.4763
        - 0.208
      - - 0.4881
        - 0.268
      - - 0.4997
        - 0.269
      - - 0.5112
        - 0.2
      - - 0.5119
        - 0.154
      - - 0.5235
        - 0.232
      - - 0.5361
        - 0.282
      - - 0.5489
        - 0.238
      - - 0.5618
        - 0.178
      - - 0.5754
        - 0.176
      - - 0.5891
        - 0.211
      - - 0.6034
        - 0.325
      - - 0.618
        - 0.419
      - - 0.6238
        - 0.337
      - - 0.6358
        - 0.41
      - - 0.6486
        - 0.724
      - - 0.6559
        - 1.0
      - - 0.6674
        - 0.661
      - - 0.6728
        - 0.487
      - - 0.6849
        - 0.403
      - - 0.7019
        - 0.456
      - - 0.7154
        - 0.499
      - - 0.7211
        - 0.437
      - - 0.7364
        - 0.486
      - - 0.7492
        - 0.551
      - - 0.7559
        - 0.448
      - - 0.7714
        - 0.527
      - - 0.7912
        - 0.585
      - - 0.8064
        - 0.492
      - - 0.821
        - 0.47
      - - 0.8336
        - 0.594
      - - 0.8477
        - 0.7
      - - 0.8595
        - 0.692
      - - 0.8768
        - 0.646
      - - 0.8876
        - 0.646
      - - 0.9031
        - 0.678
      - - 0.9206
        - 0.598
      - - 0.9314
        - 0.692
      - - 0.9516
        - 0.716
      - - 0.9549
        - 0.71
      - - 0.9723
        - 0.701
      - - 0.997
        - 0.681
      - - 1.0095
        - 0.84
      - - 1.0285
        - 0.783
      - - 1.0451
        - 0.924
      - - 1.0578
        - 0.814
      - - 1.0791
        - 0.83
      - - 1.0915
        - 0.996
      - - 1.1028
        - 0.974
      - - 1.1266
        - 0.921
      - - 1.1518
        - 0.816
      - - 1.1635
        - 1.006
      - - 1.1829
        - 0.857
      - - 1.2217
        - 1.012
reproduce:
  command: python3 findings/code/thirty-four-red-quasars-first-redshifts-hendrik/analyze.py
  files:
  - path: findings/code/thirty-four-red-quasars-first-redshifts-hendrik/analyze.py
    label: Overview and H alpha strengths (standard library only)
  - path: findings/code/thirty-four-red-quasars-first-redshifts-hendrik/redshifts.csv
    label: All 34 quasars
  - path: findings/code/thirty-four-red-quasars-first-redshifts-hendrik/spherex.csv
    label: SPHEREx photometry of five of them
  - path: findings/code/thirty-four-red-quasars-first-redshifts-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: SPHEREx spectral cube and single exposures from IRSA, AllWISE, a DESI DR1 spectrum of J1133-0127, Legacy Surveys images.
credit:
  observed_by: SPHEREx, WISE, IRSA, DESI, Legacy Surveys
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by measuring very red WISE sources without redshift in SPHEREx data
data:
  survey: SPHEREx
  release: quick release exposures
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - NED
  - Milliquas
  - SDSS DR18
  - DESI DR1
  - VizieR tables, including the Gaia quasar lists
  - OpenAlex full text
  result: No correct published redshift found for any of them. Some have color-based estimates. The automatic redshifts of J1133-0127 in DESI (1.640) and of J1107+3409 in SDSS (6.57) are wrong. SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
These are huge black holes that swallow large amounts of gas. Dust hides them, so in visible light they are only faint red dots, but in the infrared many of them are among the brightest objects known. Until now nobody had measured how far away they are. SPHEREx shows a strong hydrogen line in each of them, and its shift gives the distance.

## Evidence
- **Main line.** Each redshift rests on the broad H alpha line in single SPHEREx exposures. Other readings of that line, such as helium or Paschen lines, would require further lines that are missing.
- **Further lines.** For four of the five quasars plotted here, a second line in SPHEREx agrees with the redshift. For J1133-0127 it is the DESI spectrum, where eight absorption lines give the same value.
- **Test on known quasars.** We ran the same method blind on 24 quasars with published redshifts. 21 came out right. The other three have only rounded, estimated values in the catalog.

Output of the script:
- 34 redshifts from 0.40 to 3.38, median 1.95; 30 very likely, 2 likely, 2 possible
- WISEA J115329.48-343544.4, z 3.15: 1.618 ± 0.029 mJy at H alpha, 0.419 ± 0.010 mJy beside it
- WISEA J012332.54-224852.7, z 3.07: 1.655 ± 0.024 mJy at H alpha, 0.710 ± 0.011 mJy beside it
- WISEA J113324.32-012738.8, z 2.38: 1.080 ± 0.051 mJy at H alpha, 0.675 ± 0.028 mJy beside it
- WISEA J054829.41-384231.1, z 2.03: 1.228 ± 0.025 mJy at H alpha, 0.424 ± 0.012 mJy beside it
- WISEA J110731.22+340944.1, z 1.47: 0.513 ± 0.015 mJy at H alpha, 0.276 ± 0.008 mJy beside it

## Limits
- SPHEREx has low spectral resolution. The redshifts are good to about 1 percent.
- For most of the list, H alpha is the only strong line. Two of the 34 are only possible and two are likely.
- Lensing of J1133-0127 is not proven. There is no second image yet.

## Confidence
- **The five plotted redshifts:** very high.
- **The list as a whole:** high, see the confidence column in the table.

## What would help
Optical or infrared spectra of the brightest ones, and sharp images of J1133-0127 and J1153-3435 to look for lensing.
