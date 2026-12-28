---
id: four-galaxy-nuclei-changing-at-radio-wavelengths-hendrik
name: Four quiet galaxy nuclei that changed strongly at radio wavelengths
short_description: Three nuclei switched on in VLASS since 2019, one faded by a factor of six
claim: Four galaxy nuclei without a known active black hole changed strongly at 3 GHz between 2017 and 2026. J0213-2107, J1459+3107 and J0230-2433 were at most marginal in their first VLASS images and brightened in every later one. J1406+4840 faded from 2.0 to 0.3 mJy. New jets, stars torn apart by black holes or, for J1406+4840, a dust-hidden explosion could explain this. We found no earlier report of these changes.
claim_type: archival candidate
status: candidate
kind: other-candidate
batch_count: 4
uat:
- Radio transient sources
- Active galactic nuclei
- Tidal disruption
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/four-galaxy-nuclei-changing-at-radio-wavelengths-hendrik/vlass.webp
  cutouts:
  - src: findings/assets/four-galaxy-nuclei-changing-at-radio-wavelengths-hendrik/vlass.webp
    label: The four nuclei in the VLASS images, 90 arcsec wide
  - src: findings/assets/four-galaxy-nuclei-changing-at-radio-wavelengths-hendrik/galaxies.webp
    label: J1406+4840, J0213-2107, J1459+3107, J0230-2433 in the Legacy Survey, 40 arcsec wide
  cutout_label: VLASS
  crosshair: false
  survey: auto
coords:
  ra_deg: 33.4444
  dec_deg: -21.1309
  epoch_mjd: 60586.0
identifiers:
- J1406+4840
- J0213-2107
- J1459+3107
- J0230-2433
summary_rows:
- label: J1406+4840
  value: 2.0 / 1.0 / 0.6 / 0.3 mJy
  dim: 211.58491 +48.66975, 2017, 2020, 2023, 2025
- label: J0213-2107
  value: 0.5 / 2.4 / 10.2 mJy
  dim: 33.4444 -21.1309, 2019, 2022, 2024
- label: J1459+3107
  value: 0.2 / 0.5 / 2.0 / 2.7 mJy
  dim: 224.75993 +31.13101, 2017, 2020, 2023, 2025
- label: J0230-2433
  value: 0.2 / 0.3 / 0.8 / 1.4 mJy
  dim: 37.64571 -24.56018, 2018, 2020, 2023, 2026
- label: Noise
  value: about 0.1 mJy
  dim: per image
viewer_data:
  export_pill: VLASS
  plot:
    mode: scatter
    x_label: Year
    y_label: Peak at 3 GHz (mJy)
    series:
    - label: J1406+4840
      color: '#d98a3d'
      points:
      - - 2017.92
        - 1.96
      - - 2020.59
        - 0.98
      - - 2023.09
        - 0.62
      - - 2025.85
        - 0.31
    - label: J0213-2107
      color: '#e8d5a8'
      points:
      - - 2019.5
        - 0.54
      - - 2022.12
        - 2.4
      - - 2024.76
        - 10.19
    - label: J1459+3107
      color: '#c95f4a'
      points:
      - - 2017.87
        - 0.16
      - - 2020.73
        - 0.48
      - - 2023.05
        - 2.01
      - - 2025.9
        - 2.73
    - label: J0230-2433
      color: '#8fae7c'
      points:
      - - 2018.11
        - 0.24
      - - 2020.82
        - 0.3
      - - 2023.43
        - 0.81
      - - 2026.09
        - 1.43
reproduce:
  command: python3 findings/code/four-galaxy-nuclei-changing-at-radio-wavelengths-hendrik/analyze.py
  files:
  - path: findings/code/four-galaxy-nuclei-changing-at-radio-wavelengths-hendrik/analyze.py
    label: Size of the changes
  - path: findings/code/four-galaxy-nuclei-changing-at-radio-wavelengths-hendrik/measure.py
    label: Measurement from the public images
  - path: findings/code/four-galaxy-nuclei-changing-at-radio-wavelengths-hendrik/vlass.csv
    label: Peak values
  - path: findings/code/four-galaxy-nuclei-changing-at-radio-wavelengths-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: Public VLASS quick-look images from the Canadian Astronomy Data Centre.
credit:
  observed_by: NRAO VLA Sky Survey (VLASS)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public images
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: VLASS
  release: quick-look images, epochs 1.1 to 4.1
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position and name
  - OpenAlex full text
  - arXiv, including published VLASS transient samples
  - Target lists of Swift, XMM-Newton, Chandra and NuSTAR
  result: No report of the radio changes found. SIMBAD and the Transient Name Server could not be checked.
reported_to: not yet
---

## Plain-language summary
Most galaxies have a black hole in their centre that does almost nothing. In three of these four galaxies the centre was silent at radio wavelengths a few years ago. Then a source appeared and became brighter from image to image. The black holes there may have started to shoot out jets of matter, perhaps after tearing a star apart. In the fourth galaxy the opposite happened, and a radio source faded away.

## Evidence
- **Large changes.** They are many times larger than the noise and the uncertainty of the brightness scale.
- **Steady trend.** Each nucleus changed in the same direction in every image.
- **In the centre.** Each source lies less than one arcsecond from the middle of its galaxy.
- **Neighbours stayed constant.** Other radio sources in the same images changed by about 5 percent.
- **Quiet before.** The infrared colours show no strong active nucleus. J1406+4840 was also about 10 percent brighter at 4.6 microns from 2017 to 2020.

Output of the script:
- J1406+4840: 1.96 mJy on 2017-12-01, 0.31 mJy on 2025-11-07, change of 6.7 standard deviations
- J0213-2107: 0.54 mJy on 2019-07-01, 10.19 mJy on 2024-10-03, change of 9.3 standard deviations
- J1459+3107: 0.16 mJy on 2017-11-12, 2.73 mJy on 2025-11-26, change of 8.2 standard deviations
- J0230-2433: 0.24 mJy on 2018-02-11, 1.43 mJy on 2026-02-03, change of 5.2 standard deviations

## Limits
- There are only three or four images per galaxy, two to three years apart.
- Quick-look images are not made for precise brightness values.
- There is no spectrum taken after the changes, so the cause is open.
- J0230-2433 is the weakest case. Large elliptical galaxies like this one often have faint, flickering radio cores.
- The values are peaks, which slightly underestimate faint sources.

## Confidence
- **The changes are real:** very high for J0213-2107, J1459+3107 and J1406+4840, high for J0230-2433.
- **New jets or torn stars:** possible.
- **Not reported before:** likely, with the gaps named above.

## What would help now
A new radio image of J0213-2107, which had 10 mJy in October 2024 and was still rising. Spectra of all four nuclei would show whether a black hole has become active.
