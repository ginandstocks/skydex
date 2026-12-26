---
id: j170056-coronal-line-tde-candidate-hendrik
name: 'DESI J170056.1+340315: torn star with extreme iron lines'
short_description: A quiet galaxy nucleus flared in 2021; half a year later its spectrum shows iron stripped of 9 and 13 electrons
claim: The nucleus of a galaxy at z = 0.2564 (RA 255.23356, Dec +34.05414) was quiet until mid-2021, then brightened by 1.12 mag in g in autumn 2021 and by a factor of 1.8 at 4.6 µm by mid-2022. A DESI spectrum from 10 April 2022 shows the coronal lines [Fe X] 6375 (15.6 sigma) and [Fe XIV] 5303 (6.9 sigma), broad Halpha and Hbeta, and almost no [O III]. [Fe X] is about three times as strong as [O III]. This makes it an extreme coronal line emitter, most likely caused by a star torn apart by the central black hole.
claim_type: new discovery
status: candidate
kind: tidal-disruption-candidate
uat:
- Tidal disruption
- Supermassive black holes
- Emission line galaxies
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/j170056-coronal-line-tde-candidate-hendrik/ztf_flare.webp
  cutouts:
  - src: findings/assets/j170056-coronal-line-tde-candidate-hendrik/ztf_quiet.webp
    label: ZTF g and r, quiet years, 33 arcsec wide, box around the nucleus (N up, E left)
  - src: findings/assets/j170056-coronal-line-tde-candidate-hendrik/ztf_flare.webp
    label: ZTF g and r, autumn 2021, 33 arcsec wide, box around the nucleus (N up, E left)
  - src: findings/assets/j170056-coronal-line-tde-candidate-hendrik/ztf_difference.webp
    label: Difference, flare minus quiet, 33 arcsec wide, box around the nucleus (N up, E left)
  cutout_label: ZTF g and r, autumn 2021, 33 arcsec wide, box around the nucleus (N up, E left)
  crosshair: false
  fov_arcsec: 33.0
  survey: auto
coords:
  ra_deg: 255.233564
  dec_deg: 34.054138
  epoch_mjd: null
identifiers:
- DESI J170056.1+340315
- DESI 39632961930269432
- ZTF21abxisqc
summary_rows:
- label: '[Fe X] 6375'
  value: 44.6 ± 2.9 (15.6 sigma)
  dim: 1e-17 erg/s/cm², DESI, 10 April 2022
- label: '[Fe XIV] 5303'
  value: 21.8 ± 3.1 (6.9 sigma)
  dim: same spectrum
- label: '[O III] 5007'
  value: 13.8 ± 5.7 (2.4 sigma)
  dim: '[Fe X] is 3.2 times stronger, at least 1.8 times at 2 sigma'
- label: optical flare, g
  value: 1.12 ± 0.07 mag brighter in 2021.7
  dim: ZTF
- label: infrared, 4.6 µm
  value: x1.81 ± 0.04 in 2022.6
  dim: lower limit, a star 3 arcsec away adds light
- label: redshift
  value: '0.2564'
  dim: light travelled 3.1 billion years
- label: not done
  value: no earlier spectrum, no X-ray data
  dim: TNS checked only through the Lasair broker
viewer_data:
  export_pill: J170056.1+340315 · flare 2021
  plot:
    mode: timeseries
    x_label: Year
    y_label: Flux relative to quiet level
    highlight_x: 2022.27
    series:
    - label: NEOWISE W2 (4.6 µm)
      color: '#c8432b'
      style: points
      points:
      - - 2014.164
        - 0.98
        - 0.04
      - - 2014.653
        - 1.11
        - 0.05
      - - 2015.154
        - 1.06
        - 0.04
      - - 2015.64
        - 1.05
        - 0.03
      - - 2016.153
        - 1.01
        - 0.03
      - - 2016.627
        - 0.98
        - 0.04
      - - 2017.157
        - 0.99
        - 0.03
      - - 2017.614
        - 1.08
        - 0.04
      - - 2018.154
        - 1.03
        - 0.07
      - - 2018.6
        - 1.06
        - 0.05
      - - 2019.154
        - 1.0
        - 0.03
      - - 2019.601
        - 1.0
        - 0.03
      - - 2020.156
        - 0.94
        - 0.04
      - - 2020.603
        - 1.09
        - 0.04
      - - 2021.154
        - 1.03
        - 0.03
      - - 2021.599
        - 1.05
        - 0.05
      - - 2022.158
        - 1.6
        - 0.05
      - - 2022.601
        - 1.81
        - 0.04
      - - 2023.155
        - 1.71
        - 0.04
      - - 2023.601
        - 1.47
        - 0.06
      - - 2024.154
        - 1.5
        - 0.04
    - label: NEOWISE W1 (3.4 µm)
      color: '#b7791f'
      style: points
      points:
      - - 2014.164
        - 1.04
        - 0.02
      - - 2014.653
        - 1.05
        - 0.02
      - - 2015.154
        - 1.0
        - 0.01
      - - 2015.64
        - 1.04
        - 0.02
      - - 2016.153
        - 1.03
        - 0.02
      - - 2016.627
        - 0.98
        - 0.02
      - - 2017.157
        - 1.01
        - 0.02
      - - 2017.614
        - 1.01
        - 0.02
      - - 2018.154
        - 1.0
        - 0.02
      - - 2018.6
        - 0.99
        - 0.02
      - - 2019.154
        - 1.01
        - 0.01
      - - 2019.601
        - 1.0
        - 0.01
      - - 2020.156
        - 1.01
        - 0.02
      - - 2020.603
        - 0.98
        - 0.02
      - - 2021.154
        - 1.01
        - 0.02
      - - 2021.599
        - 1.03
        - 0.03
      - - 2022.158
        - 1.45
        - 0.02
      - - 2022.601
        - 1.5
        - 0.02
      - - 2023.155
        - 1.31
        - 0.02
      - - 2023.601
        - 1.21
        - 0.02
      - - 2024.154
        - 1.14
        - 0.02
    - label: ZTF g
      color: '#2f8f5b'
      style: points
      points:
      - - 2018.383
        - 1.01
        - 0.07
      - - 2018.465
        - 0.95
        - 0.09
      - - 2019.272
        - 1.03
        - 0.11
      - - 2019.632
        - 0.97
        - 0.14
      - - 2021.416
        - 0.92
        - 0.11
      - - 2021.506
        - 0.8
        - 0.08
      - - 2021.643
        - 2.02
        - 0.15
      - - 2021.716
        - 2.79
        - 0.18
      - - 2022.384
        - 1.29
        - 0.06
      - - 2022.494
        - 1.19
        - 0.09
      - - 2022.605
        - 1.13
        - 0.13
      - - 2023.493
        - 1.19
        - 0.09
      - - 2024.422
        - 0.97
        - 0.1
reproduce:
  command: python3 findings/code/j170056-coronal-line-tde-candidate-hendrik/analyze.py
  files:
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/analyze.py
    label: Prints the light-curve range and the line ratios
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/photometry.csv
    label: All light-curve points used
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/catalog.csv
    label: Machine-readable object entry
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/README.md
    label: What each file contains
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/pipeline/desi_lines.py
    label: Measures the lines in the DESI spectrum
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/pipeline/desi_lines.csv
    label: Output of desi_lines.py
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/pipeline/fetch_neowise.py
    label: Rebuilds the infrared light curve
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/pipeline/targets.csv
    label: Position for fetch_neowise.py
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/pipeline/neowise_visits.csv
    label: Output of fetch_neowise.py
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/pipeline/ztf_bins.py
    label: Rebuilds the optical light curve
  - path: findings/code/j170056-coronal-line-tde-candidate-hendrik/pipeline/ztf_bins.csv
    label: Output of ztf_bins.py
  repo: null
  data_inputs: DESI DR1 coadded spectra, NEOWISE single exposures (IRSA on AWS), ZTF light curves (IRSA).
credit:
  observed_by: DESI, ZTF and NEOWISE teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: DESI; ZTF; NEOWISE
  release: DESI DR1; ZTF public light curves; NEOWISE 2014-2024
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main (position) and pull requests
  - 'Coronal-line papers: Clark et al. (arXiv 2601.20964), Kynoch et al. (2606.04090), 2607.09871, Callow et al. (2501.14022)'
  - DESI Transients Survey papers (2601.12611, 2612.01044)
  - lists of known tidal disruption events
  - TNS through the Lasair broker
  - Fink, Milliquas, Gaia alerts
  result: ZTF issued automatic alerts (ZTF21abxisqc, 14 detections from 28 August 2021). Lasair shows no TNS report for it. No publication on the flare or the iron lines was found.
reported_to: not yet
---

## Plain-language summary
The centre of this galaxy was quiet for years and flared in autumn 2021. Most likely the central black hole tore a star apart. Half a year later the DESI telescope happened to take a spectrum. It shows light from iron atoms that have lost 9 and 13 electrons, which needs extremely energetic radiation. Only a few dozen galaxies with such strong iron lines are known.

## Evidence
- **Iron lines.** [Fe X] and [Fe XIV] lie within 80 km/s of the redshift of the galaxy.
- **Not an ordinary active nucleus.** There [O III] is normally far stronger than [Fe X]. Here [Fe X] is about three times stronger.
- **The flare.** ZTF (visible light) peaks in autumn 2021, NEOWISE (infrared) in mid-2022. Dust heated by the flash explains the delay.

## Measured
| Date | Quantity | Value |
|---|---|---|
| 2014.2-2021.6 | 4.6 µm | 0.94 to 1.11 times the quiet level |
| 2022.16 | 4.6 µm | 1.60 ± 0.05 |
| 2022.60 | 4.6 µm | 1.81 ± 0.04 |
| 2024.15 | 4.6 µm | 1.50 ± 0.04 |
| 2021.72 | g | 1.12 ± 0.07 mag brighter than before 2021 |
| 2022.38 | g | 0.28 ± 0.05 mag brighter |
| 2022-04-10 | [Fe X] 6375 | 44.6 ± 2.9 (1e-17 erg/s/cm²) |
| 2022-04-10 | [Fe XIV] 5303 | 21.8 ± 3.1 |
| 2022-04-10 | [Fe VII] 6087 | -0.7 ± 3.0, not detected |
| 2022-04-10 | [O III] 5007 | 13.8 ± 5.7 |
| 2022-04-10 | He II 4686 | 37.6 ± 8.9, may include N III |
| 2022-04-10 | Halpha | 217.2 ± 5.7 |

A second, separately written analysis found [Fe X] at 15 sigma and [Fe XIV] at 7 sigma. In difference images the flare sits on the nucleus (0.0 arcsec offset in g, 0.25 in r) at 27 sigma in g.

## Inferred
- **Nature.** A quiet nucleus, one fast flare, a delayed infrared glow and strong [Fe X] and [Fe XIV] with weak [O III] together fit gas lit up by a tidal disruption event.
- **Early phase.** [Fe VII] is missing. In known cases the highest ions appear first and [Fe VII] and [O III] grow later.

## Limits
- A brighter star about 3 arcsec away adds light, so the infrared factor is a lower limit and the ZTF magnitudes are less certain.
- There is no spectrum from before the flare. An outburst of a faint active nucleus is not strictly excluded.
- ZTF issued automatic alerts at the time (ZTF21abxisqc). ALeRCE marks the source as star-like, probably because of the neighbouring star.
- Errors are statistical only.

## Confidence
Judgment calls, not computed probabilities.
- **The iron lines are real:** very high.
- **They come from a tidal disruption:** high.
- **Not reported before:** medium to high.

## Open questions
- **A new spectrum** should show weaker [Fe X] and [Fe XIV], and possibly stronger [Fe VII] and [O III].
- **X-ray data** would show whether the black hole is still active.

## Reproduce
- `python3 findings/code/j170056-coronal-line-tde-candidate-hendrik/analyze.py` prints the ranges and line ratios.
- The three scripts in `pipeline/` rebuild the light curves and line fluxes from public files.

## Corrections
- None yet.
