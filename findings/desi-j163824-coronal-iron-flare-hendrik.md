---
id: desi-j163824-coronal-iron-flare-hendrik
name: 'DESI J163824.3+413706: galaxy nucleus with glowing iron after a flare'
short_description: Galaxy nucleus with strong [Fe X] that flared in visible light in 2021 and five-fold in the infrared by 2023
claim: The nucleus of DESI J163824.3+413706 (z 0.348) shows [Fe X] 6375 at 9 sigma and [Fe VII] at 3 to 4 sigma in DESI DR1. It had been quiet since 2014, brightened 1.9-fold in ZTF g in early 2021 and then five-fold at 4.6 micron by 2023. A tidal disruption event with a dust echo is the likely cause.
claim_type: new discovery
status: candidate
kind: tidal-disruption-event
uat:
- Tidal disruption
- Active galactic nuclei
- Infrared astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/desi-j163824-coronal-iron-flare-hendrik/j1638.webp
  cutouts:
  - src: findings/assets/desi-j163824-coronal-iron-flare-hendrik/j1638.webp
    label: DESI J1638+4137 at the centre, Legacy Surveys colour image, 21 arcsec wide, north up
  cutout_label: DESI J1638+4137 at the centre, Legacy Surveys colour image, 21 arcsec wide, north up
  crosshair: false
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 249.6012
  dec_deg: 41.6186
  epoch_mjd: null
identifiers:
- WISEA J163824.29+413706.7
summary_rows:
- label: redshift
  value: '0.348'
  dim: DESI
- label: '[Fe X] 6375'
  value: 5.0 ± 0.6 Angstrom
  dim: 9 sigma
- label: '[Fe VII] 5721, 6087'
  value: 4.5 ± 1.1 and 1.8 ± 0.6 Angstrom
  dim: 4 and 3 sigma
- label: visible light
  value: 1.9 times brighter in early 2021
  dim: ZTF g
- label: infrared
  value: 5.0 times brighter in 2023
  dim: NEOWISE 4.6 micron
viewer_data:
  export_pill: Visible and infrared flare of J1638+4137
  plot:
    mode: timeseries
    x_label: Year
    y_label: Brightness (1 = quiet years)
    series:
    - label: J1638+4137, 4.6 micron
      color: '#7a5fc0'
      style: points
      points:
      - - 2014.126
        - 1.2276
        - 0.1284
      - - 2014.622
        - 1.0089
        - 0.1407
      - - 2015.125
        - 0.9723
        - 0.1402
      - - 2015.604
        - 0.9929
        - 0.1222
      - - 2016.122
        - 0.9725
        - 0.1345
      - - 2016.588
        - 1.0916
        - 0.177
      - - 2017.12
        - 0.7289
        - 0.1228
      - - 2017.577
        - 0.9498
        - 0.1244
      - - 2018.124
        - 1.0119
        - 0.1425
      - - 2018.569
        - 0.6697
        - 0.1061
      - - 2019.122
        - 1.0071
        - 0.1009
      - - 2019.566
        - 1.1699
        - 0.313
      - - 2020.122
        - 1.0495
        - 0.1322
      - - 2020.564
        - 1.0377
        - 0.1598
      - - 2021.123
        - 1.1009
        - 0.183
      - - 2021.568
        - 1.5468
        - 0.0943
      - - 2022.121
        - 1.9358
        - 0.1787
      - - 2022.565
        - 3.3705
        - 0.1134
      - - 2023.122
        - 5.0377
        - 0.1357
      - - 2023.566
        - 5.0313
        - 0.1006
      - - 2024.122
        - 4.8003
        - 0.1433
      - - 2024.567
        - 3.5647
        - 0.2105
    - label: J1638+4137, ZTF g
      color: '#2f8f5b'
      style: points
      points:
      - - 2018.24
        - 1.0841
        - 0.0761
      - - 2018.4
        - 1.0079
        - 0.0212
      - - 2018.56
        - 1.0154
        - 0.0686
      - - 2018.72
        - 1.0519
        - 0.0575
      - - 2019.2
        - 1.0132
        - 0.0398
      - - 2019.36
        - 0.9665
        - 0.0274
      - - 2019.52
        - 0.9927
        - 0.0331
      - - 2019.68
        - 0.9397
        - 0.0536
      - - 2020.16
        - 1.0
        - 0.0836
      - - 2020.32
        - 0.9719
        - 0.04
      - - 2020.48
        - 1.0192
        - 0.0524
      - - 2020.64
        - 0.9721
        - 0.0399
      - - 2020.8
        - 1.2179
        - 0.0856
      - - 2021.12
        - 1.2936
        - 0.0965
      - - 2021.28
        - 1.8464
        - 0.0495
      - - 2021.44
        - 1.677
        - 0.0272
      - - 2021.6
        - 1.4532
        - 0.022
      - - 2021.76
        - 1.2974
        - 0.0732
      - - 2022.24
        - 1.3367
        - 0.0623
      - - 2022.4
        - 1.1941
        - 0.0463
      - - 2022.56
        - 1.1909
        - 0.0284
      - - 2022.72
        - 1.1348
        - 0.0443
      - - 2023.36
        - 1.1797
        - 0.0816
      - - 2023.52
        - 1.107
        - 0.0336
      - - 2023.68
        - 1.2008
        - 0.0962
      - - 2024.32
        - 1.1062
        - 0.0803
      - - 2024.48
        - 1.0754
        - 0.0338
      - - 2024.64
        - 1.1517
        - 0.139
      - - 2025.12
        - 1.1377
        - 0.1727
      - - 2025.44
        - 1.013
        - 0.0506
      - - 2025.6
        - 0.9137
        - 0.0368
reproduce:
  command: python3 findings/code/desi-j163824-coronal-iron-flare-hendrik/analyze.py
  files:
  - path: findings/code/desi-j163824-coronal-iron-flare-hendrik/analyze.py
    label: Line strengths and flare size (needs numpy)
  - path: findings/code/desi-j163824-coronal-iron-flare-hendrik/spectra.csv
    label: DESI spectra around the lines
  - path: findings/code/desi-j163824-coronal-iron-flare-hendrik/neowise.csv
    label: WISE 4.6 micron visits
  - path: findings/code/desi-j163824-coronal-iron-flare-hendrik/ztf_g_J1638.csv
    label: ZTF g curve of J1638+4137
  - path: findings/code/desi-j163824-coronal-iron-flare-hendrik/catalog.csv
    label: Machine-readable entry
  - path: findings/code/desi-j163824-coronal-iron-flare-hendrik/pipeline/fetch_neowise.py
    label: Rebuilds the WISE visits
  - path: findings/code/desi-j163824-coronal-iron-flare-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: DESI DR1 spectra, NEOWISE single exposures (IRSA), ZTF light curves (IRSA).
credit:
  observed_by: DESI, NEOWISE and ZTF teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: DESI; NEOWISE; ZTF
  release: DESI DR1; NEOWISE single exposures; ZTF public light curves
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main
  - ALeRCE
  - NED
  - AAVSO VSX
  - arXiv 2601.20964, 2606.04090, 2607.09871, 2612.10806, 2611.17996
  - web search
  result: No report of the iron lines or the flare found. NED lists only the galaxy. A position search over all Skydex files found nothing. An earlier candidate of the same search, WISEA J013922.54+015817.9, is already on Skydex and was left out. TNS and SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
In this galaxy iron glows that has lost nine electrons. That takes very energetic radiation, which normal galaxies do not have. The centre was quiet for years. In early 2021 it brightened in visible light, and by 2023 its infrared light had risen five-fold. This is what a star torn apart by a black hole looks like when the flash heats dust farther out.

## Evidence
- **Lines found first.** The spectrum was selected for its iron lines without looking at brightness. The flare turned up afterwards.
- **Quiet before.** At 4.6 micron the nucleus stayed near its normal level from 2014 to early 2021.
- **Visible light first.** ZTF g peaked in 2021, the infrared about two years later. That delay fits light from dust farther out.

## Measured
Equivalent width in emission (Angstrom, observed frame):

| Line | Strength |
|---|---|
| [O III] 5007 | 24.84 ± 0.93 |
| [Fe VII] 6087 | 1.81 ± 0.58 |
| [Fe X] 6375 | 5.04 ± 0.57 |
| [Fe XIV] 5303 | 2.04 ± 0.75 |
| He II 4686 | 6.08 ± 0.74 |

## Inferred
- **Coronal line strength.** [Fe X] reaches about a fifth of [O III] 5007 in equivalent width, high for an ordinary active nucleus.
- **Tidal disruption with a dust echo** fits the single flare, the long quiet time and the high ionisation.

## Limits
- There is only one spectrum, so fading of the lines is not shown.
- An outburst of a hidden active nucleus is not excluded.
- [Fe XIV] is weak, below 3 sigma. [Fe XI] lies outside the spectrum.

## Confidence
Judgment calls, not computed probabilities.
- **The lines and the flare are real:** very high.
- **A torn star is the cause:** medium to high.

## Open questions
- **A new spectrum** would show whether the iron lines fade.
- **X-ray observations** would test for a remaining disc.

## Reproduce
- `python3 findings/code/desi-j163824-coronal-iron-flare-hendrik/analyze.py` prints line strengths and flare sizes.

## Corrections
- None yet.
