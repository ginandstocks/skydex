---
id: four-dusty-nuclei-flares-hendrik
name: Four quiet galaxy nuclei with steep infrared flares and hardly any change below 1.6 micron
batch_count: 4
short_description: Flat for ten years, then 5 to 7 times brighter at 4.6 micron; hot dust around hidden outbursts
claim: The nuclei of 2MASX J21540810-6710282, SDSS J094043.59+371538.4, SDSS J233138.01+010457.5 and WISEA J001412.65+125736.4 were flat at 4.6 micron in NEOWISE until 2023 or later and then rose to 5 to 7 times their earlier flux by 2025 and 2026 in SPHEREx. Between the SPHEREx visits the flux from 1.0 to 1.6 micron stayed the same. This points to hot dust around an outburst that is mostly hidden from view, such as a tidal disruption event or a black hole switching on.
claim_type: new discovery
status: candidate
kind: nuclear-transient
uat:
- Tidal disruption
- Active galactic nuclei
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/four-dusty-nuclei-flares-hendrik/spring2026.webp
  cutouts:
  - src: findings/assets/four-dusty-nuclei-flares-hendrik/spring2026.webp
    label: April and May 2026, same scale
  - src: findings/assets/four-dusty-nuclei-flares-hendrik/apr2025.webp
    label: 2MASX J21540810-6710282 in SPHEREx, 4.2 to 4.95 micron, April 2025, 120 arcsec wide, north up, east left
  - src: findings/assets/four-dusty-nuclei-flares-hendrik/fall2025.webp
    label: September to November 2025, same scale
  - src: findings/assets/four-dusty-nuclei-flares-hendrik/field.webp
    label: 2MASX J21540810-6710282, Legacy Surveys color image, 32 arcsec wide, north up, east left
  cutout_label: April and May 2026, same scale
  crosshair: false
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 328.5335
  dec_deg: -67.1743
  epoch_mjd: 61150.0
identifiers:
- 2MASX J21540810-6710282
- SDSS J094043.59+371538.4
- SDSS J233138.01+010457.5
- WISEA J001412.65+125736.4
summary_rows:
- label: 2MASX J21540810-6710282
  value: 1.11 mJy before 2023, up to 7.42 mJy
  dim: z = 0.097 (GLADE); RA 328.5335, Dec -67.1743
- label: SDSS J094043.59+371538.4
  value: 0.24 mJy before 2023, up to 1.45 mJy
  dim: z = 0.0752 (SDSS); RA 145.1819, Dec 37.2605
- label: SDSS J233138.01+010457.5
  value: 0.27 mJy before 2023, up to 1.65 mJy
  dim: z = 0.0762 (SDSS); RA 352.9086, Dec 1.0825
- label: WISEA J001412.65+125736.4
  value: 0.24 mJy before 2023, up to 1.27 mJy
  dim: no redshift known to us; RA 3.5527, Dec 12.9601
viewer_data:
  export_pill: 4 nuclei · infrared flux
  plot:
    mode: timeseries
    x_label: Year
    y_label: Flux near 4.6 micron relative to the median before 2023
    series:
    - label: 2MASX J21540810-6710282
      color: '#c8432b'
      style: points
      points:
      - - 2014.31
        - 0.982
      - - 2014.8
        - 1.0
      - - 2015.3
        - 0.946
      - - 2015.79
        - 1.0
      - - 2016.3
        - 1.009
      - - 2016.77
        - 1.0
      - - 2017.3
        - 0.973
      - - 2017.76
        - 0.937
      - - 2018.3
        - 0.919
      - - 2018.75
        - 0.964
      - - 2019.3
        - 1.0
      - - 2019.75
        - 1.0
      - - 2020.3
        - 1.072
      - - 2020.75
        - 1.072
      - - 2021.3
        - 1.081
      - - 2021.75
        - 1.09
      - - 2022.3
        - 1.036
      - - 2022.75
        - 0.982
      - - 2023.3
        - 1.009
      - - 2023.75
        - 1.018
      - - 2024.3
        - 1.676
      - - 2025.32
        - 2.15
      - - 2025.76
        - 4.52
      - - 2026.28
        - 6.68
    - label: SDSS J094043.59+371538.4
      color: '#3f8f5a'
      style: points
      points:
      - - 2014.33
        - 0.875
      - - 2014.86
        - 1.0
      - - 2015.32
        - 1.0
      - - 2015.85
        - 0.875
      - - 2016.3
        - 0.917
      - - 2016.85
        - 1.0
      - - 2017.29
        - 1.0
      - - 2017.85
        - 1.042
      - - 2018.28
        - 0.958
      - - 2018.85
        - 1.042
      - - 2019.28
        - 1.0
      - - 2019.85
        - 0.958
      - - 2020.28
        - 0.833
      - - 2020.85
        - 0.917
      - - 2021.28
        - 1.0
      - - 2021.85
        - 1.042
      - - 2022.28
        - 1.125
      - - 2022.85
        - 0.958
      - - 2023.28
        - 0.917
      - - 2023.85
        - 1.5
      - - 2024.28
        - 2.958
      - - 2025.35
        - 4.18
      - - 2025.84
        - 5.81
      - - 2026.32
        - 6.05
    - label: SDSS J233138.01+010457.5
      color: '#8a6bbf'
      style: points
      points:
      - - 2014.46
        - 1.037
      - - 2014.95
        - 0.926
      - - 2015.45
        - 1.0
      - - 2015.93
        - 1.259
      - - 2016.45
        - 1.185
      - - 2016.92
        - 0.963
      - - 2017.45
        - 1.0
      - - 2017.91
        - 1.259
      - - 2018.45
        - 0.926
      - - 2018.9
        - 1.0
      - - 2019.45
        - 1.0
      - - 2019.9
        - 0.963
      - - 2020.45
        - 1.185
      - - 2020.9
        - 1.222
      - - 2021.45
        - 1.074
      - - 2021.9
        - 0.963
      - - 2022.45
        - 0.889
      - - 2022.9
        - 0.963
      - - 2023.46
        - 1.074
      - - 2023.9
        - 1.185
      - - 2024.45
        - 1.037
      - - 2025.45
        - 3.22
      - - 2025.93
        - 6.11
    - label: WISEA J001412.65+125736.4
      color: '#c98a1b'
      style: points
      points:
      - - 2013.99
        - 1.125
      - - 2014.5
        - 1.0
      - - 2014.99
        - 1.042
      - - 2015.49
        - 1.083
      - - 2015.98
        - 1.083
      - - 2016.5
        - 0.917
      - - 2016.96
        - 0.792
      - - 2017.49
        - 1.0
      - - 2017.95
        - 0.958
      - - 2018.49
        - 1.125
      - - 2018.93
        - 1.042
      - - 2019.5
        - 0.958
      - - 2019.94
        - 1.208
      - - 2020.49
        - 0.958
      - - 2020.94
        - 0.958
      - - 2021.49
        - 1.208
      - - 2021.93
        - 0.833
      - - 2022.5
        - 1.167
      - - 2022.94
        - 0.792
      - - 2023.49
        - 1.375
      - - 2023.94
        - 1.583
      - - 2024.49
        - 2.75
      - - 2025.5
        - 4.93
      - - 2025.97
        - 5.3
reproduce:
  command: python3 findings/code/four-dusty-nuclei-flares-hendrik/analyze.py
  files:
  - path: findings/code/four-dusty-nuclei-flares-hendrik/analyze.py
    label: Size and course of the flares (needs numpy)
  - path: findings/code/four-dusty-nuclei-flares-hendrik/objects.csv
    label: Positions of galaxies and controls
  - path: findings/code/four-dusty-nuclei-flares-hendrik/neowise.csv
    label: NEOWISE single exposures
  - path: findings/code/four-dusty-nuclei-flares-hendrik/spherex_photometry.csv
    label: SPHEREx fluxes per image
  - path: findings/code/four-dusty-nuclei-flares-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE single exposures and SPHEREx DR1 level 2 images from IRSA; redshifts from SDSS and GLADE.
credit:
  observed_by: SPHEREx, NEOWISE
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing SPHEREx with NEOWISE over the whole sky
data:
  survey: SPHEREx, NEOWISE
  release: SPHEREx DR1; NEOWISE-R 2014 to 2024
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - OpenAlex, by name
  - ALeRCE for ZTF and Rubin alerts, within 3 arcsec
  result: No report of these flares found. No ZTF alerts for the three galaxies in its footprint and no Rubin alerts. TNS, SIMBAD and NED could not be queried.
reported_to: not yet
---

## Plain-language summary
For ten years nothing happened in these four galaxies. Then their centers grew much brighter in the infrared, while light at shorter wavelengths stayed the same. That is what heated dust looks like: something flared up in the center, dust swallowed the light and now glows. The likely cause is a black hole that suddenly received a lot of material, perhaps from a torn star. Searches in visible light miss such events.

## Evidence
- **Smooth rises after a flat decade.** Three of the four already rise in the last NEOWISE visits of 2023 and 2024, SPHEREx continues the rise.
- **Only long wavelengths change.** From 1.0 to 1.6 micron the visits agree, so calibration errors are unlikely.
- **No optical flare seen.** ZTF sent no alerts for the three galaxies it can see.
- **Quiet before.** SDSS lists SDSS J094043.59+371538.4 and SDSS J233138.01+010457.5 as plain galaxies without a subclass for activity.

## Measured
From `analyze.py`:
- 2MASX J21540810-6710282: NEOWISE 4.6 micron median before 2023 1.11 mJy, last 1.86 mJy in 2024.3
- 2MASX J21540810-6710282, target, SPHEREx 1.0 to 1.6 micron: 2.69 ± 0.10 mJy in 2025.8 (n=31), 2.58 ± 0.11 mJy in 2026.3 (n=23)
- 2MASX J21540810-6710282, target, SPHEREx 4.3 to 4.9 micron: 2.39 ± 0.13 mJy in 2025.3 (n=4), 5.01 ± 0.14 mJy in 2025.7 (n=22), 7.42 ± 0.11 mJy in 2026.3 (n=19); peak over earlier median 6.7
- 2MASX J21540810-6710282, control_1, SPHEREx 4.3 to 4.9 micron: 2.47 ± 0.16 mJy in 2025.3 (n=4), 2.31 ± 0.07 mJy in 2025.7 (n=23), 2.32 ± 0.06 mJy in 2026.3 (n=19)
- SDSS J094043.59+371538.4: NEOWISE 4.6 micron median before 2023 0.24 mJy, last 0.71 mJy in 2024.3
- SDSS J094043.59+371538.4, target, SPHEREx 1.0 to 1.6 micron: 0.62 ± 0.07 mJy in 2025.3 (n=7), 0.66 ± 0.03 mJy in 2025.8 (n=22), 0.61 ± 0.02 mJy in 2026.3 (n=30)
- SDSS J094043.59+371538.4, target, SPHEREx 4.3 to 4.9 micron: 1.00 ± 0.06 mJy in 2025.3 (n=3), 1.40 ± 0.15 mJy in 2025.9 (n=23), 1.45 ± 0.04 mJy in 2026.3 (n=23); peak over earlier median 6.1
- SDSS J094043.59+371538.4, control_1, SPHEREx 4.3 to 4.9 micron: 14.15 ± 0.97 mJy in 2025.3 (n=3), 13.45 ± 0.25 mJy in 2025.9 (n=19), 12.94 ± 0.24 mJy in 2026.3 (n=23)
- SDSS J233138.01+010457.5: NEOWISE 4.6 micron median before 2023 0.27 mJy, last 0.28 mJy in 2024.5
- SDSS J233138.01+010457.5, target, SPHEREx 1.0 to 1.6 micron: 0.83 ± 0.03 mJy in 2025.4 (n=21), 0.82 ± 0.04 mJy in 2025.9 (n=22)
- SDSS J233138.01+010457.5, target, SPHEREx 4.3 to 4.9 micron: 0.87 ± 0.04 mJy in 2025.5 (n=19), 1.65 ± 0.04 mJy in 2025.9 (n=18); peak over earlier median 6.1
- WISEA J001412.65+125736.4: NEOWISE 4.6 micron median before 2023 0.24 mJy, last 0.66 mJy in 2024.5
- WISEA J001412.65+125736.4, target, SPHEREx 1.0 to 1.6 micron: 0.60 ± 0.03 mJy in 2025.5 (n=24), 0.65 ± 0.02 mJy in 2026.0 (n=38)
- WISEA J001412.65+125736.4, target, SPHEREx 4.3 to 4.9 micron: 1.18 ± 0.04 mJy in 2025.5 (n=20), 1.27 ± 0.10 mJy in 2026.0 (n=23); peak over earlier median 5.2
- WISEA J001412.65+125736.4, control_1, SPHEREx 4.3 to 4.9 micron: 3.94 ± 0.09 mJy in 2025.5 (n=20), 4.10 ± 0.08 mJy in 2026.0 (n=22)
- WISEA J001412.65+125736.4, control_2, SPHEREx 4.3 to 4.9 micron: 1.96 ± 0.07 mJy in 2025.5 (n=20), 1.99 ± 0.07 mJy in 2026.0 (n=20)

## Inferred
- **Hidden nuclear outbursts.** Dust heated by a flare in the nucleus fits the colors and the slow rise.
- **Energy.** For 2MASX J21540810-6710282 the added light at 4.6 micron amounts to roughly 1e44 erg/s, for SDSS J233138.01+010457.5 to about 1e43 erg/s. That is far above ordinary supernovae.

## Limits
- SPHEREx has pixels of 6 arcsec, so a position in the nucleus is likely but not proven.
- SDSS J233138.01+010457.5 has no suitable control star. Its own constant flux at short wavelengths serves instead.
- The first SPHEREx visits of 2MASX J21540810-6710282 and SDSS J094043.59+371538.4 rest on only 4 and 3 images.
- WISEA J001412.65+125736.4 has no redshift known to us.
- NEOWISE at 4.6 micron and SPHEREx from 4.3 to 4.9 micron are not identical bands.

## Confidence
Judgment calls, not computed probabilities.
- **Real infrared flares:** very high.
- **Outbursts near the central black hole:** high.
- **Torn star rather than a longer active phase:** open.

## Open questions
- **What happened in the centers?** Optical and infrared spectra could show new emission lines, X-ray or radio data hidden activity.
- **When is the peak?** 2MASX J21540810-6710282 was still rising in spring 2026.

## Reproduce
- `python3 findings/code/four-dusty-nuclei-flares-hendrik/analyze.py` prints the numbers above.

## Corrections
- None yet.
