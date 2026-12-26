---
id: euclid-j040834-471302-fast-blue-transient-hendrik
name: 'EUCL J040834.6-471302: blue outburst that faded eightfold in 12 days'
short_description: Fast blue transient in the Euclid Deep Field South, rose within 11 days, gone after a month, in a faint galaxy
claim: A blue point source appeared in Euclid deep images between 15 and 26 August 2024 at 21.1 mag. It was eight times fainter 12 days later and 60 times fainter after 32 days. It lies 0.07 arcsec from the center of an extended galaxy of 25.7 mag. The speed and color resemble fast blue optical transients such as AT2018cow. The redshift is unknown, so the luminosity and this classification are not confirmed.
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
  cutout: findings/assets/euclid-j040834-471302-fast-blue-transient-hendrik/peak.webp
  cutouts:
  - src: findings/assets/euclid-j040834-471302-fast-blue-transient-hendrik/peak.webp
    label: Euclid VIS, 26 August 2024, 12 arcsec wide, north up, east left
  - src: findings/assets/euclid-j040834-471302-fast-blue-transient-hendrik/before.webp
    label: 'Euclid VIS, 15 August 2024: only the faint galaxy, 12 arcsec wide, north up, east left'
  - src: findings/assets/euclid-j040834-471302-fast-blue-transient-hendrik/later.webp
    label: 'Euclid VIS, 7 September 2024: eight times fainter, 12 arcsec wide, north up, east left'
  - src: findings/assets/euclid-j040834-471302-fast-blue-transient-hendrik/host.webp
    label: 'Euclid VIS, mean of five visits from December 2024 to January 2025: the faint host galaxy, 12 arcsec wide, north up, east left'
  cutout_label: Euclid VIS, 26 August 2024, 12 arcsec wide, north up, east left
  crosshair: false
  fov_arcsec: 12
  survey: auto
coords:
  ra_deg: 62.14439
  dec_deg: -47.21735
  epoch_mjd: 60548.24
identifiers:
- EUCL J040834.6-471302
summary_rows:
- label: Brightest
  value: VIS 21.1 mag
  dim: 26 August 2024
- label: Rise
  value: within 11 days
  dim: nothing on 15 August
- label: Fading
  value: 2.3 mag in 12 days
  dim: 4.6 mag in 32 days
- label: Host galaxy
  value: VIS 25.7 mag, extended
  dim: redshift unknown
viewer_data:
  export_pill: Euclid light curve, host subtracted
  plot:
    mode: timeseries
    x_label: MJD
    y_label: Flux (microjansky)
    series:
    - label: VIS
      color: '#c8432b'
      style: points
      points:
      - - 60537.06
        - -0.036
      - - 60548.24
        - 12.598
      - - 60560.37
        - 1.579
      - - 60567.2
        - 0.678
      - - 60580.42
        - 0.19
      - - 60657.82
        - 0.011
      - - 60667.98
        - -0.021
      - - 60677.68
        - 0.027
      - - 60690.77
        - 0.001
      - - 60698.37
        - -0.018
    - label: Y
      color: '#d08a3c'
      style: points
      points:
      - - 60537.06
        - 0.077
      - - 60548.24
        - 6.283
      - - 60560.37
        - 0.944
      - - 60567.2
        - 0.499
      - - 60580.42
        - 0.063
      - - 60657.82
        - -0.055
      - - 60667.98
        - 0.048
      - - 60677.68
        - -0.042
      - - 60690.77
        - 0.05
    - label: J
      color: '#3f8f5a'
      style: points
      points:
      - - 60537.06
        - -0.033
      - - 60548.24
        - 4.744
      - - 60560.37
        - 0.837
      - - 60567.2
        - 0.282
      - - 60580.42
        - 0.095
      - - 60657.82
        - -0.074
      - - 60667.98
        - -0.071
      - - 60677.68
        - 0.109
      - - 60690.77
        - 0.036
    - label: H
      color: '#8a5fb0'
      style: points
      points:
      - - 60537.06
        - -0.181
      - - 60548.24
        - 3.009
      - - 60560.37
        - 0.552
      - - 60567.2
        - 0.193
      - - 60580.42
        - 0.052
      - - 60657.82
        - 0.069
      - - 60667.98
        - -0.03
      - - 60677.68
        - -0.108
      - - 60690.77
        - 0.07
reproduce:
  command: python3 findings/code/euclid-j040834-471302-fast-blue-transient-hendrik/analyze.py
  files:
  - path: findings/code/euclid-j040834-471302-fast-blue-transient-hendrik/analyze.py
    label: Decline and color (needs numpy)
  - path: findings/code/euclid-j040834-471302-fast-blue-transient-hendrik/lightcurve.csv
    label: Light curve in four bands
  - path: findings/code/euclid-j040834-471302-fast-blue-transient-hendrik/README.md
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
  - AAVSO VSX (mirror copy, not up to date)
  - arXiv, OpenAlex and web search
  result: Nothing found at this position. TNS and SIMBAD could not be queried, so a report there is possible.
reported_to: not yet
---

## Plain-language summary
On 15 August 2024 there was nothing here but a faint galaxy. Eleven days later a bright blue point shone in it, and after a month it was almost gone. Normal supernovae take months to fade that much. The outburst resembles a rare and puzzling kind first seen clearly in 2018. It may be the birth of a black hole, or a black hole tearing a star apart.

## Evidence
- **Seen repeatedly.** The source is in four visits and four bands, and absent before and after.
- **Not an asteroid.** Six exposures over 53 minutes show it at the same place and brightness.
- **In a galaxy.** The object below it is extended. A point source fits it clearly worse (chi-square 528 instead of 155 for 201 pixels).

## Measured
Flux in microjansky after subtraction of the mean of the visits from December 2024 on.

| Date | VIS | Y | J | H |
|---|---|---|---|---|
| 2024-08-15 | -0.04 ± 0.02 | 0.08 ± 0.10 | -0.03 ± 0.09 | -0.18 ± 0.08 |
| 2024-08-26 | 12.60 ± 0.02 | 6.28 ± 0.07 | 4.74 ± 0.07 | 3.01 ± 0.07 |
| 2024-09-07 | 1.58 ± 0.02 | 0.94 ± 0.10 | 0.84 ± 0.08 | 0.55 ± 0.09 |
| 2024-09-14 | 0.68 ± 0.02 | 0.50 ± 0.10 | 0.28 ± 0.09 | 0.19 ± 0.10 |
| 2024-09-27 | 0.19 ± 0.02 | 0.06 ± 0.11 | 0.10 ± 0.09 | 0.05 ± 0.09 |
| 2024-12-13 | 0.01 ± 0.02 | -0.06 ± 0.09 | -0.07 ± 0.07 | 0.07 ± 0.08 |
| 2024-12-23 | -0.02 ± 0.01 | 0.05 ± 0.09 | -0.07 ± 0.07 | -0.03 ± 0.08 |
| 2025-01-02 | 0.03 ± 0.01 | -0.04 ± 0.08 | 0.11 ± 0.09 | -0.11 ± 0.07 |
| 2025-01-15 | 0.00 ± 0.02 | 0.05 ± 0.10 | 0.04 ± 0.08 | 0.07 ± 0.06 |
| 2025-01-23 | -0.02 ± 0.02 | no data | no data | no data |

From `analyze.py`:
- Before: -0.04 ± 0.02 microjansky, 11.2 days earlier; rise of at least 5.9 mag
- 2024-09-07: 12.1 days after the first detection, 2.25 ± 0.02 mag fainter
- 2024-09-14: 19.0 days after the first detection, 3.17 ± 0.04 mag fainter
- 2024-09-27: 32.2 days after the first detection, 4.55 ± 0.09 mag fainter
- 2024-08-26: flux density rises with frequency to the power 1.56 ± 0.04
- 2024-09-07: flux density rises with frequency to the power 1.09 ± 0.11

## Inferred
- **Not a normal supernova.** It fades much faster and is bluer.
- **Not a typical gamma-ray burst afterglow.** Those are redder, with flux falling toward higher frequency.
- **Luminosity** depends on the redshift: about -18.8 mag at z = 0.2, -20 at z = 0.35 and -22.4 at z = 1.

## Limits
- There is no spectrum. The photometric redshifts of the host contradict each other (0.31 to 4.54).
- The true maximum may lie between 15 and 26 August and is unknown.
- A dwarf nova in front of the galaxy is very unlikely but not strictly excluded.
- The errors in the table are statistical. Two methods differ by up to 12 percent.

## Confidence
Judgment calls, not computed probabilities.
- **A real new source:** very high.
- **A luminous fast blue transient like AT2018cow:** medium.

## Open questions
- **What is the redshift of the host galaxy?** A spectrum would settle the luminosity.
- **Were X-rays or radio waves recorded** in late August 2024?

## Reproduce
- `python3 findings/code/euclid-j040834-471302-fast-blue-transient-hendrik/analyze.py` prints the decline and the color.

## Corrections
- None yet.
