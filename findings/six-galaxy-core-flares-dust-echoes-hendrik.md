---
id: six-galaxy-core-flares-dust-echoes-hendrik
name: 'Flares with dust echoes in the cores of six galaxies'
batch_count: 6
short_description: Six galaxy cores flared once and their dust glowed for years
claim: 'Five galaxy cores (J0240-7153, J0647-4807, J2058-3806, J2156+2204, J1046+2240) each show one steep flare in 2015-2016 in Gaia DR4 and a delayed, longer infrared brightening in NEOWISE, as expected from dust heated by the flare. No earlier report of these five flares was found. A sixth, J0521-3017, shows the same pattern and is included for comparison; it is already being followed by others. The cause of the flares is open.'
claim_type: new property of known objects
status: candidate
kind: nuclear transients, cause open
uat:
- Tidal disruption
- Transient sources
- Supermassive black holes
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/six-galaxy-core-flares-dust-echoes-hendrik/context_j0240.webp
  cutouts:
  - src: findings/assets/six-galaxy-core-flares-dust-echoes-hendrik/colour.webp
    label: 'All six galaxies, Legacy Survey, 40 arcsec wide each'
  cutout_label: J0240-7153, Legacy Survey, 60 arcsec wide
  fov_arcsec: 60
  figure: findings/assets/six-galaxy-core-flares-dust-echoes-hendrik/figure.webp
  figure_caption: 'White: Gaia, visible light. Copper: NEOWISE, 4.6 micrometres. In multiples of the brightness before the flare.'
coords:
  ra_deg: 40.038594
  dec_deg: -71.883727
  epoch_mjd: 57469.0
identifiers:
- 'J0240-7153 = Gaia DR4 4644178378031164672'
- 'J0521-3017 = Gaia DR4 2906066097578970880'
- 'J0647-4807 = Gaia DR4 5551473142522059776'
- 'J2058-3806 = Gaia DR4 6775178869262625920'
- 'J2156+2204 = Gaia DR4 1782676689315938560'
- 'J1046+2240 = Gaia DR4 3989568251939252992'
summary_rows:
- label: 'objects'
  value: 'J0240-7153, J0647-4807, J2058-3806, J2156+2204, J1046+2240'
  dim: 'plus J0521-3017, which others already follow'
- label: 'visible flare'
  value: '3.6 to 8.5 times normal'
  dim: 'brightest Gaia visits between April 2015 and July 2016'
- label: 'infrared echo'
  value: '1.6 to 9.1 times normal at 4.6 micrometres'
  dim: 'highest 41 to 415 days after the brightest Gaia visit; NEOWISE looks only twice a year'
- label: 'distances'
  value: 'z = 0.076 to 0.59'
  dim: 'two from NED (J0521, J1046), four from Gaia low-resolution spectra, one of them flagged (J0647)'
- label: 'J0521-3017'
  value: 'not claimed as new'
  dim: '18 targeted Swift observations from May to September 2025, target name WTP10ACPIKA'
- label: 'control'
  value: '4 hits in time-reversed light curves, 30 in real ones'
  dim: 'same selection, 7,143 of 11,316 sky tiles, Gaia quasar candidates only'
- label: 'not checked'
  value: 'SIMBAD could not be checked'
  dim: 'Transient Name Server: no entry in a public copy of 29 December 2026 (20 arcsec)'
reproduce:
  command: uv run --with numpy python findings/code/six-galaxy-core-flares-dust-echoes-hendrik/reproduce.py
  files:
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/reproduce.py
    label: Recomputes all numbers from the tables
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/objects.csv
    label: The six objects
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J0240-7153_gaia.csv
    label: 'J0240-7153, Gaia light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J0240-7153_neowise.csv
    label: 'J0240-7153, NEOWISE light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J0521-3017_gaia.csv
    label: 'J0521-3017, Gaia light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J0521-3017_neowise.csv
    label: 'J0521-3017, NEOWISE light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J0647-4807_gaia.csv
    label: 'J0647-4807, Gaia light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J0647-4807_neowise.csv
    label: 'J0647-4807, NEOWISE light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J2058-3806_gaia.csv
    label: 'J2058-3806, Gaia light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J2058-3806_neowise.csv
    label: 'J2058-3806, NEOWISE light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J2156+2204_gaia.csv
    label: 'J2156+2204, Gaia light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J2156+2204_neowise.csv
    label: 'J2156+2204, NEOWISE light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J1046+2240_gaia.csv
    label: 'J1046+2240, Gaia light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/J1046+2240_neowise.csv
    label: 'J1046+2240, NEOWISE light curve'
  - path: findings/code/six-galaxy-core-flares-dust-echoes-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: Gaia DR4 epoch photometry; NEOWISE single exposures
credit:
  observed_by: Gaia (ESA); NEOWISE (NASA); Legacy Survey
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in public Gaia DR4 light curves
data:
  survey: Gaia DR4, NEOWISE, Legacy Survey DR10
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values and small images from public data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main branch and all retrievable pull request heads
  - VSX, MIRONG list of infrared outbursts and other VizieR catalogues through the CfA mirror
  - NED
  - Transient Name Server, public copy of 29 December 2026
  - WISE-VAULT catalogue of variable active galaxies (Zenodo 23682572)
  - Gaia Alerts, ASAS-SN transient list
  - OpenAlex, web search
  result: 'No report of the flares was found for five of the six. J0521-3017 is already followed with Swift (target WTP10ACPIKA). The WISE-VAULT catalogue (arXiv:2611.17996) lists J2058-3806 and J1046+2240 among 632,939 infrared-variable active galaxies without describing them. SIMBAD could not be checked.'
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    x_label: Year
    y_label: Brightness (times normal)
    invert_y: false
    series:
      - label: 'J0240-7153, visible light (Gaia)'
        style: points
        points: [[2015.25, 0.916], [2015.523, 1.091], [2015.893, 3.407], [2015.96, 5.883], [2016.061, 7.885], [2016.117, 8.272], [2016.22, 8.48], [2016.383, 7.211], [2016.472, 6.918], [2016.559, 6.229], [2016.747, 6.132], [2017.093, 5.012], [2017.149, 4.647], [2017.252, 4.341], [2017.321, 3.981], [2017.417, 3.627], [2017.51, 3.41], [2017.596, 3.414], [2017.698, 2.847], [2018.284, 2.775], [2018.358, 2.561], [2018.733, 2.65], [2018.821, 2.592], [2018.995, 2.512], [2019.216, 2.421], [2019.317, 2.512], [2019.559, 2.464], [2019.728, 2.17], [2019.829, 2.241]]
      - label: 'J0240-7153, 4.6 micrometres (NEOWISE)'
        style: points
        points: [[2014.361, 0.894, 0.27], [2014.364, 1.257, 0.145], [2014.86, 0.896, 0.117], [2015.358, 1.202, 0.098], [2015.844, 1.0, 0.119], [2016.359, 6.926, 0.115], [2016.824, 8.353, 0.232], [2016.828, 8.907, 0.142], [2017.358, 9.113, 0.125], [2017.815, 8.455, 0.126], [2018.361, 7.274, 0.138], [2018.809, 5.973, 0.121], [2019.358, 6.496, 0.13], [2019.806, 5.766, 0.156], [2020.355, 5.191, 0.133], [2020.804, 4.928, 0.146], [2021.36, 4.544, 0.125], [2021.808, 3.794, 0.122], [2022.358, 3.543, 0.117], [2022.805, 3.316, 0.174], [2023.358, 3.084, 0.089], [2023.806, 3.241, 0.129], [2024.359, 2.706, 0.144]]
      - label: 'J0647-4807, visible light (Gaia)'
        style: points
        points: [[2014.838, 0.999], [2014.925, 1.075], [2015.006, 1.016], [2015.105, 1.266], [2015.188, 5.41], [2015.272, 6.887], [2015.371, 5.797], [2015.545, 3.678], [2015.603, 3.357], [2015.709, 2.897], [2015.871, 2.399], [2015.962, 2.239], [2016.139, 2.142], [2016.225, 2.113], [2016.406, 1.923], [2016.579, 1.93], [2016.637, 1.914], [2016.741, 1.891], [2016.816, 1.866], [2016.903, 1.786], [2016.998, 1.772], [2017.261, 1.61], [2017.337, 1.507], [2017.442, 1.463], [2017.612, 1.479], [2017.672, 1.422], [2017.773, 1.422], [2017.852, 1.441], [2017.937, 1.375], [2018.035, 1.353], [2018.114, 1.396], [2018.206, 1.318], [2018.477, 1.355], [2018.534, 1.4], [2018.644, 1.316], [2018.708, 1.273], [2018.806, 1.21], [2018.889, 1.312], [2018.971, 1.285], [2019.07, 1.276], [2019.151, 1.294], [2019.239, 1.264], [2019.335, 1.245], [2019.402, 1.265], [2019.512, 1.239], [2019.577, 1.237], [2019.661, 1.311], [2019.752, 1.267], [2019.911, 1.317], [2020.013, 1.215]]
      - label: 'J0647-4807, 4.6 micrometres (NEOWISE)'
        style: points
        points: [[2014.804, 1.0, 0.007], [2015.263, 1.521, 0.008], [2015.795, 2.03, 0.009], [2016.246, 2.084, 0.009], [2016.794, 2.035, 0.009], [2017.234, 2.043, 0.01], [2017.797, 1.905, 0.009], [2018.221, 1.934, 0.009], [2018.794, 1.835, 0.009], [2019.225, 1.863, 0.009], [2019.792, 1.785, 0.008], [2020.222, 1.751, 0.009], [2020.796, 1.602, 0.009], [2021.222, 1.696, 0.006], [2021.793, 1.543, 0.008], [2022.224, 1.606, 0.009], [2022.795, 1.456, 0.006], [2023.221, 1.472, 0.008], [2023.796, 1.339, 0.008], [2024.226, 1.177, 0.009]]
---

## Plain-language summary

In 2015 and 2016 the cores of six galaxies each lit up once and then faded. Months later warm dust around the core began to glow in the infrared, in some cases for years. Such a light echo shows that a lot of energy was released near a massive black hole.

## Introduction

A black hole in a galaxy core can flare when it tears a star apart or when the gas disc around it suddenly changes. Dust further out absorbs the flash and returns it later as infrared light.

## Methods

I searched the Gaia DR4 light curves of quasar candidates for a quiet start, a steep rise and a steady decline. The same selection gave 30 hits in the real curves and 4 in time-reversed ones. It also found known events such as ASASSN-15lh, 1ES 1927+654 and AT 2017gge. NEOWISE exposures were averaged per half-year visit.

## Results

| Object | RA | Dec | Redshift | Visible flare | 4.6 micrometres | Delay (days) |
|---|---:|---:|---:|---:|---:|---:|
| J0240-7153 | 40.03859 | -71.88373 | 0.27 | 8.5x | 9.11x | 415 |
| J0521-3017 | 80.44062 | -30.29621 | 0.076 | 6.5x | 5.67x | 198 |
| J0647-4807 | 101.92627 | -48.12617 | 0.11 | 6.9x | 2.08x | 356 |
| J2058-3806 | 314.51181 | -38.10897 | 0.16 | 5.5x | 3.92x | 41 |
| J2156+2204 | 329.19937 | 22.07355 | 0.59 | 5.3x | 2.71x | 338 |
| J1046+2240 | 161.60439 | 22.66748 | 0.524 | 3.6x | 1.59x | 147 |

J0240-7153 is the clearest case: hardly visible at 4.6 micrometres until November 2015, nine times brighter in 2017 and still above its old level in 2024.

## Discussion

Reasons for caution:

- **J0521-3017 is not new.** Swift observed it 18 times in 2025, so others are already studying it.
- **No spectra from the time of the flares.** A disrupted star cannot be told from a disc flare.
- **Already active cores.** J0647-4807, J2058-3806 and J1046+2240 had the infrared colours of active nuclei before the flare.
- **A supernova near the core** is possible in the nearer spiral galaxies.
- **Rough delays.** NEOWISE visits each position only twice a year, and Gaia may have missed the true peaks.
- **Earlier reports possible.** SIMBAD could not be reached, and two of the cores already appear in a catalogue of infrared-variable active galaxies.
- **Incomplete search.** About a third of the sky was not searched, and only quasar candidates were tested.

Spectra of the galaxies now could still show traces of the flares.
