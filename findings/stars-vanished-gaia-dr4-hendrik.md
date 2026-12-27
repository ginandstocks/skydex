---
id: stars-vanished-gaia-dr4-hendrik
name: 'Four stars that vanished around 2018 in Gaia DR4: two came back after years, one of a close pair is still missing, one went behind warm dust'
batch_count: 4
short_description: Four steady stars dropped out of sight in 2017 and 2018, two of them returned in 2020 and 2024
claim: Four stars were steady for years and then faded out of the Gaia DR4 light curves. J070116.6-224702 lost 91% of its light between February and December 2018 and is missing in ZTF images up to 2026, while its neighbor 2.6 arcsec away is unchanged. J052047.5+372553 disappeared in 2018 and came back in 2024. J173200.6-093946, the bluest star in its field, left no measurable light in 2018 and 2019 and returned in 2020. J230115.4+631316 faded in 2018 while warm dust appeared at 4.6 micron.
claim_type: new discovery
status: candidate
kind: vanishing-star-candidate
uat:
- Variable stars
- Eclipses
- Circumstellar dust
- Cataclysmic variable stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/stars-vanished-gaia-dr4-hendrik/cma2.webp
  cutouts:
  - src: findings/assets/stars-vanished-gaia-dr4-hendrik/cma2.webp
    label: CMa star, ZTF 2018 to 2026, only the neighbor is left
  - src: findings/assets/stars-vanished-gaia-dr4-hendrik/cma1.webp
    label: CMa star, Pan-STARRS 2010 to 2014, smoothed to ZTF sharpness, 35 arcsec wide
  - src: findings/assets/stars-vanished-gaia-dr4-hendrik/aur2.webp
    label: Aur star, ZTF 2021 and 2022
  - src: findings/assets/stars-vanished-gaia-dr4-hendrik/aur3.webp
    label: Aur star, ZTF 2023
  - src: findings/assets/stars-vanished-gaia-dr4-hendrik/aur4.webp
    label: Aur star, ZTF 2024 to 2026, back again
  - src: findings/assets/stars-vanished-gaia-dr4-hendrik/oph2.webp
    label: Oph star, ZTF 2019
  - src: findings/assets/stars-vanished-gaia-dr4-hendrik/oph5.webp
    label: Oph star, ZTF 2025 and 2026
  - src: findings/assets/stars-vanished-gaia-dr4-hendrik/cep1.webp
    label: Cep star, Pan-STARRS i band, 2010 to 2014, 56 arcsec wide
  - src: findings/assets/stars-vanished-gaia-dr4-hendrik/cep3.webp
    label: Cep star, ZTF i band, 2020 to 2025
  cutout_label: CMa star, ZTF 2018 to 2026, only the neighbor is left
  crosshair: true
  fov_arcsec: 35
  survey: auto
coords:
  ra_deg: 105.319063
  dec_deg: -22.783849
  epoch_mjd: 58461.0
identifiers:
- Gaia DR4 2928545063055876608
- Gaia DR4 187469584397778176
- Gaia DR4 4166532002735547136
- ZTF20aavdasu
- Gaia DR4 2207680603953013632
summary_rows:
- label: 'CMa: J070116.6-224702 (105.31906 -22.78385)'
  value: gone since 2018
  dim: red star, G 18.8, 2.6 arcsec from a neighbor
- label: 'Aur: J052047.5+372553 (80.19798 +37.43128)'
  value: gone from 2018 to late 2023
  dim: red star, G 19.6, short dips in 2017
- label: 'Oph: J173200.6-093946 (263.00261 -9.66288)'
  value: gone from 2018 to early 2020
  dim: blue star, G 19.4, g-r 0.73 in a reddened field
- label: 'Cep: J230115.4+631316 (345.31416 +63.22123)'
  value: nearly gone since 2018
  dim: G 18.1, W1-W2 from 0.1 to more than 1
viewer_data:
  export_pill: Gaia G and ZTF r, relative to the quiet level
  plot:
    mode: scatter
    x_label: Year
    y_label: Brightness (quiet level = 1)
    series:
    - label: Aur star
      color: '#c98a1b'
      style: points
      points:
      - - 2014.685
        - 1.005
      - - 2015.154
        - 0.973
      - - 2015.154
        - 1.005
      - - 2015.235
        - 0.996
      - - 2015.294
        - 0.969
      - - 2015.295
        - 0.991
      - - 2015.664
        - 1.007
      - - 2015.752
        - 1.0
      - - 2015.804
        - 1.012
      - - 2015.804
        - 1.03
      - - 2016.182
        - 0.925
      - - 2016.182
        - 0.956
      - - 2016.278
        - 1.045
      - - 2016.279
        - 1.038
      - - 2016.693
        - 1.007
      - - 2016.693
        - 0.959
      - - 2016.826
        - 1.0
      - - 2016.826
        - 0.983
      - - 2016.826
        - 0.98
      - - 2017.078
        - 0.94
      - - 2017.079
        - 0.972
      - - 2017.115
        - 0.732
      - - 2017.116
        - 0.652
      - - 2017.211
        - 0.784
      - - 2017.211
        - 0.716
      - - 2017.582
        - 0.954
      - - 2017.582
        - 0.951
      - - 2017.582
        - 0.952
      - - 2017.628
        - 1.057
      - - 2017.628
        - 0.963
      - - 2017.722
        - 0.658
      - - 2017.722
        - 0.692
      - - 2018.101
        - 0.673
      - - 2018.101
        - 0.656
      - - 2018.666
        - 0.176
      - - 2018.705
        - -0.089
      - - 2018.711
        - 0.096
      - - 2018.732
        - 0.224
      - - 2018.833
        - 0.02
      - - 2018.85
        - -0.088
      - - 2018.858
        - 0.018
      - - 2018.921
        - -0.334
      - - 2019.663
        - 0.204
      - - 2019.729
        - 0.343
      - - 2019.759
        - 0.131
      - - 2019.767
        - 0.192
      - - 2019.767
        - 0.278
      - - 2019.816
        - 0.263
      - - 2020.72
        - 0.053
      - - 2020.72
        - 0.126
      - - 2020.805
        - 0.017
      - - 2021.695
        - -0.13
      - - 2021.714
        - -0.074
      - - 2021.793
        - -0.092
      - - 2021.829
        - 0.025
      - - 2021.845
        - -0.022
      - - 2021.85
        - -0.087
      - - 2022.593
        - -0.055
      - - 2022.738
        - -0.107
      - - 2022.743
        - -0.212
      - - 2022.751
        - -0.114
      - - 2022.765
        - -0.058
      - - 2022.88
        - -0.062
      - - 2023.704
        - -0.135
      - - 2023.71
        - -0.11
      - - 2023.732
        - -0.055
      - - 2023.737
        - -0.014
      - - 2023.784
        - 0.03
      - - 2023.795
        - -0.044
      - - 2023.8
        - -0.074
      - - 2024.668
        - 1.084
      - - 2024.676
        - 0.993
      - - 2024.69
        - 0.983
      - - 2025.582
        - 1.004
      - - 2026.601
        - 0.936
    - label: Oph star
      color: '#4f7fc0'
      style: points
      points:
      - - 2015.142
        - 1.0
      - - 2015.221
        - 1.08
      - - 2015.282
        - 0.941
      - - 2015.677
        - 0.928
      - - 2015.678
        - 0.87
      - - 2015.766
        - 0.867
      - - 2015.766
        - 0.95
      - - 2015.817
        - 0.882
      - - 2015.817
        - 0.91
      - - 2016.17
        - 0.915
      - - 2016.261
        - 0.904
      - - 2016.575
        - 0.84
      - - 2016.575
        - 0.612
      - - 2016.576
        - 0.696
      - - 2016.576
        - 0.591
      - - 2016.597
        - 0.646
      - - 2016.598
        - 0.776
      - - 2016.598
        - 0.59
      - - 2016.706
        - 0.636
      - - 2016.706
        - 0.574
      - - 2016.812
        - 0.608
      - - 2016.812
        - 0.732
      - - 2016.835
        - 0.663
      - - 2016.835
        - 0.642
      - - 2016.836
        - 0.574
      - - 2016.836
        - 0.603
      - - 2017.071
        - 0.228
      - - 2017.071
        - 0.25
      - - 2018.379
        - 0.034
      - - 2018.455
        - -0.068
      - - 2018.458
        - 0.005
      - - 2018.597
        - 0.035
      - - 2019.075
        - -0.04
      - - 2019.075
        - 0.099
      - - 2019.078
        - -0.054
      - - 2019.482
        - -0.044
      - - 2019.482
        - -0.004
      - - 2019.482
        - -0.049
      - - 2019.482
        - -0.006
      - - 2019.769
        - -0.128
      - - 2020.066
        - 0.054
      - - 2020.066
        - -0.077
      - - 2020.178
        - 0.119
      - - 2020.459
        - 0.591
      - - 2020.541
        - 0.713
      - - 2020.544
        - 0.72
      - - 2020.839
        - 0.761
      - - 2020.839
        - 0.801
      - - 2021.093
        - 1.099
      - - 2021.095
        - 0.963
      - - 2021.279
        - 0.8
      - - 2021.36
        - 0.833
      - - 2021.442
        - 0.996
      - - 2021.511
        - 1.017
      - - 2021.757
        - 0.852
      - - 2021.828
        - 0.978
      - - 2021.828
        - 0.862
      - - 2021.828
        - 0.847
      - - 2022.398
        - 0.98
      - - 2022.412
        - 0.937
      - - 2022.494
        - 1.017
      - - 2022.565
        - 0.914
      - - 2022.805
        - 0.564
      - - 2023.14
        - 0.902
      - - 2023.209
        - 0.929
      - - 2023.384
        - 0.713
      - - 2023.389
        - 0.693
      - - 2023.389
        - 0.753
      - - 2023.517
        - 0.727
      - - 2024.118
        - 0.738
      - - 2024.216
        - 0.804
      - - 2024.216
        - 0.822
      - - 2024.257
        - 0.848
      - - 2024.416
        - 0.748
      - - 2025.155
        - 1.0
      - - 2025.224
        - 1.006
      - - 2025.229
        - 0.951
      - - 2025.33
        - 0.954
      - - 2025.391
        - 0.966
      - - 2025.401
        - 1.016
      - - 2025.401
        - 0.988
      - - 2026.122
        - 0.707
      - - 2026.218
        - 0.859
      - - 2026.218
        - 0.779
      - - 2026.228
        - 0.755
      - - 2026.371
        - 0.828
      - - 2026.39
        - 0.934
      - - 2026.524
        - 0.918
    - label: Cma star
      color: '#c2513f'
      style: points
      points:
      - - 2014.724
        - 0.988
      - - 2014.822
        - 0.977
      - - 2014.822
        - 0.989
      - - 2014.932
        - 1.008
      - - 2014.932
        - 0.997
      - - 2014.932
        - 1.018
      - - 2014.932
        - 1.001
      - - 2014.975
        - 1.052
      - - 2014.975
        - 1.002
      - - 2014.976
        - 1.026
      - - 2014.976
        - 0.995
      - - 2014.976
        - 1.025
      - - 2015.129
        - 1.033
      - - 2015.13
        - 1.013
      - - 2015.195
        - 1.017
      - - 2015.283
        - 1.013
      - - 2015.389
        - 1.022
      - - 2015.389
        - 0.992
      - - 2015.562
        - 0.999
      - - 2015.563
        - 0.983
      - - 2015.563
        - 0.992
      - - 2015.564
        - 0.924
      - - 2015.578
        - 0.989
      - - 2015.578
        - 0.884
      - - 2015.579
        - 0.982
      - - 2015.702
        - 1.003
      - - 2015.768
        - 1.018
      - - 2015.852
        - 0.972
      - - 2015.853
        - 1.0
      - - 2015.983
        - 1.0
      - - 2015.983
        - 1.033
      - - 2015.984
        - 1.009
      - - 2015.984
        - 1.015
      - - 2015.985
        - 0.996
      - - 2015.985
        - 0.991
      - - 2015.986
        - 0.984
      - - 2016.005
        - 1.028
      - - 2016.006
        - 1.036
      - - 2016.006
        - 1.008
      - - 2016.006
        - 0.997
      - - 2016.007
        - 0.979
      - - 2016.007
        - 1.006
      - - 2016.008
        - 0.974
      - - 2016.008
        - 0.991
      - - 2016.008
        - 0.999
      - - 2016.16
        - 1.016
      - - 2016.16
        - 1.029
      - - 2016.235
        - 1.086
      - - 2016.235
        - 1.013
      - - 2016.313
        - 0.976
      - - 2016.427
        - 0.994
      - - 2016.427
        - 1.025
      - - 2016.456
        - 0.984
      - - 2016.457
        - 1.02
      - - 2016.59
        - 0.99
      - - 2016.59
        - 0.981
      - - 2016.616
        - 1.019
      - - 2016.617
        - 1.019
      - - 2016.732
        - 0.971
      - - 2016.883
        - 0.979
      - - 2016.883
        - 0.998
      - - 2017.033
        - 1.002
      - - 2017.034
        - 0.975
      - - 2017.034
        - 1.007
      - - 2017.034
        - 1.089
      - - 2017.035
        - 0.971
      - - 2017.035
        - 0.976
      - - 2017.035
        - 1.002
      - - 2017.036
        - 1.006
      - - 2017.036
        - 1.002
      - - 2017.037
        - 0.987
      - - 2017.037
        - 1.006
      - - 2017.037
        - 1.006
      - - 2017.037
        - 1.002
      - - 2017.038
        - 0.986
      - - 2017.038
        - 0.997
      - - 2017.039
        - 0.994
      - - 2017.039
        - 1.004
      - - 2017.04
        - 0.987
      - - 2017.041
        - 0.987
      - - 2017.042
        - 0.991
      - - 2017.044
        - 0.951
      - - 2017.044
        - 1.004
      - - 2017.045
        - 0.999
      - - 2017.046
        - 1.01
      - - 2017.046
        - 0.994
      - - 2017.047
        - 0.99
      - - 2017.047
        - 0.992
      - - 2017.047
        - 0.989
      - - 2017.048
        - 1.007
      - - 2017.048
        - 1.002
      - - 2017.048
        - 0.994
      - - 2017.049
        - 0.967
      - - 2017.049
        - 1.004
      - - 2017.05
        - 0.99
      - - 2017.05
        - 0.983
      - - 2017.05
        - 1.012
      - - 2017.05
        - 1.002
      - - 2017.051
        - 1.012
      - - 2017.052
        - 0.975
      - - 2017.191
        - 0.947
      - - 2017.274
        - 1.011
      - - 2017.464
        - 1.13
      - - 2017.464
        - 1.0
      - - 2017.465
        - 0.983
      - - 2017.483
        - 0.977
      - - 2017.484
        - 0.995
      - - 2017.484
        - 0.993
      - - 2017.484
        - 0.995
      - - 2017.617
        - 1.028
      - - 2017.617
        - 0.991
      - - 2017.654
        - 1.003
      - - 2017.762
        - 1.004
      - - 2017.846
        - 0.98
      - - 2017.846
        - 0.968
      - - 2017.914
        - 0.982
      - - 2017.914
        - 0.997
      - - 2018.067
        - 1.009
      - - 2018.067
        - 1.002
      - - 2018.068
        - 1.012
      - - 2018.068
        - 1.003
      - - 2018.105
        - 1.019
      - - 2018.105
        - 1.012
      - - 2018.105
        - 1.054
      - - 2018.105
        - 1.022
      - - 2018.106
        - 1.051
      - - 2018.945
        - 0.087
    - label: Cep star
      color: '#8e5fa8'
      style: points
      points:
      - - 2014.646
        - 0.965
      - - 2014.905
        - 0.99
      - - 2014.905
        - 1.008
      - - 2015.007
        - 1.066
      - - 2015.08
        - 1.038
      - - 2015.081
        - 1.069
      - - 2015.163
        - 1.009
      - - 2015.277
        - 1.08
      - - 2015.277
        - 1.034
      - - 2015.346
        - 0.998
      - - 2015.346
        - 0.996
      - - 2015.623
        - 1.054
      - - 2015.732
        - 0.984
      - - 2015.733
        - 1.006
      - - 2015.777
        - 1.098
      - - 2015.89
        - 1.029
      - - 2015.939
        - 0.988
      - - 2015.939
        - 0.994
      - - 2016.037
        - 1.037
      - - 2016.038
        - 1.03
      - - 2016.118
        - 1.017
      - - 2016.118
        - 1.033
      - - 2016.196
        - 1.025
      - - 2016.196
        - 1.027
      - - 2016.316
        - 1.081
      - - 2016.316
        - 1.103
      - - 2016.316
        - 1.073
      - - 2016.388
        - 1.038
      - - 2016.388
        - 1.037
      - - 2016.493
        - 0.969
      - - 2016.493
        - 0.972
      - - 2016.766
        - 0.901
      - - 2016.766
        - 0.903
      - - 2016.808
        - 0.934
      - - 2016.808
        - 0.95
      - - 2016.973
        - 0.988
      - - 2017.157
        - 1.002
      - - 2017.231
        - 0.912
      - - 2017.231
        - 0.937
      - - 2017.353
        - 1.007
      - - 2017.354
        - 0.994
      - - 2017.354
        - 0.988
      - - 2017.625
        - 0.988
      - - 2017.626
        - 0.942
      - - 2017.685
        - 0.991
      - - 2017.798
        - 0.936
      - - 2017.799
        - 0.938
      - - 2017.839
        - 0.92
      - - 2017.948
        - 1.001
      - - 2017.948
        - 0.984
      - - 2018.009
        - 0.739
      - - 2018.196
        - 0.671
      - - 2018.196
        - 0.726
      - - 2018.267
        - 0.647
      - - 2018.267
        - 0.638
      - - 2018.978
        - 0.158
      - - 2018.978
        - 0.167
reproduce:
  command: python3 findings/code/stars-vanished-gaia-dr4-hendrik/analyze.py
  files:
  - path: findings/code/stars-vanished-gaia-dr4-hendrik/analyze.py
    label: Summary of all numbers (standard library only)
  - path: findings/code/stars-vanished-gaia-dr4-hendrik/gaia.csv
    label: Gaia DR4 epoch photometry of all four stars
  - path: findings/code/stars-vanished-gaia-dr4-hendrik/ztf_images.csv
    label: Aperture photometry on ZTF images, Aur and Oph
  - path: findings/code/stars-vanished-gaia-dr4-hendrik/neowise.csv
    label: NEOWISE single exposures, CMa and Cep
  - path: findings/code/stars-vanished-gaia-dr4-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Gaia DR4 epoch photometry from the public LSDB mirror, ZTF science images and NEOWISE exposures from IRSA, Pan-STARRS images and catalog.
credit:
  observed_by: ESA Gaia, DPAC, LSDB, Zwicky Transient Facility, NEOWISE, IRSA, Pan-STARRS
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching Gaia DR4 for light curves that stop early
data:
  survey: Gaia, ZTF, NEOWISE
  release: Gaia DR4 epoch photometry, public ZTF images
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position, with the tables under findings/code
  - AAVSO VSX (mirror copy, not up to date)
  - Transient Name Server (mirror copy)
  - Gaia alerts
  - OpenAlex and Zenodo
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: No report of any of the four fadings found. The Cep star is in VSX as a young star candidate, without a light curve. ZTF issued automatic alerts for the return of the Oph star. SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
Stars do not simply switch off, so a star that is suddenly missing always has a story. These four were steady for years and then disappeared around 2018. Two came back after about two and five years. A star cannot go out and return unchanged, so something must have covered it, or a stream of gas that made it shine stopped for a while. The third is one of two stars that sit close together in the sky, and today only its neighbor is left. The fourth went dark while warm dust appeared around it.

## Evidence
- **Gaia** measured the quiet level and the beginning of the fade of all four stars.
- **ZTF images** show that the stars are really missing, not just skipped by a catalog. The neighbor stars keep their brightness.
- **NEOWISE** shows the CMa star fading at the same time at 3.4 micron. For the Cep star, the light at 4.6 micron first rose while the visible light dropped.

Output of the script:
- aur: Gaia G 19.57 before 2016.9 (19 visits, median deviation 0.019); last visit 2018.10 at G 20.03, 66% of the light
- oph: Gaia G 19.34 before 2015.6 (3 visits, median deviation 0.066); last visit 2017.07 at G 20.85, 25% of the light
- cma: Gaia G 18.83 before 2018.3 (126 visits, median deviation 0.013); last visit 2018.94 at G 21.48, 9% of the light
- cep: Gaia G 18.12 before 2017.9 (48 visits, median deviation 0.036); last visit 2018.98 at G 20.06, 17% of the light
- aur: ZTF r images 2018 to 2020: 10.8 ± 3.8% of the normal light, 14 images
- aur: ZTF r images 2020 to 2024: -5.2 ± 2.1% of the normal light, 22 images
- aur: ZTF r images 2024 to 2027: 102.3 ± 7.1% of the normal light, 5 images
- oph: ZTF r images 2018 to 2020: -1.2 ± 1.4% of the normal light, 12 images
- oph: ZTF r images 2020.4 to 2020.6: 69.4 ± 4.0% of the normal light, 3 images
- oph: ZTF r images 2021 to 2027: 88.6 ± 1.0% of the normal light, 40 images
- cma: NEOWISE 3.4 micron: 2014 to 2017.9: 14.74, 2018.3 to 2020: 15.62, 2022 to 2025: 15.15
- cma: NEOWISE 4.6 micron: 2014 to 2017.9: 14.64, 2018.3 to 2020: 15.03, 2022 to 2025: 14.83
- cep: NEOWISE 3.4 micron: 2014 to 2017.9: 13.39, 2018.3 to 2020: 14.19, 2022 to 2025: 15.07
- cep: NEOWISE 4.6 micron: 2014 to 2017.9: 13.29, 2018.3 to 2020: 12.96, 2022 to 2025: 13.70

## What they may be
- **CMa and Cep stars:** probably covered by dust close to the star. The CMa pair still sends more light at 3.4 micron than the neighbor alone should.
- **Aur star:** short dips in 2017 came before the long gap. A ring of dust with a ragged edge that slowly moved across the star would explain both.
- **Oph star:** its blue color suggests a close pair in which gas flows onto a compact star. When the flow stops, the light goes out.

## Limits
- There is no spectrum of any of the four stars, so the causes are not proven.
- Gaia DR4 ends in January 2020, and there are gaps between the last Gaia visit and the first ZTF image.
- The Aur star lies in the glare of a very bright star, which makes its ZTF points noisy. In 2019 a weak rest of light is possible.
- For the CMa star, ZTF cannot separate the pair well. The evidence is the last Gaia visit and the shape and position of the remaining light.

## Confidence
- **Real fadings:** very high for all four.
- **Dust as the cause for the CMa, Aur and Cep stars:** moderate to high.
- **Accreting pair for the Oph star:** moderate.

## What would help
Spectra of the two stars that are back, and a sharp near-infrared image of the CMa pair.
