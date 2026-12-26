---
id: ngc-34-nuclear-flare-hendrik
name: 'NGC 34: infrared flare in a nearby dusty nucleus since mid 2024'
short_description: Constant for ten years, 40 percent brighter in June 2024, about 2.5 times as bright in SPHEREx in 2025
claim: The nucleus of the merger galaxy NGC 34 (Mrk 938, z = 0.0196) stayed constant at 4.6 micron from 2013 to 2023. In June 2024 all 13 NEOWISE exposures show it 40 percent brighter, and SPHEREx measured about 2.5 times the old flux in December 2025. The added light at 4.6 micron alone reaches about 2e43 erg/s, more than expected from a single supernova. A tidal disruption event or renewed accretion behind dust could explain it.
claim_type: new analysis of a known object
status: candidate
kind: transient-candidate
uat:
- Active galactic nuclei
- Tidal disruption
- Infrared transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/ngc-34-nuclear-flare-hendrik/field.webp
  cutouts:
  - src: findings/assets/ngc-34-nuclear-flare-hendrik/field.webp
    label: Legacy Survey DR10 color image, 110 arcsec wide, north up, east left
  - src: findings/assets/ngc-34-nuclear-flare-hendrik/n2022.webp
    label: NEOWISE 4.6 micron, mid 2022
  - src: findings/assets/ngc-34-nuclear-flare-hendrik/n2024.webp
    label: NEOWISE 4.6 micron, June 2024
  - src: findings/assets/ngc-34-nuclear-flare-hendrik/spherex.webp
    label: SPHEREx near 4.6 micron, 2025
  cutout_label: Legacy Survey DR10 color image, 110 arcsec wide, north up, east left
  crosshair: false
  fov_arcsec: 110
  survey: auto
coords:
  ra_deg: 2.7773
  dec_deg: -12.1077
  epoch_mjd: 61020.0
identifiers:
- NGC 34
- NGC 17
- Mrk 938
summary_rows:
- label: 2013 to 2023
  value: 28.6 mJy
  dim: NEOWISE 4.6 micron, constant
- label: June 2024
  value: 40 mJy
  dim: NEOWISE 4.6 micron
- label: December 2025
  value: 73 mJy
  dim: SPHEREx, larger beam
- label: Distance
  value: about 84 Mpc
  dim: z = 0.0196
viewer_data:
  export_pill: Infrared flux of the nucleus
  plot:
    mode: timeseries
    x_label: MJD
    y_label: Flux near 4.6 micron (mJy)
    series:
    - label: NEOWISE, half-year medians
      color: '#3f8f5a'
      style: points
      points:
      - - 56643.1
        - 29.35
      - - 56830.8
        - 29.04
      - - 57008.1
        - 29.07
      - - 57192.9
        - 28.95
      - - 57367.3
        - 29.15
      - - 57557.2
        - 28.93
      - - 57726.5
        - 28.83
      - - 57923.2
        - 28.65
      - - 58090.0
        - 28.87
      - - 58288.4
        - 28.14
      - - 58450.5
        - 28.72
      - - 58652.5
        - 28.09
      - - 58815.5
        - 28.38
      - - 59019.7
        - 27.73
      - - 59181.9
        - 28.47
      - - 59383.9
        - 27.55
      - - 59546.1
        - 28.6
      - - 59748.6
        - 27.94
      - - 59910.7
        - 28.64
      - - 60115.1
        - 28.88
      - - 60277.5
        - 28.8
      - - 60479.4
        - 40.09
    - label: SPHEREx, single images
      color: '#c8432b'
      style: points
      points:
      - - 60841.361
        - 68.4
      - - 60841.363
        - 67.8
      - - 60841.831
        - 74.2
      - - 60847.136
        - 68.5
      - - 60848.491
        - 65.5
      - - 60849.578
        - 66.3
      - - 60849.579
        - 72.5
      - - 60849.581
        - 69.2
      - - 60849.582
        - 60.6
      - - 60851.48
        - 66.5
      - - 60851.481
        - 60.3
      - - 60851.482
        - 59.3
      - - 60851.484
        - 52.7
      - - 60851.55
        - 73.4
      - - 60851.551
        - 68.7
      - - 60853.314
        - 56.7
      - - 60853.316
        - 69.0
      - - 60853.317
        - 69.6
      - - 60853.319
        - 62.7
      - - 60856.372
        - 67.4
      - - 60856.374
        - 63.1
      - - 60856.375
        - 61.0
      - - 60857.594
        - 61.4
      - - 60857.596
        - 58.4
      - - 60857.597
        - 52.8
      - - 60857.599
        - 56.2
      - - 60858.136
        - 68.0
      - - 60858.138
        - 70.6
      - - 60858.139
        - 62.7
      - - 60858.141
        - 66.6
      - - 60858.679
        - 69.9
      - - 60858.68
        - 68.3
      - - 60860.174
        - 70.5
      - - 60874.988
        - 73.9
      - - 61014.662
        - 73.0
      - - 61014.664
        - 66.6
      - - 61014.665
        - 65.1
      - - 61014.667
        - 63.0
      - - 61016.292
        - 64.7
      - - 61016.294
        - 74.0
      - - 61016.295
        - 74.3
      - - 61016.297
        - 71.1
      - - 61019.282
        - 79.5
      - - 61019.965
        - 74.8
      - - 61021.044
        - 74.8
      - - 61021.045
        - 72.6
      - - 61021.047
        - 77.6
      - - 61021.454
        - 73.0
      - - 61021.456
        - 75.6
      - - 61021.66
        - 71.5
      - - 61023.22
        - 79.3
reproduce:
  command: python3 findings/code/ngc-34-nuclear-flare-hendrik/analyze.py
  files:
  - path: findings/code/ngc-34-nuclear-flare-hendrik/analyze.py
    label: Brightening and added luminosity (needs numpy)
  - path: findings/code/ngc-34-nuclear-flare-hendrik/neowise.csv
    label: NEOWISE single exposures
  - path: findings/code/ngc-34-nuclear-flare-hendrik/spherex_photometry.csv
    label: SPHEREx fluxes per image
  - path: findings/code/ngc-34-nuclear-flare-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE single exposures and SPHEREx DR1 level 2 images from IRSA.
credit:
  observed_by: SPHEREx, NEOWISE
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing the SPHEREx sky map with AllWISE
data:
  survey: SPHEREx, NEOWISE
  release: SPHEREx DR1; NEOWISE-R 2013 to 2024
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position and name
  - ALeRCE (ZTF alerts), by position
  - OpenAlex, papers since 2025 by name
  - web search
  result: No report of this flare found. ZTF has three alerts since 2018 and none after November 2023. TNS, SIMBAD and ATel could not be queried directly.
reported_to: not yet
---

## Plain-language summary
NGC 34 formed when two galaxies merged. At its center sits a black hole wrapped in dust. For ten years its infrared light hardly changed. In mid 2024 it began to brighten, and in 2025 it was about two and a half times as bright as before. What we see is probably dust, heated by something close to the black hole. Such hidden flares are easy to miss, because visible light does not get through.

## Evidence
- **Ten quiet years.** The half-year medians from 2013 to 2023 scatter by less than 2 percent.
- **Two telescopes.** NEOWISE shows the start, SPHEREx the bright phase in two visits half a year apart.
- **Same method, same aperture in 2024.** The step of 40 percent in June 2024 is measured with NEOWISE alone and does not depend on SPHEREx.

## Measured
From `analyze.py`:
- NEOWISE 3.4 micron: 33.9 mJy in 21 visits from 2013 to 2023, scatter 0.8 percent; June 2024: 39.4 mJy, lowest 36.7, highest 40.4 (n=13), ratio 1.16
- NEOWISE 4.6 micron: 28.6 mJy in 21 visits from 2013 to 2023, scatter 1.6 percent; June 2024: 40.1 mJy, lowest 36.3, highest 41.3 (n=13), ratio 1.40
- SPHEREx 4.3 to 4.9 micron, target: 67.0 ± 1.2 mJy (n=34) in mid 2025, 73.0 ± 1.5 mJy (n=17) in December 2025
- SPHEREx 4.3 to 4.9 micron, control_1: 2.1 ± 0.1 mJy (n=31) in mid 2025, 2.2 ± 0.1 mJy (n=18) in December 2025
- Added light at 4.6 micron, June 2024: 6.3e+42 erg/s at 84 Mpc
- Added light at 4.6 micron, December 2025: 2.4e+43 erg/s at 84 Mpc

## Inferred
- **A flare of the nucleus.** Infrared supernovae usually stay well below 1e43 erg/s at these wavelengths. A black hole is the simpler source.
- **Warm dust.** The rise is stronger at 4.6 than at 3.4 micron.

## Limits
- SPHEREx pixels are 6 arcsec wide. Light from the inner galaxy adds to the SPHEREx values, so the factor of 2.5 is uncertain. The host does not explain it all: at 4.6 micron the old total was only 29 mJy.
- There are no data between June 2024 and mid 2025.
- There is no new spectrum, X-ray or radio measurement.
- The nucleus was already known as an obscured active nucleus with strong star formation. The flare may be a strong variation of it.

## Confidence
Judgment calls, not computed probabilities.
- **A real brightening since mid 2024:** very high.
- **Powered by the black hole:** high.
- **A torn star:** possible.

## Open questions
- **Is it still rising?** Any new image near 4 micron would tell.
- **What started it?** X-ray and radio observations, and an infrared spectrum with coronal lines, could separate a torn star from renewed accretion.

## Reproduce
- `python3 findings/code/ngc-34-nuclear-flare-hendrik/analyze.py` prints the numbers above.

## Corrections
- None yet.
