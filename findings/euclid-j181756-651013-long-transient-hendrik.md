---
id: euclid-j181756-651013-long-transient-hendrik
name: 'EUCL J181756.8+651013: ten-month outburst with no visible host galaxy'
short_description: Transient in the Euclid Deep Field North, visible for at least ten months, no host galaxy detected
claim: A point source appeared in Euclid deep images in July 2024, reached 22.9 mag in VIS and was still visible in May 2025. It turned steadily redder. No host galaxy is seen in the images before the outburst. A single weak emission line at 1.394 micron suggests z = 1.12 if it is H-alpha, which would make this a superluminous supernova. That distance is not confirmed.
claim_type: new discovery
status: candidate
kind: transient-candidate
uat:
- Transient sources
- Supernovae
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/euclid-j181756-651013-long-transient-hendrik/peak.webp
  cutouts:
  - src: findings/assets/euclid-j181756-651013-long-transient-hendrik/peak.webp
    label: Euclid VIS, 29 November 2024, 12 arcsec wide, north up, east left
  - src: findings/assets/euclid-j181756-651013-long-transient-hendrik/before.webp
    label: 'Euclid VIS, mean of two visits in June 2024: nothing, 12 arcsec wide, north up, east left'
  - src: findings/assets/euclid-j181756-651013-long-transient-hendrik/rise.webp
    label: 'Euclid VIS, 3 August 2024: rising, 12 arcsec wide, north up, east left'
  - src: findings/assets/euclid-j181756-651013-long-transient-hendrik/late.webp
    label: 'Euclid VIS, 11 May 2025: three times fainter, 12 arcsec wide, north up, east left'
  cutout_label: Euclid VIS, 29 November 2024, 12 arcsec wide, north up, east left
  crosshair: false
  fov_arcsec: 12
  survey: auto
coords:
  ra_deg: 274.48677
  dec_deg: 65.17014
  epoch_mjd: 60643.16
identifiers:
- EUCL J181756.8+651013
summary_rows:
- label: First seen
  value: 19 July 2024
  dim: nothing in June 2024
- label: Brightest measured
  value: VIS 22.9 mag
  dim: 29 November 2024
- label: Duration
  value: at least ten months
  dim: until the last visit in May 2025
- label: Host galaxy
  value: none seen
  dim: two visits before the outburst
viewer_data:
  export_pill: Euclid light curve, June 2024 subtracted
  plot:
    mode: timeseries
    x_label: MJD
    y_label: Flux (microjansky)
    series:
    - label: VIS
      color: '#c8432b'
      style: points
      points:
      - - 60474.54
        - 0.005
      - - 60476.54
        - -0.005
      - - 60510.56
        - 0.055
      - - 60525.74
        - 1.261
      - - 60544.73
        - 2.44
      - - 60643.16
        - 2.554
      - - 60673.4
        - 2.025
      - - 60707.89
        - 1.606
      - - 60756.87
        - 1.117
      - - 60806.48
        - 0.76
    - label: Y
      color: '#d08a3c'
      style: points
      points:
      - - 60474.54
        - 0.067
      - - 60476.54
        - -0.067
      - - 60510.56
        - 0.123
      - - 60525.74
        - 1.083
      - - 60544.73
        - 2.43
      - - 60643.16
        - 4.519
      - - 60673.4
        - 4.082
      - - 60707.89
        - 3.366
      - - 60756.87
        - 2.845
      - - 60806.48
        - 2.048
    - label: J
      color: '#3f8f5a'
      style: points
      points:
      - - 60510.56
        - -0.04
      - - 60525.74
        - 0.713
      - - 60544.73
        - 1.576
      - - 60673.4
        - 3.876
      - - 60707.89
        - 3.657
      - - 60756.87
        - 3.007
      - - 60806.48
        - 2.219
    - label: H
      color: '#8a5fb0'
      style: points
      points:
      - - 60510.56
        - 0.086
      - - 60525.74
        - 0.509
      - - 60544.73
        - 1.416
      - - 60643.16
        - 4.335
      - - 60673.4
        - 4.203
      - - 60707.89
        - 4.27
      - - 60756.87
        - 3.455
      - - 60806.48
        - 2.55
reproduce:
  command: python3 findings/code/euclid-j181756-651013-long-transient-hendrik/analyze.py
  files:
  - path: findings/code/euclid-j181756-651013-long-transient-hendrik/analyze.py
    label: Rise, decline and color (needs numpy)
  - path: findings/code/euclid-j181756-651013-long-transient-hendrik/lightcurve.csv
    label: Light curve in four bands
  - path: findings/code/euclid-j181756-651013-long-transient-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Euclid DR1 mosaics of single visits to the Euclid Deep Field North. NISP single-exposure spectra of the same field.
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
  - AAVSO VSX (mirror copy, not up to date)
  - arXiv, OpenAlex and web search
  result: Nothing found at this position. TNS and SIMBAD could not be queried, so a report there is possible.
reported_to: not yet
---

## Plain-language summary
In June 2024 there was nothing here. From July a point of light rose steeply, and it was still visible ten months later. No galaxy can be seen below it. This looks like a supernova. A faint line in its spectrum hints at a distance of more than eight billion light-years, and then it would be one of the rare superluminous ones.

## Evidence
- **Seen repeatedly.** The source is in eight visits and four bands, and absent in June 2024.
- **Smooth evolution.** It rises, then fades slowly and turns redder in every visit.
- **No host galaxy.** The mean of the two June 2024 VIS visits shows no light at the position (three-sigma limit about 26.5 mag).

## Measured
Flux in microjansky minus the June 2024 visits.

| Date | VIS | Y | J | H |
|---|---|---|---|---|
| 2024-06-13 | 0.01 ± 0.03 | 0.07 ± 0.13 | no data | no data |
| 2024-06-15 | -0.01 ± 0.03 | -0.07 ± 0.13 | no data | no data |
| 2024-07-19 | 0.06 ± 0.02 | 0.12 ± 0.11 | -0.04 ± 0.10 | 0.09 ± 0.11 |
| 2024-08-03 | 1.26 ± 0.02 | 1.08 ± 0.11 | 0.71 ± 0.11 | 0.51 ± 0.09 |
| 2024-08-22 | 2.44 ± 0.02 | 2.43 ± 0.12 | 1.58 ± 0.11 | 1.42 ± 0.11 |
| 2024-11-29 | 2.55 ± 0.02 | 4.52 ± 0.10 | no data | 4.34 ± 0.10 |
| 2024-12-29 | 2.03 ± 0.02 | 4.08 ± 0.12 | 3.88 ± 0.10 | 4.20 ± 0.09 |
| 2025-02-01 | 1.61 ± 0.02 | 3.37 ± 0.12 | 3.66 ± 0.11 | 4.27 ± 0.11 |
| 2025-03-22 | 1.12 ± 0.02 | 2.85 ± 0.10 | 3.01 ± 0.09 | 3.46 ± 0.11 |
| 2025-05-11 | 0.76 ± 0.02 | 2.05 ± 0.11 | 2.22 ± 0.10 | 2.55 ± 0.09 |

From `analyze.py`:
- 2024-08-03: VIS 1.26 ± 0.03 microjansky (23.6 mag), VIS - H = -0.98 ± 0.19 mag
- 2024-08-22: VIS 2.44 ± 0.05 microjansky (22.9 mag), VIS - H = -0.59 ± 0.09 mag
- 2024-11-29: VIS 2.55 ± 0.05 microjansky (22.9 mag), VIS - H = 0.57 ± 0.04 mag
- 2025-05-11: VIS 0.76 ± 0.03 microjansky (24.2 mag), VIS - H = 1.31 ± 0.06 mag
- Decline in VIS from 29 November to 11 May: 1.32 mag in 163 days

A separate look at the NISP single-exposure spectra gave a line at 1.394 micron. Its flux is 108 ± 19 (1e-18 erg/s/cm2) from November 2024 on and 9 ± 24 before.

## Inferred
- **If the line is H-alpha**, z = 1.12 and the absolute magnitude is about -21.6 near 0.64 micron in the rest frame.
- **Without the line**, an ordinary long-lasting supernova at z = 0.2 to 0.3 would also fit.

## Limits
- The distance rests on one weak line. Calcium at z = 0.62 is unlikely but not strictly excluded.
- There are no visits between 22 August and 29 November 2024. The true maximum may lie there.
- The errors in the table are statistical. Two methods differ by up to 14 percent.
- The line measurement is not part of the attached code.

## Confidence
Judgment calls, not computed probabilities.
- **A real new source:** very high.
- **A superluminous supernova:** medium.

## Open questions
- **What is the redshift?** A deep spectrum or a detection of the host galaxy would settle it.
- **Is the source still visible** in later Euclid visits?

## Reproduce
- `python3 findings/code/euclid-j181756-651013-long-transient-hendrik/analyze.py` prints the rise, the decline and the color.

## Corrections
- None yet.
