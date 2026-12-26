---
id: hops-233-outburst-hendrik
name: 'HOPS 233: very faint Orion protostar in outburst, still rising in March 2026'
short_description: Quiet until 2022, then up by more than 20 times at 4.6 micron; it tripled between fall 2025 and March 2026
claim: The Class I protostar HOPS 233 in Orion, listed with only 0.05 solar luminosities, stayed near 0.5 mJy at 4.6 micron from 2014 to 2022. It rose to 2.5 mJy in early 2024, 4.2 mJy in fall 2025 and 12.5 mJy in March 2026. Between the last two SPHEREx visits the flux tripled at 4.6 micron and grew more than sixfold near 1.7 micron, while neighbors stayed constant. This looks like an accretion outburst that was still rising.
claim_type: new analysis of a known object
status: candidate
kind: young-stellar-object-variable-event
uat:
- Protostars
- Eruptive variable stars
- Stellar accretion disks
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/hops-233-outburst-hendrik/mar2026.webp
  cutouts:
  - src: findings/assets/hops-233-outburst-hendrik/mar2026.webp
    label: SPHEREx, 1.6 to 2.3 micron, March 2026, same scale
  - src: findings/assets/hops-233-outburst-hendrik/oct2025.webp
    label: SPHEREx, 1.6 to 2.3 micron, September and October 2025, 150 arcsec wide, north up, east left. The circle marks HOPS 233
  - src: findings/assets/hops-233-outburst-hendrik/field.webp
    label: Pan-STARRS color image, 2 arcmin wide, north up, east left. Nothing is visible at the position of the protostar
  cutout_label: SPHEREx, 1.6 to 2.3 micron, March 2026, same scale
  crosshair: false
  fov_arcsec: 150
  survey: auto
coords:
  ra_deg: 85.46796
  dec_deg: -8.02278
  epoch_mjd: 61110.0
identifiers:
- HOPS 233
summary_rows:
- label: 2014 to 2022
  value: about 0.5 mJy
  dim: NEOWISE 4.6 micron
- label: February 2024
  value: 2.5 mJy
  dim: NEOWISE 4.6 micron
- label: September and October 2025
  value: 4.2 mJy
  dim: SPHEREx, 4.3 to 4.9 micron
- label: March 2026
  value: 12.5 mJy
  dim: SPHEREx, 4.3 to 4.9 micron
viewer_data:
  export_pill: Infrared flux
  plot:
    mode: timeseries
    x_label: MJD
    y_label: Flux near 4.6 micron (mJy)
    series:
    - label: NEOWISE, half-year medians
      color: '#3f8f5a'
      style: points
      points:
      - - 56729.8
        - 0.48
      - - 56921.7
        - 0.47
      - - 57089.3
        - 0.457
      - - 57283.5
        - 0.449
      - - 57448.3
        - 0.504
      - - 57648.1
        - 0.517
      - - 57813.0
        - 0.479
      - - 58014.7
        - 0.521
      - - 58170.0
        - 0.557
      - - 58378.9
        - 0.552
      - - 58536.5
        - 0.554
      - - 58743.4
        - 0.548
      - - 58900.8
        - 0.538
      - - 59110.3
        - 0.544
      - - 59266.5
        - 0.595
      - - 59474.3
        - 0.573
      - - 59632.1
        - 0.609
      - - 59839.9
        - 0.566
      - - 59996.8
        - 1.28
      - - 60205.7
        - 2.058
      - - 60363.2
        - 2.523
    - label: SPHEREx, single images
      color: '#c8432b'
      style: points
      points:
      - - 60929.395
        - 5.11
      - - 60929.396
        - 4.41
      - - 60929.397
        - 4.28
      - - 60929.399
        - 3.95
      - - 60935.85
        - 3.83
      - - 60936.117
        - 4.38
      - - 60936.119
        - 4.54
      - - 60936.12
        - 4.18
      - - 60936.122
        - 4.18
      - - 60936.256
        - 4.14
      - - 60936.257
        - 3.88
      - - 60936.259
        - 3.45
      - - 60936.458
        - 4.38
      - - 60936.459
        - 5.17
      - - 60936.461
        - 5.15
      - - 60936.462
        - 4.66
      - - 60936.526
        - 4.33
      - - 60936.527
        - 4.18
      - - 60936.933
        - 3.94
      - - 60952.899
        - 4.19
      - - 61100.757
        - 10.72
      - - 61100.758
        - 10.52
      - - 61102.389
        - 10.85
      - - 61102.39
        - 12.52
      - - 61102.392
        - 12.46
      - - 61104.086
        - 13.07
      - - 61104.087
        - 13.7
      - - 61104.089
        - 12.76
      - - 61106.664
        - 11.53
      - - 61106.665
        - 10.77
      - - 61106.667
        - 12.52
      - - 61106.668
        - 12.97
      - - 61108.496
        - 12.55
      - - 61108.498
        - 12.47
      - - 61111.552
        - 15.38
      - - 61111.554
        - 12.97
      - - 61111.555
        - 12.46
      - - 61113.387
        - 12.46
reproduce:
  command: python3 findings/code/hops-233-outburst-hendrik/analyze.py
  files:
  - path: findings/code/hops-233-outburst-hendrik/analyze.py
    label: Size and course of the outburst (needs numpy)
  - path: findings/code/hops-233-outburst-hendrik/neowise.csv
    label: NEOWISE single exposures
  - path: findings/code/hops-233-outburst-hendrik/spherex_photometry.csv
    label: SPHEREx fluxes per image
  - path: findings/code/hops-233-outburst-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE single exposures and SPHEREx DR1 level 2 images from IRSA; HOPS catalog (Furlan et al. 2016) and Spitzer Orion catalog (Megeath et al. 2012) from VizieR.
credit:
  observed_by: SPHEREx, NEOWISE, Spitzer
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing SPHEREx with earlier data for cataloged young stars
data:
  survey: SPHEREx, NEOWISE
  release: SPHEREx DR1; NEOWISE-R 2014 to 2024
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position and name
  - OpenAlex, by name
  - full text of eight recent papers on infrared outbursts of young stars, among them arXiv 2602.07129 (SPHEREx and NEOWISE), 2604.19551, 2610.19018 and 2612.28744
  - web search
  result: The protostar is known. No report of this outburst found. TNS, SIMBAD and ATel could not be queried directly.
reported_to: not yet
---

## Plain-language summary
HOPS 233 is a star in the making, still wrapped in gas, dust and ice. It is about 1400 light-years away in the Orion clouds and used to be very faint. In 2023 it began to brighten, and between fall 2025 and March 2026 it tripled once more. Probably a lot of gas is falling from its disk onto the star at once. Young stars may gain much of their mass in such bursts, yet they are rarely caught on the way up, and hardly ever in a protostar this faint.

## Evidence
- **Smooth rise.** After nine quiet years NEOWISE sees three steps up in a row, from 2023 to early 2024.
- **Second telescope.** SPHEREx continues the rise in two visits half a year apart.
- **Constant neighbors.** Three stars in the same images change by a few percent at 4.6 micron between the visits.
- **Embedded.** Deep bands of water ice at 3 micron and carbon dioxide ice at 4.3 micron are visible in both visits.

## Measured
From `analyze.py`:
- NEOWISE 4.6 micron, 2014 to 2022: 18 visits, 0.45 to 0.61 mJy, mean 0.53
- NEOWISE 4.6 micron, 2023.1: 1.28 mJy (n=14)
- NEOWISE 4.6 micron, 2023.7: 2.06 mJy (n=12)
- NEOWISE 4.6 micron, 2024.1: 2.52 mJy (n=12)
- SPHEREx 1.6 to 1.8 micron, target: 1.83 ± 0.10 mJy in September and October 2025 (n=6), 11.86 ± 0.46 mJy in March 2026 (n=7), ratio 6.48
- SPHEREx 2.05 to 2.3 micron, target: 4.51 ± 0.38 mJy in September and October 2025 (n=6), 17.34 ± 1.04 mJy in March 2026 (n=3), ratio 3.84
- SPHEREx 4.3 to 4.9 micron, target: 4.24 ± 0.12 mJy in September and October 2025 (n=20), 12.49 ± 0.34 mJy in March 2026 (n=18), ratio 2.95
- SPHEREx 4.3 to 4.9 micron, bright_neighbor: 521.97 ± 5.01 mJy in September and October 2025 (n=12), 542.50 ± 7.54 mJy in March 2026 (n=11), ratio 1.04
- SPHEREx 1.6 to 1.8 micron, control_1: 6.19 ± 0.30 mJy in September and October 2025 (n=6), 5.95 ± 0.21 mJy in March 2026 (n=7), ratio 0.96
- SPHEREx 2.05 to 2.3 micron, control_1: 6.70 ± 0.15 mJy in September and October 2025 (n=6), 7.38 ± 0.30 mJy in March 2026 (n=5), ratio 1.10
- SPHEREx 4.3 to 4.9 micron, control_1: 3.22 ± 0.07 mJy in September and October 2025 (n=16), 3.25 ± 0.08 mJy in March 2026 (n=19), ratio 1.01
- SPHEREx 1.6 to 1.8 micron, control_2: 8.23 ± 0.28 mJy in September and October 2025 (n=7), 8.26 ± 0.36 mJy in March 2026 (n=7), ratio 1.00
- SPHEREx 2.05 to 2.3 micron, control_2: 6.26 ± 0.21 mJy in September and October 2025 (n=6), 6.41 ± 0.23 mJy in March 2026 (n=5), ratio 1.02
- SPHEREx 4.3 to 4.9 micron, control_2: 2.03 ± 0.07 mJy in September and October 2025 (n=20), 2.08 ± 0.07 mJy in March 2026 (n=19), ratio 1.03
- March 2026 against the 2014 to 2022 mean at 4.6 micron: factor 24

## Inferred
- **An accretion outburst.** Size, duration and the ice bands fit. Clearing dust alone could make a star brighter and bluer too, but it would hardly explain the large rise at 4.6 micron.
- **Bluer while brighter.** The rise is stronger at short wavelengths, so the source also became hotter or less hidden.

## Limits
- SPHEREx has pixels of 6 arcsec. A very bright star lies 63 arcsec away; it is constant and was fitted along.
- SPHEREx spectra are too coarse to tell an FU Orionis outburst from other types.
- There are no data between February 2024 and September 2025, and none after March 2026.
- The luminosity of 0.05 Suns comes from the HOPS catalog and depends on the viewing angle.

## Confidence
Judgment calls, not computed probabilities.
- **A real brightening of this size:** very high.
- **An accretion outburst:** high.

## Open questions
- **Is it still rising?** Any near-infrared image from late 2026 or 2027 would tell. In March 2026 it had about 17 mJy near 2.2 micron, within reach of 1 meter telescopes with an infrared camera.
- **Which type is it?** An infrared spectrum with carbon monoxide and hydrogen lines would show it.

## Reproduce
- `python3 findings/code/hops-233-outburst-hendrik/analyze.py` prints the numbers above.

## Corrections
- None yet.
