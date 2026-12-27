---
id: nuclear-flare-j1150-hendrik
name: 'WISEA J115021.04-334344.9: quiet galaxy nucleus that flared in 2017, with dust glowing for years afterwards'
short_description: Five times brighter in visible light in July 2017, then seven times brighter at 4.6 micron
claim: The nucleus of the compact galaxy WISEA J115021.04-334344.9 was constant in Gaia until early 2017, rose to five times its light by July 2017 and faded smoothly for more than two years. The infrared followed, reached seven times the quiet level at 4.6 micron in 2018 and 2019, and was almost back to normal by 2024. No earlier report was found. This is most likely an outburst at the central black hole, such as a torn star or a sudden feeding episode.
claim_type: new discovery
status: candidate
kind: nuclear-transient
uat:
- Tidal disruption
- Active galactic nuclei
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/nuclear-flare-j1150-hendrik/a2.webp
  cutouts:
  - src: findings/assets/nuclear-flare-j1150-hendrik/a2.webp
    label: NEOWISE, 2017 to 2019, during the flare
  - src: findings/assets/nuclear-flare-j1150-hendrik/a1.webp
    label: WISE 3.4 and 4.6 micron, until 2016, 110 arcsec wide
  - src: findings/assets/nuclear-flare-j1150-hendrik/a3.webp
    label: NEOWISE, 2021 to 2024, fading
  - src: findings/assets/nuclear-flare-j1150-hendrik/field.webp
    label: Legacy Surveys color image, 79 arcsec wide
  cutout_label: NEOWISE, 2017 to 2019, during the flare
  crosshair: true
  fov_arcsec: 110
  survey: auto
coords:
  ra_deg: 177.58766
  dec_deg: -33.72912
  epoch_mjd: 57949.0
identifiers:
- WISEA J115021.04-334344.9
- Gaia DR4 3465417658680534144
summary_rows:
- label: Visible light
  value: G 20.49 to 18.71 in July 2017
  dim: Gaia DR4, constant from 2014 to early 2017
- label: Infrared
  value: 6.6 times at 3.4 micron, 7.3 times at 4.6 micron
  dim: NEOWISE, peak in 2018 and 2019
- label: Distance
  value: z about 0.136
  dim: two hydrogen lines in low-resolution Gaia spectra, not confirmed by a proper spectrum
viewer_data:
  export_pill: Gaia and NEOWISE light curves
  plot:
    mode: scatter
    x_label: Year
    y_label: Brightness (quiet level = 1)
    series:
    - label: Gaia G
      color: '#7a8090'
      style: points
      points:
      - - 2014.635
        - 1.145
      - - 2014.635
        - 0.99
      - - 2014.635
        - 1.119
      - - 2014.636
        - 1.066
      - - 2014.636
        - 1.058
      - - 2014.636
        - 1.051
      - - 2014.637
        - 1.104
      - - 2014.861
        - 1.049
      - - 2014.862
        - 1.038
      - - 2014.884
        - 0.951
      - - 2014.99
        - 0.984
      - - 2014.991
        - 0.985
      - - 2015.078
        - 1.0
      - - 2015.078
        - 1.019
      - - 2015.132
        - 1.023
      - - 2015.133
        - 0.946
      - - 2015.133
        - 0.946
      - - 2015.569
        - 0.986
      - - 2015.57
        - 0.925
      - - 2015.621
        - 0.992
      - - 2015.621
        - 1.081
      - - 2015.884
        - 1.009
      - - 2015.923
        - 1.013
      - - 2015.924
        - 1.046
      - - 2016.019
        - 0.932
      - - 2016.019
        - 0.986
      - - 2016.123
        - 0.985
      - - 2016.123
        - 0.985
      - - 2016.124
        - 1.029
      - - 2016.124
        - 1.068
      - - 2016.155
        - 0.955
      - - 2016.155
        - 0.996
      - - 2016.156
        - 0.949
      - - 2016.156
        - 0.92
      - - 2016.357
        - 1.027
      - - 2016.357
        - 1.111
      - - 2016.401
        - 0.975
      - - 2016.504
        - 1.013
      - - 2016.61
        - 0.941
      - - 2016.909
        - 0.961
      - - 2016.961
        - 1.062
      - - 2017.048
        - 0.858
      - - 2017.383
        - 1.619
      - - 2017.383
        - 1.65
      - - 2017.447
        - 3.212
      - - 2017.535
        - 5.162
      - - 2017.653
        - 3.788
      - - 2017.654
        - 3.999
      - - 2017.654
        - 3.791
      - - 2017.654
        - 3.753
      - - 2017.655
        - 3.926
      - - 2017.665
        - 3.743
      - - 2017.666
        - 3.719
      - - 2017.666
        - 3.719
      - - 2017.666
        - 3.702
      - - 2017.667
        - 3.767
      - - 2017.667
        - 3.641
      - - 2017.935
        - 2.585
      - - 2017.999
        - 2.65
      - - 2017.999
        - 2.635
      - - 2018.077
        - 2.457
      - - 2018.077
        - 2.425
      - - 2018.412
        - 2.138
      - - 2018.413
        - 2.278
      - - 2018.489
        - 2.023
      - - 2018.564
        - 1.966
      - - 2018.565
        - 1.997
      - - 2019.038
        - 1.828
      - - 2019.038
        - 1.754
      - - 2019.105
        - 1.739
      - - 2019.105
        - 1.757
      - - 2019.443
        - 1.489
      - - 2019.443
        - 1.622
      - - 2019.53
        - 1.547
      - - 2019.542
        - 1.61
      - - 2019.543
        - 1.416
      - - 2019.613
        - 1.471
      - - 2019.614
        - 1.487
      - - 2019.949
        - 1.582
    - label: NEOWISE 3.4 micron
      color: '#c98a1b'
      style: points
      points:
      - - 2014.014
        - 1.046
      - - 2014.496
        - 0.972
      - - 2015.012
        - 1.046
      - - 2015.488
        - 0.762
      - - 2016.009
        - 0.956
      - - 2016.47
        - 1.064
      - - 2017.008
        - 0.868
      - - 2017.456
        - 2.983
      - - 2018.006
        - 6.14
      - - 2018.443
        - 6.43
      - - 2019.009
        - 5.28
      - - 2020.006
        - 4.178
      - - 2021.006
        - 2.685
      - - 2021.442
        - 2.389
      - - 2022.009
        - 1.956
      - - 2022.447
        - 1.863
      - - 2023.005
        - 1.437
      - - 2023.443
        - 1.378
      - - 2024.009
        - 1.495
    - label: NEOWISE 4.6 micron
      color: '#c2513f'
      style: points
      points:
      - - 2014.014
        - 0.888
      - - 2014.496
        - 1.186
      - - 2015.012
        - 1.023
      - - 2015.488
        - 0.892
      - - 2016.009
        - 0.993
      - - 2016.47
        - 1.037
      - - 2017.008
        - 1.029
      - - 2017.456
        - 2.424
      - - 2018.006
        - 6.647
      - - 2018.443
        - 7.135
      - - 2019.009
        - 7.513
      - - 2020.006
        - 5.503
      - - 2021.006
        - 3.899
      - - 2021.442
        - 3.596
      - - 2022.009
        - 2.688
      - - 2022.447
        - 2.37
      - - 2023.005
        - 1.995
      - - 2023.443
        - 1.639
      - - 2024.009
        - 1.491
reproduce:
  command: python3 findings/code/nuclear-flare-j1150-hendrik/analyze.py
  files:
  - path: findings/code/nuclear-flare-j1150-hendrik/analyze.py
    label: Brightness relative to the quiet level (standard library only)
  - path: findings/code/nuclear-flare-j1150-hendrik/gaia.csv
    label: Gaia DR4 epoch photometry
  - path: findings/code/nuclear-flare-j1150-hendrik/neowise.csv
    label: NEOWISE single exposures
  - path: findings/code/nuclear-flare-j1150-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Gaia DR4 epoch photometry from the public LSDB mirror, NEOWISE single exposures from IRSA, unWISE images from the Legacy Surveys viewer.
credit:
  observed_by: ESA Gaia, DPAC, LSDB, NEOWISE, IRSA, unWISE, Legacy Surveys
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching all Gaia DR4 light curves for unreported brightenings
data:
  survey: Gaia, NEOWISE
  release: Gaia DR4 epoch photometry, NEOWISE single exposures
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - Transient Name Server (mirror copy)
  - Gaia alerts
  - Infrared flare catalogs MIRONG and Flaires
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex and Zenodo
  - web search
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: No report of the flare found. SIMBAD and NED could not be queried.
reported_to: not yet
---

## Plain-language summary
For years nothing happened in this small galaxy. In spring 2017 its center suddenly became brighter, reached five times its normal light in July and then faded over years. The infrared light came later and lasted longer, because dust around the center was heated and kept glowing. This happens when a black hole tears a star apart or suddenly swallows a lot of gas.

## Evidence
- **Two space telescopes** see the outburst independently.
- **Position.** The extra light sits in the center of the galaxy to within about 2 milliarcseconds, from Gaia single positions. This was measured in a separate analysis and is not part of the script.
- **Hydrogen.** Low-resolution Gaia spectra of the extra light show a strong line at 746 nm and a weaker one near 550 nm. Read as H alpha and H beta, both give z of about 0.136.
- **Too bright in the infrared for a supernova.** At that distance the 4.6 micron peak is near absolute magnitude -26 (Vega).

Output of the script:
- Gaia: quiet G 20.49, brightest 18.71 = 5.2 times the quiet light, last points 1.5 times
- NEOWISE 3.4 micron: quiet 15.63 mag; 2014.0: 1.0, 2014.5: 1.0, 2015.0: 1.0, 2015.5: 0.8, 2016.0: 1.0, 2016.5: 1.1, 2017.0: 0.9, 2017.5: 3.0, 2018.0: 6.1, 2018.5: 6.4, 2019.0: 5.3, 2020.0: 4.2, 2021.0: 2.7, 2021.5: 2.4, 2022.0: 2.0, 2022.5: 1.9, 2023.0: 1.4, 2023.5: 1.4, 2024.0: 1.5
- NEOWISE 4.6 micron: quiet 15.02 mag; 2014.0: 0.9, 2014.5: 1.2, 2015.0: 1.0, 2015.5: 0.9, 2016.0: 1.0, 2016.5: 1.0, 2017.0: 1.0, 2017.5: 2.4, 2018.0: 6.6, 2018.5: 7.1, 2019.0: 7.5, 2020.0: 5.5, 2021.0: 3.9, 2021.5: 3.6, 2022.0: 2.7, 2022.5: 2.4, 2023.0: 2.0, 2023.5: 1.6, 2024.0: 1.5

## Limits
- The redshift needs a proper spectrum. Gaia's spectra are very coarse.
- The peak falls between two Gaia visits, so the true maximum may have been higher.
- We cannot tell a torn star from a nucleus that switched on for another reason.

## Confidence
- **Outburst in the nucleus:** very high.
- **Caused by the central black hole:** high.
- **Torn star:** open.

## What would help
A spectrum of the galaxy, and visible light curves from ASAS-SN or ATLAS for mid 2017.
