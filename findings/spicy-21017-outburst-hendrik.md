---
id: spicy-21017-outburst-hendrik
name: 'SPICY 21017: young star in outburst, about 70 times brighter at 4.6 micron in 2025'
short_description: Quiet until 2018, slow rise to 2024, then a jump by a factor of ten and a decline by half until 2026
claim: The infrared source SPICY 21017, classified as a young star with a disk, rose from 4.8 mJy at 4.6 micron in 2014 to 2016 to 29 mJy in July 2024 and 337 mJy in July and August 2025. In February 2026 it had 160 mJy. Three nearby stars measured in the same way stayed constant. This looks like an accretion outburst; whether it is of FU Orionis type, EX Lupi type or in between is open.
claim_type: new analysis of a known object
status: candidate
kind: young-stellar-object-variable-event
uat:
- Young stellar objects
- Eruptive variable stars
- Stellar accretion disks
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/spicy-21017-outburst-hendrik/field.webp
  cutouts:
  - src: findings/assets/spicy-21017-outburst-hendrik/field.webp
    label: DECaPS color image taken before the main outburst, 32 arcsec wide, north up, east left. The circle marks the star
  - src: findings/assets/spicy-21017-outburst-hendrik/wise2010.webp
    label: AllWISE 4.6 micron, 2010, 165 arcsec wide
  - src: findings/assets/spicy-21017-outburst-hendrik/sum25.webp
    label: SPHEREx near 4.7 micron, July and August 2025
  - src: findings/assets/spicy-21017-outburst-hendrik/feb26.webp
    label: SPHEREx near 4.7 micron, February 2026
  cutout_label: DECaPS color image taken before the main outburst, 32 arcsec wide, north up, east left. The circle marks the star
  crosshair: false
  fov_arcsec: 32
  survey: auto
coords:
  ra_deg: 212.468782
  dec_deg: -61.483052
  epoch_mjd: 60880.0
identifiers:
- SPICY 21017
- SSTGLMC G312.1518-00.0233
- VVV J140952.50-612859.28
summary_rows:
- label: 2014 to 2016
  value: 4.8 mJy
  dim: NEOWISE 4.6 micron
- label: July 2024
  value: 29 mJy
  dim: NEOWISE 4.6 micron
- label: July and August 2025
  value: 337 mJy
  dim: SPHEREx, about 70 times 2014
- label: February 2026
  value: 160 mJy
  dim: SPHEREx, about 33 times 2014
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
      - - 56703.9
        - 4.83
      - - 56885.2
        - 4.52
      - - 57068.8
        - 4.66
      - - 57244.0
        - 5.1
      - - 57432.9
        - 4.85
      - - 57603.6
        - 4.93
      - - 57797.6
        - 5.69
      - - 57964.0
        - 5.8
      - - 58164.3
        - 5.63
      - - 58326.8
        - 5.9
      - - 58528.5
        - 6.75
      - - 58691.0
        - 7.42
      - - 58894.1
        - 8.14
      - - 59055.4
        - 8.51
      - - 59259.8
        - 9.48
      - - 59422.2
        - 11.12
      - - 59624.1
        - 12.82
      - - 59786.3
        - 13.93
      - - 59989.6
        - 16.72
      - - 60152.0
        - 20.48
      - - 60355.1
        - 25.04
      - - 60517.7
        - 29.01
    - label: SPHEREx, single images
      color: '#c8432b'
      style: points
      points:
      - - 60872.514
        - 312.8
      - - 60872.516
        - 331.2
      - - 60872.517
        - 319.9
      - - 60872.519
        - 330.0
      - - 60877.271
        - 336.5
      - - 60877.272
        - 339.4
      - - 60877.274
        - 343.3
      - - 60877.275
        - 349.5
      - - 60877.953
        - 289.5
      - - 60877.955
        - 296.0
      - - 60877.956
        - 287.4
      - - 60878.632
        - 338.0
      - - 60878.633
        - 353.9
      - - 60878.635
        - 346.4
      - - 60878.636
        - 352.9
      - - 60880.262
        - 345.0
      - - 60881.758
        - 311.6
      - - 60883.114
        - 295.7
      - - 60883.116
        - 340.2
      - - 60883.797
        - 339.4
      - - 60883.799
        - 335.9
      - - 60883.8
        - 313.3
      - - 60891.06
        - 340.8
      - - 60903.764
        - 316.5
      - - 60904.17
        - 303.5
      - - 61080.078
        - 152.7
      - - 61080.621
        - 161.8
      - - 61080.825
        - 166.4
      - - 61082.518
        - 159.0
      - - 61082.519
        - 152.1
      - - 61082.521
        - 148.0
      - - 61082.522
        - 161.1
      - - 61082.853
        - 90.4
      - - 61082.855
        - 161.0
      - - 61082.858
        - 161.8
      - - 61082.922
        - 164.6
      - - 61082.924
        - 162.3
      - - 61082.925
        - 159.3
      - - 61082.927
        - 165.6
      - - 61083.464
        - 175.4
      - - 61084.145
        - 177.0
      - - 61086.93
        - 149.3
      - - 61086.932
        - 156.5
      - - 61086.933
        - 159.4
      - - 61086.935
        - 154.3
      - - 61087.199
        - 153.6
      - - 61087.2
        - 170.2
      - - 61087.202
        - 153.6
      - - 61087.203
        - 163.5
      - - 61087.471
        - 158.4
      - - 61087.473
        - 176.0
      - - 61087.474
        - 174.6
      - - 61087.541
        - 174.1
      - - 61087.543
        - 173.2
      - - 61090.526
        - -11.1
      - - 61111.169
        - 146.8
      - - 61124.746
        - 139.2
reproduce:
  command: python3 findings/code/spicy-21017-outburst-hendrik/analyze.py
  files:
  - path: findings/code/spicy-21017-outburst-hendrik/analyze.py
    label: Size of the outburst and control stars (needs numpy)
  - path: findings/code/spicy-21017-outburst-hendrik/spherex_photometry.csv
    label: SPHEREx fluxes per image
  - path: findings/code/spicy-21017-outburst-hendrik/neowise.csv
    label: NEOWISE single exposures
  - path: findings/code/spicy-21017-outburst-hendrik/controls.csv
    label: Control stars
  - path: findings/code/spicy-21017-outburst-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: SPHEREx DR1 level 2 images, NEOWISE single exposures and AllWISE from IRSA; VVV DR2 and SPICY catalogs from VizieR.
credit:
  observed_by: SPHEREx, NEOWISE, Spitzer, VISTA
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing the SPHEREx sky map with AllWISE
data:
  survey: SPHEREx, NEOWISE, AllWISE
  release: SPHEREx DR1; NEOWISE-R 2014 to 2024
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - AAVSO VSX (mirror copy, not up to date)
  - VVV high-amplitude variables (Contreras Pena et al. 2017)
  - Gaia Alerts
  - OpenAlex, by designation
  - arXiv, recent SPHEREx work on FU Orionis stars
  - web search
  result: The young star is in the SPICY catalog without a variability flag. No report of the outburst found. TNS and SIMBAD could not be queried directly.
reported_to: not yet
---

## Plain-language summary
Young stars grow by taking in gas from the disk around them. Usually this is a trickle. On rare occasions a lot falls in at once, and the star flares up for months or decades. That is probably what happened here. After quiet years the star slowly brightened from 2018, and between mid 2024 and mid 2025 it jumped by another factor of ten.

## Evidence
- **Two space telescopes.** NEOWISE shows the slow rise over six years, SPHEREx the bright phase in two separate visits.
- **Constant neighbors.** Three stars in the same images keep their flux between both visits and stay within about 15 percent of their AllWISE values.
- **All wavelengths.** The star is also about 70 times brighter near 2 micron than in the VVV survey.
- **Known young star.** SPICY lists it as Class II, a young star with a disk.

## Measured
From `analyze.py`:
- NEOWISE 4.6 micron: 4.8 mJy in 2014 to 2016 (n=54), 29.0 mJy in July 2024 (n=17), ratio 6.0
- SPHEREx 4.3 to 4.9 micron, target: 337 ± 4 mJy in July and August 2025 (n=23), 160 ± 2 mJy in February 2026 (n=32); NEOWISE 2014 to 2016 4.8 mJy, ratios 70 and 33
- SPHEREx 4.3 to 4.9 micron, control_1: 363 ± 7 mJy in July and August 2025 (n=18), 355 ± 6 mJy in February 2026 (n=33); AllWISE 2010 376 mJy
- SPHEREx 4.3 to 4.9 micron, control_2: 105 ± 2 mJy in July and August 2025 (n=21), 105 ± 2 mJy in February 2026 (n=34); AllWISE 2010 120 mJy
- SPHEREx 4.3 to 4.9 micron, control_3: 86 ± 2 mJy in July and August 2025 (n=22), 83 ± 2 mJy in February 2026 (n=33); AllWISE 2010 92 mJy
- SPHEREx 2.05 to 2.3 micron, February 2026: 141 mJy (n=7), VVV Ks = 13.84 is 1.95 mJy, ratio 72

## Inferred
- **An accretion outburst.** The size, the red colors and the disk fit. FU Orionis outbursts last for decades, EX Lupi outbursts for months to a few years. A loss of half the flux in about half a year is fast for the FU Orionis type.

## Limits
- There is no spectrum of high enough resolution to show the type of outburst.
- Between July 2024 and July 2025 there are no data, so the true peak may have been higher.
- A Gaia star with G = 16.3 lies 2.5 arcsec away. It is bluer and contributes about 2 mJy at 2 micron, far too little to matter. Its distance does not apply to this source.
- The distance is unknown, so the luminosity is too.

## Confidence
Judgment calls, not computed probabilities.
- **A real brightening of this size:** very high.
- **An accretion outburst of a young star:** high.

## Open questions
- **Is it still fading?** Any near-infrared image from 2026 or later would tell.
- **Which type is it?** An infrared spectrum with carbon monoxide and hydrogen lines would show it.

## Reproduce
- `python3 findings/code/spicy-21017-outburst-hendrik/analyze.py` prints the numbers above.

## Corrections
- None yet.
