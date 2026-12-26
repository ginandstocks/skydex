---
id: three-nearby-infrared-flares-hendrik
name: Three nearby galaxy nuclei with large infrared flares, one of them at 60 Mpc
batch_count: 3
short_description: CGCG 539-025, WISEA J174315.21-681609.5 and CGCG 533-016 rose 5 to 7 times at 4.6 micron, likely torn stars
claim: Three quiet nuclei in nearby galaxies flared in NEOWISE data. CGCG 539-025 (z = 0.0144, about 60 Mpc) rose 7.1 times at 4.6 micron from mid 2016 to early 2018 and faded for six years. WISEA J174315.21-681609.5 (z = 0.0408) rose 6.9 times in 2021 and 2022 and fades smoothly. In both, the extra light cooled steadily, as expected for a dust echo of a tidal disruption event. CGCG 533-016 (z = 0.050) rose in two steps to 5.2 times by late 2023, which could also be an awakening nucleus.
claim_type: new candidates
status: candidate
kind: tidal-disruption-event-flare
uat:
- Tidal disruption
- Infrared galaxies
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/three-nearby-infrared-flares-hendrik/field.webp
  cutouts:
  - src: findings/assets/three-nearby-infrared-flares-hendrik/field.webp
    label: CGCG 539-025 in Pan-STARRS, 80 arcsec wide, north up, east left
  - src: findings/assets/three-nearby-infrared-flares-hendrik/field.webp
    label: WISEA J174315.21-681609.5 in the Digitized Sky Survey, 80 arcsec wide, north up, east left
  cutout_label: CGCG 539-025 in Pan-STARRS, 80 arcsec wide, north up, east left
  crosshair: true
  fov_arcsec: 80
  survey: auto
coords:
  ra_deg: 36.7215
  dec_deg: 41.6903
  epoch_mjd: 58137.0
identifiers:
- CGCG 539-025
- WISEA J174315.21-681609.5
- CGCG 533-016
summary_rows:
- label: CGCG 539-025 (36.7215 +41.6903)
  value: 5.0 to 35.6 mJy at 4.6 micron
  dim: peak January 2018, 8.2 mJy in January 2024
- label: WISEA J174315.21-681609.5 (265.8133 -68.2693)
  value: 2.44 to 16.9 mJy at 4.6 micron
  dim: peak March 2022, 8.35 mJy in March 2024
- label: CGCG 533-016 (355.0956 +43.2534)
  value: 1.59 to 8.31 mJy at 4.6 micron
  dim: steps in 2018 and 2021, highest value December 2023
- label: Quiet scatter before
  value: 1 to 2%
  dim: 6 to 15 epochs per galaxy
viewer_data:
  export_pill: NEOWISE light curves at 4.6 micron
  plot:
    mode: scatter
    x_label: Year
    y_label: Brightness at 4.6 micron (quiet level = 1)
    series:
    - label: WISEA J174315.21-681609.5
      color: '#c98a1b'
      style: points
      points:
      - - 2014.22
        - 1.016
      - - 2014.71
        - 0.988
      - - 2015.21
        - 1.016
      - - 2015.7
        - 0.984
      - - 2016.21
        - 1.008
      - - 2016.68
        - 0.996
      - - 2017.21
        - 0.996
      - - 2017.67
        - 0.996
      - - 2018.21
        - 1.0
      - - 2018.66
        - 1.0
      - - 2019.21
        - 0.988
      - - 2019.66
        - 1.02
      - - 2020.21
        - 1.02
      - - 2020.66
        - 0.955
      - - 2021.21
        - 1.016
      - - 2021.66
        - 5.607
      - - 2022.21
        - 6.918
      - - 2022.66
        - 6.254
      - - 2023.21
        - 5.225
      - - 2023.66
        - 4.311
      - - 2024.21
        - 3.422
    - label: CGCG 539-025
      color: '#c8432b'
      style: points
      points:
      - - 2014.09
        - 1.011
      - - 2014.61
        - 1.033
      - - 2015.09
        - 1.003
      - - 2015.61
        - 0.983
      - - 2016.07
        - 0.973
      - - 2016.61
        - 0.997
      - - 2017.06
        - 3.334
      - - 2017.61
        - 6.285
      - - 2018.05
        - 7.099
      - - 2018.61
        - 6.63
      - - 2019.04
        - 6.349
      - - 2019.61
        - 5.942
      - - 2020.04
        - 4.706
      - - 2020.61
        - 3.172
      - - 2021.04
        - 2.913
      - - 2021.61
        - 2.859
      - - 2022.05
        - 2.646
      - - 2022.61
        - 2.181
      - - 2023.04
        - 2.026
      - - 2023.61
        - 1.781
      - - 2024.04
        - 1.633
    - label: CGCG 533-016
      color: '#3f8f5a'
      style: points
      points:
      - - 2014.01
        - 1.013
      - - 2014.52
        - 1.0
      - - 2015.01
        - 1.031
      - - 2015.52
        - 0.987
      - - 2016.0
        - 1.025
      - - 2016.52
        - 1.0
      - - 2016.98
        - 1.0
      - - 2017.52
        - 0.981
      - - 2017.97
        - 1.239
      - - 2018.52
        - 1.78
      - - 2018.96
        - 2.05
      - - 2019.52
        - 1.943
      - - 2019.96
        - 1.849
      - - 2020.51
        - 1.969
      - - 2020.96
        - 1.969
      - - 2021.52
        - 2.396
      - - 2021.96
        - 3.73
      - - 2022.52
        - 3.409
      - - 2022.96
        - 3.836
      - - 2023.52
        - 4.679
      - - 2023.96
        - 5.226
      - - 2024.52
        - 4.189
reproduce:
  command: python3 findings/code/three-nearby-infrared-flares-hendrik/analyze.py
  files:
  - path: findings/code/three-nearby-infrared-flares-hendrik/analyze.py
    label: Flare factors and temperatures (standard library only)
  - path: findings/code/three-nearby-infrared-flares-hendrik/neowise.csv
    label: NEOWISE epochs
  - path: findings/code/three-nearby-infrared-flares-hendrik/spherex.csv
    label: SPHEREx visits
  - path: findings/code/three-nearby-infrared-flares-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE single exposure catalog and SPHEREx cutouts from IRSA.
credit:
  observed_by: NEOWISE and SPHEREx (NASA/JPL-Caltech, IPAC), Pan-STARRS, Digitized Sky Survey
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, in a search of 470,579 nearby galaxies
data:
  survey: NEOWISE, SPHEREx
  release: NEOWISE 2024 release, SPHEREx quick release
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - Flaires catalog of infrared flares (Necker et al. 2025)
  - Infrared tidal disruption list of Masterson et al. 2024
  - NED
  - Milliquas
  - OpenAlex
  - ZTF via ALeRCE
  result: None of the three flares is listed. TNS and SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
For years the centers of these galaxies did not change in infrared light. Then they became five to seven times brighter within months. A likely cause is a star that came too close to the central black hole and was torn apart. The flash heats dust around the black hole, and we see that dust glow and cool. CGCG 539-025 is only about 200 million light-years away. Few such events are known that close.

## Evidence
- **Quiet before.** 6 to 15 epochs per galaxy agree within about 2% in both bands.
- **Smooth flares.** CGCG 539-025 and WISEA J174315.21-681609.5 show a fast rise, one peak and a long decline in both bands.
- **Cooling.** Their extra light turns redder with time. The color temperature fell from about 1170 to 650 K and from about 960 to 710 K.
- **Nuclear position.** For WISEA J174315.21-681609.5, the added light in unWISE images lies within 0.3 arcsec of the nucleus.
- **Too bright for an ordinary supernova.** CGCG 539-025 reached about 1e43 erg/s in the two WISE bands and stayed bright for years.

## Limits
- We know of no spectrum of any nucleus from the time of the flare. A sudden start of ordinary activity remains possible, most of all for CGCG 533-016.
- NEOWISE and SPHEREx use different apertures, so their values are only roughly comparable for these extended galaxies.
- The full list of transients (TNS) could not be queried.

## Confidence
- **The flares are real:** very high.
- **Dust echo of a torn star:** likely for the first two, possible for CGCG 533-016.

## What would help
Optical spectra with a search for iron coronal lines, and archival X-ray and optical data from 2016 to 2018 for CGCG 539-025.
