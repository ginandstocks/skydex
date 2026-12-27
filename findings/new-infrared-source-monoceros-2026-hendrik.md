---
id: new-infrared-source-monoceros-2026-hendrik
name: 'UGPS J064627.33+021953.8: faint red source in Monoceros that became 40 to 70 times brighter in the infrared in 2026'
short_description: New bright infrared source in autumn 2026, probably a deeply embedded young star in outburst
claim: The faint red source UGPS J064627.33+021953.8 (SSTGLMC G210.2890-00.0446) was found bright by SPHEREx from 27 September 2026 on. After removing two neighboring stars it is about 40 to 70 times brighter than in earlier UKIDSS and Spitzer images. NEOWISE shows no change from 2014 to 2024, and SPHEREx a weak rise in March 2026. An accretion outburst of a deeply embedded young star is the likely explanation.
claim_type: new analysis of a known object
status: candidate
kind: young-stellar-object-variable-event
uat:
- Protostars
- Eruptive variable stars
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/new-infrared-source-monoceros-2026-hendrik/a3.webp
  cutouts:
  - src: findings/assets/new-infrared-source-monoceros-2026-hendrik/a3.webp
    label: SPHEREx, October 2026
  - src: findings/assets/new-infrared-source-monoceros-2026-hendrik/a2.webp
    label: SPHEREx, March 2026
  - src: findings/assets/new-infrared-source-monoceros-2026-hendrik/a1.webp
    label: SPHEREx, 4.3 to 5 microns, autumn 2025, 2 arcmin wide
  - src: findings/assets/new-infrared-source-monoceros-2026-hendrik/field.webp
    label: Pan-STARRS color image taken years before the outburst, 79 arcsec wide
  cutout_label: SPHEREx, October 2026
  crosshair: true
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 101.6139
  dec_deg: 2.3316
  epoch_mjd: 61318.0
identifiers:
- UGPS J064627.33+021953.8
- SSTGLMC G210.2890-00.0446
summary_rows:
- label: Before
  value: K 17.88, [3.6] 16.36, [4.5] 14.90
  dim: UKIDSS and Spitzer, a faint and very red source
- label: Autumn 2026
  value: about 5.7 mJy at 3.6 microns and 9 to 12 mJy at 4.4 to 4.8 microns
  dim: SPHEREx, 27 September to 3 November, neighbors removed
- label: In between
  value: constant from 2014 to 2024, weak rise in March 2026
  dim: NEOWISE and SPHEREx
viewer_data:
  export_pill: SPHEREx spectra at three epochs
  plot:
    mode: scatter
    x_label: Wavelength (microns)
    y_label: Flux (mJy, two neighboring stars included)
    series:
    - label: autumn 2025
      color: '#7a8090'
      style: line
      points:
      - - 0.768
        - 1.91
      - - 0.805
        - 3.2
      - - 0.863
        - 3.31
      - - 0.899
        - 3.28
      - - 0.942
        - 3.05
      - - 0.999
        - 2.98
      - - 1.06
        - 3.62
      - - 1.104
        - 2.99
      - - 1.17
        - 4.57
      - - 1.271
        - 3.97
      - - 1.324
        - 4.13
      - - 1.388
        - 4.05
      - - 1.455
        - 4.09
      - - 1.545
        - 3.5
      - - 1.656
        - 3.89
      - - 1.733
        - 3.91
      - - 1.83
        - 3.32
      - - 1.928
        - 3.03
      - - 2.042
        - 3.16
      - - 2.138
        - 3.42
      - - 2.264
        - 3.2
      - - 2.406
        - 2.73
      - - 2.535
        - 2.88
      - - 2.675
        - 2.67
      - - 2.86
        - 2.12
      - - 2.997
        - 2.13
      - - 3.164
        - 1.96
      - - 3.338
        - 1.98
      - - 3.521
        - 1.63
      - - 3.713
        - 1.99
      - - 3.925
        - 1.79
      - - 4.143
        - 1.67
      - - 4.427
        - 1.52
      - - 4.614
        - 1.52
      - - 4.863
        - 1.36
    - label: March 2026
      color: '#3f8f5a'
      style: line
      points:
      - - 0.762
        - 1.87
      - - 0.808
        - 2.78
      - - 0.847
        - 3.2
      - - 0.898
        - 4.07
      - - 0.95
        - 4.19
      - - 0.982
        - 4.43
      - - 1.053
        - 3.91
      - - 1.107
        - 4.07
      - - 1.174
        - 3.18
      - - 1.245
        - 4.5
      - - 1.32
        - 3.88
      - - 1.4
        - 3.74
      - - 1.469
        - 4.13
      - - 1.541
        - 4.39
      - - 1.632
        - 4.97
      - - 1.724
        - 4.24
      - - 1.826
        - 3.52
      - - 1.934
        - 3.59
      - - 2.024
        - 4.13
      - - 2.132
        - 3.83
      - - 2.283
        - 3.37
      - - 2.362
        - 2.86
      - - 2.513
        - 3.03
      - - 2.651
        - 2.53
      - - 2.797
        - 2.37
      - - 2.953
        - 2.25
      - - 3.19
        - 1.78
      - - 3.36
        - 2.08
      - - 3.542
        - 2.25
      - - 3.736
        - 2.23
      - - 3.929
        - 2.1
      - - 4.157
        - 2.04
      - - 4.395
        - 2.08
      - - 4.627
        - 2.19
      - - 4.877
        - 1.95
    - label: autumn 2026
      color: '#c98a1b'
      style: line
      points:
      - - 0.758
        - 3.29
      - - 0.804
        - 3.45
      - - 0.842
        - 3.1
      - - 0.879
        - 3.03
      - - 0.943
        - 3.7
      - - 1.0
        - 3.92
      - - 1.049
        - 4.04
      - - 1.113
        - 4.14
      - - 1.182
        - 4.4
      - - 1.24
        - 4.16
      - - 1.295
        - 4.34
      - - 1.389
        - 5.3
      - - 1.474
        - 5.43
      - - 1.547
        - 4.19
      - - 1.641
        - 5.96
      - - 1.726
        - 5.14
      - - 1.828
        - 5.3
      - - 1.944
        - 5.54
      - - 2.044
        - 4.91
      - - 2.165
        - 5.36
      - - 2.267
        - 4.66
      - - 2.372
        - 4.58
      - - 2.565
        - 4.84
      - - 2.707
        - 5.08
      - - 2.856
        - 4.27
      - - 2.96
        - 3.84
      - - 3.125
        - 4.19
      - - 3.298
        - 5.73
      - - 3.479
        - 7.11
      - - 3.762
        - 8.89
      - - 3.923
        - 10.01
      - - 4.127
        - 10.28
      - - 4.4
        - 11.69
      - - 4.662
        - 13.05
      - - 4.901
        - 14.81
reproduce:
  command: python3 findings/code/new-infrared-source-monoceros-2026-hendrik/analyze.py
  files:
  - path: findings/code/new-infrared-source-monoceros-2026-hendrik/analyze.py
    label: Medians at three epochs (standard library only)
  - path: findings/code/new-infrared-source-monoceros-2026-hendrik/spherex.csv
    label: SPHEREx photometry of the source and three comparison stars
  - path: findings/code/new-infrared-source-monoceros-2026-hendrik/neowise.csv
    label: NEOWISE photometry
  - path: findings/code/new-infrared-source-monoceros-2026-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Single SPHEREx exposures and NEOWISE single exposures from IRSA, UKIDSS and Spitzer GLIMPSE catalog magnitudes.
credit:
  observed_by: SPHEREx, NEOWISE, IRSA, UKIDSS, Spitzer GLIMPSE, Pan-STARRS
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing new SPHEREx exposures with the first year
data:
  survey: SPHEREx
  release: quick release exposures to November 2026
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - AAVSO VSX (mirror copy, not up to date)
  - Transient Name Server (mirror copy)
  - OpenAlex full text
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: The faint source is in the UKIDSS and Spitzer catalogs. No report of the brightening found. ZTF has a single weak alert 1.8 arcsec away from 9 December 2026. SIMBAD and NED could not be queried.
reported_to: not yet
---

## Plain-language summary
For ten years nothing happened at this spot in Monoceros. In March 2026 the infrared light rose a little, and by late September a bright source had appeared. Older images show a very faint, very red dot at the same place. It is probably a young star still buried in its cloud that is suddenly swallowing a lot of gas. Such outbursts are rare and are often noticed only years later.

## Evidence
- **Position.** The new source lies within 0.2 arcsec of the old red one.
- **Comparison stars.** Three stars in the same exposures stay within 10 percent at 4.3 to 4.9 microns.
- **Size of the rise.** The increase from autumn 2025 to autumn 2026, compared with the old Spitzer brightness, gives the factors printed below. A fit that models the two neighbors separately gives 40 to 70. The factor at 3.6 microns depends on the exact wavelengths averaged, because the spectrum climbs so steeply there.
- **Color.** The added light is weak below 3 microns and climbs steeply up to 5 microns.

Output of the script:
- target, 1.9-2.4 um: autumn 2025 3.14 mJy (13), March 2026 3.83 mJy (11), autumn 2026 5.02 mJy (13)
- target, 3.3-3.9 um: autumn 2025 1.84 mJy (8), March 2026 2.16 mJy (9), autumn 2026 8.88 mJy (9)
- target, 4.3-4.9 um: autumn 2025 1.52 mJy (26), March 2026 2.09 mJy (20), autumn 2026 12.98 mJy (20)
- comparison1, 1.9-2.4 um: autumn 2025 27.99 mJy (13), March 2026 27.77 mJy (11), autumn 2026 27.26 mJy (13)
- comparison1, 3.3-3.9 um: autumn 2025 10.45 mJy (8), March 2026 10.81 mJy (9), autumn 2026 10.98 mJy (8)
- comparison1, 4.3-4.9 um: autumn 2025 7.08 mJy (27), March 2026 7.65 mJy (20), autumn 2026 7.52 mJy (19)
- comparison2, 1.9-2.4 um: autumn 2025 4.96 mJy (13), March 2026 4.53 mJy (10), autumn 2026 4.41 mJy (12)
- comparison2, 3.3-3.9 um: autumn 2025 7.29 mJy (8), March 2026 6.98 mJy (9), autumn 2026 6.08 mJy (7)
- comparison2, 4.3-4.9 um: autumn 2025 6.96 mJy (27), March 2026 6.33 mJy (19), autumn 2026 6.65 mJy (20)
- comparison3, 1.9-2.4 um: autumn 2025 11.51 mJy (12), March 2026 11.88 mJy (11), autumn 2026 12.29 mJy (12)
- comparison3, 3.3-3.9 um: autumn 2025 4.38 mJy (8), March 2026 4.73 mJy (9), autumn 2026 4.53 mJy (9)
- comparison3, 4.3-4.9 um: autumn 2025 2.87 mJy (26), March 2026 2.94 mJy (18), autumn 2026 2.96 mJy (20)
- rise at 3.6 um: 7.0 mJy, earlier source 0.080 mJy, so about 89 times brighter
- rise at 4.5 um: 11.5 mJy, earlier source 0.197 mJy, so about 59 times brighter
- NEOWISE W2 at this position, blended with neighbors: yearly medians 1.14 to 1.25 mJy, 2014 to 2024

## Limits
- The distance is unknown and there is no optical spectrum.
- A dusty nova, a stellar merger or a hidden galaxy nucleus are not ruled out.
- SPHEREx pixels are 6 arcsec wide. The plotted fluxes include two neighboring stars.
- ZTF sent one weak alert 1.8 arcsec away on 9 December 2026 (ZTF26acktzon). It may be unrelated.
- There is no SPHEREx coverage from April to September 2026, so the start of the steep rise is not known.

## Confidence
- **The brightening is real:** very high.
- **Embedded young star in outburst:** likely.

## What would help
An infrared spectrum soon, and deep K band images to measure the source apart from its neighbors.
