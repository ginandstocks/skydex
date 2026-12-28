---
id: three-galaxy-nuclei-infrared-outbursts-hendrik
name: Three galaxy nuclei with strong infrared outbursts, one of them repeating
short_description: Two dust-hidden outbursts since 2022 and 2023, and a second outburst in a galaxy known from 2015
batch_count: 3
claim: The nuclei of J0352-2905 (58.0340 -29.0987) and J0909+0239 (137.3373 +2.6566) were constant in NEOWISE data for eight years. They then became about five times as bright at 4.6 micrometers, from 2022 and 2023, and were still about three times as bright in SPHEREx data of 2026. The nucleus of J1402+3922 (210.5886 +39.3701) had a known outburst in 2015. It returned almost to normal by 2020 and reached 4.6 times its normal brightness in a second outburst in 2024. Hot dust around a black hole that swallowed a star or a lot of gas is the likely cause.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- Tidal disruption
- Infrared transient sources
- Supermassive black holes
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/three-galaxy-nuclei-infrared-outbursts-hendrik/two-new.webp
  cutouts:
  - src: findings/assets/three-galaxy-nuclei-infrared-outbursts-hendrik/two-new.webp
    label: J0352-2905 and J0909+0239, NEOWISE (dots) and SPHEREx (squares)
  - src: findings/assets/three-galaxy-nuclei-infrared-outbursts-hendrik/repeat.webp
    label: J1402+3922, NEOWISE (dots) and SPHEREx (squares)
  - src: findings/assets/three-galaxy-nuclei-infrared-outbursts-hendrik/galaxies.webp
    label: J0352-2905 (left) and J0909+0239 (right), Legacy Survey, 40 arcsec wide each
  - src: findings/assets/three-galaxy-nuclei-infrared-outbursts-hendrik/j1402.webp
    label: J1402+3922, Legacy Survey, 60 arcsec wide
  cutout_label: NEOWISE and SPHEREx
  crosshair: false
  survey: auto
coords:
  ra_deg: 58.034
  dec_deg: -29.0987
  epoch_mjd: 59600.0
identifiers:
- WISEA J035208.15-290555.3
- GAMA J090920.95+023923.7
- SDSS J1402+3922
- AT 2024fkr
summary_rows:
- label: J0352-2905
  value: 58.0340 -29.0987
  dim: redshift about 0.10, from colors
- label: J0909+0239
  value: 137.3373 +2.6566
  dim: redshift 0.170, from GAMA
- label: J1402+3922
  value: 210.5886 +39.3701
  dim: redshift 0.064
- label: Highest at 4.6 micrometers
  value: 4.9, 5.0 and 7.3 times
  dim: normal brightness = 1
- label: SPHEREx in 2026
  value: 2.7 and 3.1 times
  dim: J0352-2905 and J0909+0239
- label: Second outburst of J1402+3922
  value: 4.6 times in mid 2024
  dim: 2.1 times at the end of 2025
viewer_data:
  export_pill: NEOWISE and SPHEREx
  plot:
    mode: scatter
    x_label: Year
    y_label: Brightness at 4.6 micrometers, before = 1
    series:
    - label: J0352-2905
      color: '#d98a3d'
      points:
      - - 2014.09
        - 1.05
      - - 2014.61
        - 1.04
      - - 2015.08
        - 1.02
      - - 2015.61
        - 1.01
      - - 2016.07
        - 0.9
      - - 2016.6
        - 0.8
      - - 2017.06
        - 1.02
      - - 2017.6
        - 0.91
      - - 2018.04
        - 1.04
      - - 2018.61
        - 0.97
      - - 2019.04
        - 0.99
      - - 2019.6
        - 0.87
      - - 2020.04
        - 0.84
      - - 2020.6
        - 1.15
      - - 2021.04
        - 0.94
      - - 2021.6
        - 1.02
      - - 2022.04
        - 2.84
      - - 2022.6
        - 4.28
      - - 2023.04
        - 4.22
      - - 2023.6
        - 4.76
      - - 2024.04
        - 4.94
      - - 2025.6
        - 3.05
      - - 2026.08
        - 2.72
    - label: J0909+0239
      color: '#e8d5a8'
      points:
      - - 2014.34
        - 0.78
      - - 2014.35
        - 1.2
      - - 2015.04
        - 1.09
      - - 2016.1
        - 0.91
      - - 2017.08
        - 0.99
      - - 2018.02
        - 1.05
      - - 2019.09
        - 0.9
      - - 2020.08
        - 0.95
      - - 2021.1
        - 1.06
      - - 2022.12
        - 1.01
      - - 2023.07
        - 3.68
      - - 2024.17
        - 4.95
      - - 2025.87
        - 3.33
      - - 2026.32
        - 3.12
    - label: J1402+3922
      color: '#b5564e'
      points:
      - - 2014.01
        - 1.01
      - - 2014.49
        - 0.98
      - - 2015.0
        - 1.03
      - - 2015.47
        - 0.99
      - - 2015.99
        - 1.98
      - - 2016.46
        - 7.27
      - - 2017.0
        - 4.37
      - - 2017.45
        - 3.74
      - - 2018.0
        - 2.66
      - - 2018.43
        - 1.83
      - - 2019.0
        - 1.62
      - - 2019.43
        - 1.44
      - - 2020.0
        - 1.27
      - - 2020.44
        - 1.14
      - - 2021.0
        - 1.29
      - - 2021.43
        - 1.32
      - - 2022.0
        - 1.51
      - - 2022.43
        - 1.43
      - - 2023.0
        - 1.68
      - - 2023.43
        - 2.29
      - - 2024.0
        - 3.31
      - - 2024.43
        - 4.61
      - - 2025.41
        - 2.63
      - - 2026.0
        - 2.1
reproduce:
  command: python3 findings/code/three-galaxy-nuclei-infrared-outbursts-hendrik/analyze.py
  files:
  - path: findings/code/three-galaxy-nuclei-infrared-outbursts-hendrik/analyze.py
    label: Brightness ratios
  - path: findings/code/three-galaxy-nuclei-infrared-outbursts-hendrik/measurements.csv
    label: NEOWISE and SPHEREx measurements
  - path: findings/code/three-galaxy-nuclei-infrared-outbursts-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE single-exposure source table and SPHEREx level 2 images from the public IRSA cloud buckets.
credit:
  observed_by: NASA NEOWISE and SPHEREx
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: 'Hendrik (@Ginandstocks) with Claude. First outburst of J1402+3922: MIRONG team. AT 2024fkr: ATLAS'
data:
  survey: NEOWISE, SPHEREx, Legacy Surveys
  release: NEOWISE-R 2024, SPHEREx DR1
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position
  - VizieR tables at the positions
  - OpenAlex
  - arXiv
  - Zenodo
  - Swift target list
  result: No report found for J0352-2905 and J0909+0239. For J1402+3922 the 2015 outburst is published by the MIRONG team, and the second one was reported in visible light as AT 2024fkr. Swift observed that galaxy nine times in 2024. We found no text that links the two outbursts. TNS (only a mirror copy) and SIMBAD could not be checked.
reported_to: not yet
---

## Plain-language summary
When a black hole tears a star apart, the center of its galaxy lights up. If the center is full of dust, the visible light is swallowed. The dust gets warm and glows in the infrared for years. Two of these galaxies show this glow for the first time. In the third, a star was probably torn apart in 2015, and the same place lit up again a few years later. The star may have survived the first encounter and lost gas a second time.

## Evidence
- **Constant before.** J0352-2905 and J0909+0239 did not change in eight years of NEOWISE data.
- **Not a calibration error.** 30, 75 and 51 stars near the three galaxies stayed the same.
- **Seen by a second telescope.** SPHEREx confirms all three as brighter than normal in 2025, and it also shows them fading.
- **No active black hole seen before.** The earlier infrared colors of J0352-2905 and J0909+0239 look like those of normal galaxies.

Output of the script:
- J0352-2905: quiet scatter 0.09, highest 4.9 times at 2024.0; SPHEREx 3.05 at 2025.6, 2.72 at 2026.08
- J0909+0239: quiet scatter 0.11, highest 5.0 times at 2024.2; SPHEREx 3.33 at 2025.87, 3.12 at 2026.32
- J1402+3922: quiet scatter 0.02, highest 7.3 times at 2016.5, lowest in between 1.1 at 2020.4, again 4.6 at 2024.4; SPHEREx 2.63 at 2025.41, 2.10 at 2026.0

## Limits
- There is no spectrum taken after the outbursts. A very bright supernova inside dust, or a black hole that turned on by itself, could look similar.
- The distance of J0352-2905 is estimated from its colors only.
- J1402+3922 lies near the border to active black holes in older spectra. Such a nucleus can flare more than once without tearing a star apart.
- SPHEREx measures narrow colors and NEOWISE a wide band. The comparison is good to about 10 to 20 percent.
- No data exist between mid 2024 and mid 2025, so the peaks may have been higher.

## Confidence
- **Infrared outbursts are real:** very high.
- **Outbursts come from the nuclei:** high, the positions agree within about 1 arcsec.
- **Torn stars as the cause:** possible to likely.
- **J0352-2905 and J0909+0239 not reported before:** likely, with the gaps named above.

## What would help now
All three were still brighter than normal in the latest public data. Spectra, X-ray and radio observations could show what happened.
