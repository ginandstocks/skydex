---
id: four-galaxy-nuclei-extreme-x-ray-changes-hendrik
name: Four galaxy nuclei with extreme X-ray changes
short_description: Soft X-rays changed by factors of about 40 to more than 85, latest in January 2026
claim: Four active galaxy nuclei changed their soft X-ray brightness by factors of about 40 to more than 85. The quasar J0425-4410 (IRAS F04239-4416, z 0.39) flared on 22 January 2026 to at least 85 times the eROSITA limit of 2020. J0504-3802 had almost vanished in April 2025, at least 50 times fainter than in 2020. J1314-2517 (z 0.243) lost most of the gas that hid it between 2007 and April 2024. J0317-6644 was about 50 times brighter in May 2020 than in 2003 and 2025. We found no earlier report of these changes.
claim_type: archival candidate
status: candidate
kind: transient
batch_count: 4
uat:
- X-ray active galactic nuclei
- Quasars
- X-ray transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/four-galaxy-nuclei-extreme-x-ray-changes-hendrik/light-curves.webp
  cutouts:
  - src: findings/assets/four-galaxy-nuclei-extreme-x-ray-changes-hendrik/light-curves.webp
    label: X-ray brightness of all four nuclei, open triangles are upper limits
  - src: findings/assets/four-galaxy-nuclei-extreme-x-ray-changes-hendrik/j1314.webp
    label: J1314-2517 with Chandra in 2022 and 2024, 32 arcsec wide
  - src: findings/assets/four-galaxy-nuclei-extreme-x-ray-changes-hendrik/j0425.webp
    label: Quasar J0425-4410 in the Legacy Surveys, 26 arcsec wide
  cutout_label: X-ray light curves
  crosshair: false
  survey: auto
coords:
  ra_deg: 66.3719
  dec_deg: -44.1693
  epoch_mjd: 61062.93
identifiers:
- IRAS F04239-4416
- WISEA J042529.24-441009.5
- WISEA J050449.55-380248.1
- WISEA J131437.92-251705.7
- WISEA J031706.51-664408.1
summary_rows:
- label: J0425-4410
  value: 66.3719 -44.1693
  dim: 27 photons in 17 s on 22 January 2026, less than one expected
- label: J0504-3802
  value: 76.2065 -38.0467
  dim: 52 counts in 20 ks in 2016, 2 and 2 counts in 17.6 ks each in April 2025
- label: J1314-2517
  value: 198.6580 -25.2849
  dim: 5 counts in 2022, all above 2 keV, 111 counts in April 2024
- label: J0317-6644
  value: 49.2771 -66.7355
  dim: 27 counts with eROSITA in May 2020, 1.5 expected
viewer_data:
  export_pill: Fluxes
  plot:
    mode: scatter
    x_label: Year
    y_label: log10 soft X-ray flux (erg/s/cm2), detections only
    series:
    - label: J0425-4410
      color: '#e2b04a'
      points:
      - - 2026.06
        - -11.35
    - label: J0504-3802
      color: '#f3e3c2'
      points:
      - - 1990.6
        - -12.4
      - - 2007.3
        - -12.52
      - - 2016.9
        - -13.4
      - - 2020.2
        - -12.59
    - label: J0317-6644
      color: '#c9704a'
      points:
      - - 2003.85
        - -14.72
      - - 2020.4
        - -12.96
      - - 2025.77
        - -14.66
reproduce:
  command: python3 findings/code/four-galaxy-nuclei-extreme-x-ray-changes-hendrik/measure.py
  files:
  - path: findings/code/four-galaxy-nuclei-extreme-x-ray-changes-hendrik/measure.py
    label: Size of the changes
  - path: findings/code/four-galaxy-nuclei-extreme-x-ray-changes-hendrik/fluxes.csv
    label: Soft X-ray fluxes and limits
  - path: findings/code/four-galaxy-nuclei-extreme-x-ray-changes-hendrik/chandra.csv
    label: Chandra counts of J1314-2517 and J0504-3802
  repo: null
  data_inputs: Public Chandra event files, XMM-Newton slew 9478400006 and slew catalogue XMMSL3, 5XMM catalogue, eROSITA eRASS1 catalogue, ROSAT.
credit:
  observed_by: NASA Chandra, ESA XMM-Newton, eROSITA, NASA Swift, ROSAT
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event files and catalogues
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing 44,364 X-ray detections since January 2025 with older catalogues
data:
  survey: Chandra, XMM-Newton, eROSITA
  release: public archives
  usage_rules: public data; derived values only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position
  - NED, by position
  - GCN archive
  - OpenAlex
  - arXiv
  result: The galaxies are catalogued, no report of the X-ray changes found. The slew detection of J0425-4410 is listed in the XMM-Newton slew catalogue as XMMSL3 J042529.3-441008. J1314-2517 brightened in ZTF as ZTF23aaeewsb. SIMBAD and the Astronomer's Telegram could not be checked, TNS only through a mirror.
reported_to: not yet
---

## Plain-language summary
A giant black hole that swallows gas sits in the middle of each of these four galaxies. Such nuclei always flicker a little. A change by a factor of 40 or more is rare. Something drastic must have happened: a star torn apart, a veil of gas that opened or closed, or a sudden change in the gas disk itself.

## Evidence
- **J0425-4410.** 27 photons in 17 s during a slew of XMM-Newton, on 27 different pixels, 1.6 arcsec from the quasar. The radiation is very soft, median 0.25 keV. The slew catalogue of ESA lists the same source in its clean sample. eROSITA saw nothing there in 2020.
- **J0504-3802.** Two separate Chandra observations in April 2025 show almost nothing. ROSAT, XMM-Newton, Swift and eROSITA had seen it clearly.
- **J1314-2517.** In 2022 only photons above 2 keV came through. Since April 2024 soft photons arrive too, in every observation. The gas column fell from about 12e22 to about 0.7e22 per square cm.
- **J0317-6644.** Quiet in XMM-Newton data since 2003, bright in eROSITA in May 2020, quiet again in October 2025.

Output of measure.py:
- J0425-4410: 4.5e-12 (XMM-Newton slew, 2026.06) against less than 5.0e-14 (eROSITA, 2020.1), factor above 90
- J0504-3802: 4.0e-13 (ROSAT, 1990.6) against less than 5.0e-15 (Chandra, 2025.31), factor above 80
- J0317-6644: 1.1e-13 (eROSITA, 2020.4) against 1.9e-15 (XMM-Newton, 2003.85), factor 58
- J0504-3802 2016-11-23, observation 19524: 52 counts, 2.6 from the background, 2.47 +- 0.36 counts/ks
- J0504-3802 2025-04-21, observation 29642: 2 counts, 0.7 from the background, 0.07 +- 0.10 counts/ks
- J0504-3802 2025-04-24, observation 30910: 2 counts, 0.6 from the background, 0.08 +- 0.10 counts/ks
- J1314-2517 2022-06-29, observation 25479: 5 counts, 0.2 from the background, 0.75 +- 0.39 counts/ks
- J1314-2517 2024-04-26, observation 28690: 111 counts, 0.9 from the background, 7.10 +- 0.68 counts/ks
- J1314-2517 2025-04-17, observation 28695: 89 counts, 0.8 from the background, 5.48 +- 0.59 counts/ks
- J1314-2517 2025-04-17, observation 30895: 109 counts, 0.7 from the background, 6.73 +- 0.65 counts/ks
- J1314-2517 2025-04-22, observation 28331: 61 counts, 0.6 from the background, 4.29 +- 0.56 counts/ks
- J1314-2517 2025-04-23, observation 30907: 38 counts, 0.2 from the background, 3.41 +- 0.56 counts/ks
- J1314-2517 2025-04-24, observation 30908: 88 counts, 0.5 from the background, 5.80 +- 0.63 counts/ks
- J1314-2517 2025-05-08, observation 28691: 73 counts, 0.4 from the background, 5.77 +- 0.68 counts/ks
- J1314-2517 2025-07-13, observation 28692: 186 counts, 3.1 from the background, 4.24 +- 0.32 counts/ks
- J1314-2517 2025-08-27, observation 28694: 122 counts, 1.4 from the background, 7.06 +- 0.65 counts/ks

## Limits
- J0425-4410 was seen bright in a single short slew only. How long the flare lasted is unknown.
- J0504-3802 was already faint in 2016 and recovered. Its distance is only estimated from colours.
- The veil of J1314-2517 opened at some point between 2007 and April 2024. The gas columns come from colours, not from full spectra.
- J0317-6644 has no known distance. An ordinary flare of an active nucleus is as possible as a torn star.
- The fluxes come from different telescopes and assume simple spectra.

## Confidence
- **The changes are real:** very high for J0504-3802, J1314-2517 and J0317-6644, high for J0425-4410.
- **Causes:** open for three, a thinning veil is likely for J1314-2517.

## What would help now
A short X-ray observation of J0425-4410 and J0504-3802, together with an optical spectrum.
