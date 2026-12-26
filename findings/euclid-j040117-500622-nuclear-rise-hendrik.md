---
id: euclid-j040117-500622-nuclear-rise-hendrik
name: 'EUCL J040117.1-500622: nuclear outburst caught during its rise'
short_description: Galaxy nucleus, quiet for two months, then rising smoothly until Euclid stopped looking in January 2025
claim: The nucleus of this galaxy was constant in six Euclid visits from July to September 2024. From December 2024 it brightened in every visit, by a factor of about 27 within 41 days, and was still rising in the last visit on 22 January 2025. The new light is blue and lies within 0.02 arcsec of the galaxy center. A star torn apart by the central black hole or a supernova close to the center could explain it.
claim_type: new discovery
status: candidate
kind: transient-candidate
uat:
- Transient sources
- Tidal disruption
- Supernovae
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/euclid-j040117-500622-nuclear-rise-hendrik/latest.webp
  cutouts:
  - src: findings/assets/euclid-j040117-500622-nuclear-rise-hendrik/latest.webp
    label: Euclid VIS, 22 January 2025, the last visit, 12 arcsec wide, north up, east left
  - src: findings/assets/euclid-j040117-500622-nuclear-rise-hendrik/before.webp
    label: 'Euclid VIS, mean of six visits before the outburst: the quiet galaxy, 12 arcsec wide, north up, east left'
  - src: findings/assets/euclid-j040117-500622-nuclear-rise-hendrik/difference.webp
    label: Euclid VIS, 22 January 2025 minus the quiet galaxy, 12 arcsec wide, north up, east left
  - src: findings/assets/euclid-j040117-500622-nuclear-rise-hendrik/december.webp
    label: Euclid VIS, 22 December 2024 minus the quiet galaxy, 12 arcsec wide, north up, east left
  cutout_label: Euclid VIS, 22 January 2025, the last visit, 12 arcsec wide, north up, east left
  crosshair: false
  fov_arcsec: 12
  survey: auto
coords:
  ra_deg: 60.32108
  dec_deg: -50.106
  epoch_mjd: 60697.1
identifiers:
- EUCL J040117.1-500622
summary_rows:
- label: Quiet
  value: July to September 2024
  dim: six visits
- label: First light
  value: 12 December 2024
  dim: VIS 0.28 microjansky
- label: Last visit
  value: 22 January 2025
  dim: VIS 21.7 mag, still rising
- label: Position
  value: galaxy center
  dim: within 0.02 arcsec
viewer_data:
  export_pill: Euclid light curve, quiet galaxy subtracted
  plot:
    mode: timeseries
    x_label: MJD
    y_label: Flux (microjansky)
    series:
    - label: VIS
      color: '#c8432b'
      style: points
      points:
      - - 60519.67
        - -0.067
      - - 60536.24
        - 0.013
      - - 60547.47
        - 0.009
      - - 60559.24
        - 0.001
      - - 60566.84
        - 0.015
      - - 60579.9
        - 0.029
      - - 60656.17
        - 0.282
      - - 60666.44
        - 0.97
      - - 60676.19
        - 2.5
      - - 60689.49
        - 5.723
      - - 60697.1
        - 7.51
    - label: Y
      color: '#d08a3c'
      style: points
      points:
      - - 60519.67
        - -0.041
      - - 60536.24
        - 0.014
      - - 60547.47
        - 0.009
      - - 60559.24
        - -0.009
      - - 60566.84
        - 0.027
      - - 60656.17
        - 0.067
      - - 60666.44
        - 0.569
      - - 60676.19
        - 1.44
      - - 60689.49
        - 3.385
      - - 60697.1
        - 4.156
    - label: J
      color: '#3f8f5a'
      style: points
      points:
      - - 60519.67
        - 0.197
      - - 60536.24
        - 0.101
      - - 60547.47
        - 0.287
      - - 60559.24
        - -0.112
      - - 60566.84
        - -0.205
      - - 60579.9
        - -0.268
      - - 60656.17
        - 0.061
      - - 60666.44
        - 0.333
      - - 60676.19
        - 1.016
      - - 60689.49
        - 2.35
      - - 60697.1
        - 2.786
    - label: H
      color: '#8a5fb0'
      style: points
      points:
      - - 60519.67
        - 0.084
      - - 60536.24
        - -0.01
      - - 60547.47
        - -0.04
      - - 60559.24
        - 0.111
      - - 60566.84
        - 0.119
      - - 60579.9
        - -0.265
      - - 60656.17
        - 0.281
      - - 60666.44
        - 0.309
      - - 60676.19
        - 1.039
      - - 60689.49
        - 1.784
      - - 60697.1
        - 2.397
reproduce:
  command: python3 findings/code/euclid-j040117-500622-nuclear-rise-hendrik/analyze.py
  files:
  - path: findings/code/euclid-j040117-500622-nuclear-rise-hendrik/analyze.py
    label: Rise and color (needs numpy)
  - path: findings/code/euclid-j040117-500622-nuclear-rise-hendrik/lightcurve.csv
    label: Light curve in four bands
  - path: findings/code/euclid-j040117-500622-nuclear-rise-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Euclid DR1 mosaics of single visits to the Euclid Deep Field South.
credit:
  observed_by: Euclid mission
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: Euclid
  release: Euclid DR1
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main and pull requests, by position
  - Rochester supernova list
  - Gaia alerts
  - ASAS-SN
  result: Nothing found at this position. TNS and SIMBAD could not be queried, so a report there is possible.
reported_to: not yet
---

## Plain-language summary
In summer 2024 this galaxy looked the same every time Euclid observed it. In December its center began to glow and got brighter from visit to visit. Then the observations stop, in the middle of the rise. Outbursts like this are usually noticed when they are already bright. Here the first weeks are recorded in four colors.

## Evidence
- **Seen repeatedly.** The new light is in five visits and rises each time.
- **Four bands.** VIS, Y, J and H show the same rise.
- **Quiet before.** Six visits from 28 July to 26 September 2024 show no change.
- **Central.** The centroid of the new light and of the galaxy agree within 0.02 arcsec.

## Measured
Flux in microjansky minus the visits before the outburst.

| Date | VIS | Y | J | H |
|---|---|---|---|---|
| 2024-07-28 | -0.07 ± 0.02 | -0.04 ± 0.08 | 0.20 ± 0.06 | 0.08 ± 0.08 |
| 2024-08-14 | 0.01 ± 0.01 | 0.01 ± 0.10 | 0.10 ± 0.06 | -0.01 ± 0.08 |
| 2024-08-25 | 0.01 ± 0.02 | 0.01 ± 0.10 | 0.29 ± 0.09 | -0.04 ± 0.10 |
| 2024-09-06 | 0.00 ± 0.02 | -0.01 ± 0.08 | -0.11 ± 0.07 | 0.11 ± 0.07 |
| 2024-09-13 | 0.02 ± 0.02 | 0.03 ± 0.09 | -0.21 ± 0.09 | 0.12 ± 0.09 |
| 2024-09-26 | 0.03 ± 0.02 | no data | -0.27 ± 0.08 | -0.26 ± 0.08 |
| 2024-12-12 | 0.28 ± 0.02 | 0.07 ± 0.10 | 0.06 ± 0.09 | 0.28 ± 0.09 |
| 2024-12-22 | 0.97 ± 0.01 | 0.57 ± 0.10 | 0.33 ± 0.07 | 0.31 ± 0.08 |
| 2025-01-01 | 2.50 ± 0.02 | 1.44 ± 0.11 | 1.02 ± 0.07 | 1.04 ± 0.08 |
| 2025-01-14 | 5.72 ± 0.01 | 3.38 ± 0.09 | 2.35 ± 0.08 | 1.78 ± 0.08 |
| 2025-01-22 | 7.51 ± 0.01 | 4.16 ± 0.08 | 2.79 ± 0.08 | 2.40 ± 0.07 |

From `analyze.py`:
- VIS before October 2024: mean -0.000, scatter 0.031 microjansky (6 visits)
- 2024-12-22: VIS 0.97 ± 0.02 microjansky (23.9 mag), VIS - H = -1.24 ± 0.29 mag
- 2025-01-01: VIS 2.50 ± 0.05 microjansky (22.9 mag), VIS - H = -0.95 ± 0.09 mag
- 2025-01-14: VIS 5.72 ± 0.12 microjansky (22.0 mag), VIS - H = -1.27 ± 0.06 mag
- 2025-01-22: VIS 7.51 ± 0.15 microjansky (21.7 mag), VIS - H = -1.24 ± 0.05 mag
- MJD 60656 to 60666: flux doubled every 5.8 days
- MJD 60666 to 60676: flux doubled every 7.1 days
- MJD 60676 to 60689: flux doubled every 11.1 days
- MJD 60689 to 60697: flux doubled every 19.4 days
- Total rise from 12 December to 22 January: factor 27 in 41 days

## Inferred
- **A tidal disruption event** would fit the central position and the smooth blue rise.
- **A supernova close to the center** fits as well.
- **An active nucleus** switching on is possible.

## Limits
- The images end before maximum light, although the rise was slowing down.
- There is no usable spectrum of the outburst. The distance is not known. Galaxy colors suggest z of about 0.4.
- There are no visits between 26 September and 12 December 2024, so the start of the rise is not dated.
- The errors in the table are statistical. A second measurement gave fluxes about 10 percent higher.

## Confidence
Judgment calls, not computed probabilities.
- **A real outburst in the center of the galaxy:** very high.
- **A tidal disruption event:** low to medium.

## Open questions
- **How bright did it get?** Images from February 2025 onwards, from any survey, would tell.
- **What is the redshift?** A spectrum of the galaxy is enough.

## Reproduce
- `python3 findings/code/euclid-j040117-500622-nuclear-rise-hendrik/analyze.py` prints the rise and the color.

## Corrections
- None yet.
