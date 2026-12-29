---
id: ten-nuclear-flares-gaia-hendrik
name: Ten flares in the centers of quiet galaxies, 2014 to 2018
short_description: Hot, single flares in galaxy centers in Gaia DR4, one with an infrared echo, probably stars torn apart by black holes
claim: In Gaia DR4 light curves, ten galaxy centers show one bright flare between 2014 and 2018 with a fast rise and a decline over months. The extra light is blue and sits in the center to within about ten thousandths of an arcsecond. The best case, 225.21651 +47.27406, became three times as bright in late 2018 and was followed by an infrared echo of 0.3 mag at 4.6 microns from 2020 on. The most likely explanation is a tidal disruption event. None has a spectrum from the flare, so all are candidates.
claim_type: archival candidate
status: candidate
kind: transient-candidate
uat:
- Tidal disruption
- Supermassive black holes
- Transient sources
- Galaxy nuclei
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
batch_count: 10
viewer: data-plot
images:
  cutout: findings/assets/ten-nuclear-flares-gaia-hendrik/galaxy1.webp
  cutouts:
  - src: findings/assets/ten-nuclear-flares-gaia-hendrik/galaxy1.webp
    label: Flare 1, host galaxy, Pan-STARRS, 60 arcsec wide
  - src: findings/assets/ten-nuclear-flares-gaia-hendrik/galaxy2.webp
    label: Flare 2, host galaxy, Legacy Survey, 60 arcsec wide
  - src: findings/assets/ten-nuclear-flares-gaia-hendrik/all.webp
    label: All ten flares, Gaia G, usual light = 1
  - src: findings/assets/ten-nuclear-flares-gaia-hendrik/field.webp
    label: Flare 1 in its surroundings, 60 arcsec wide
  cutout_label: Flare 1, host galaxy, Pan-STARRS
  crosshair: false
  survey: auto
coords:
  ra_deg: 225.21651
  dec_deg: 47.27406
summary_rows:
- label: Flares
  value: '10'
  dim: brightest between late 2014 and late 2018
- label: Best case
  value: 225.21651 +47.27406, z 0.0886
  dim: 3.2 times the usual light, infrared echo
- label: Peak
  value: 1.6 to 15 times the usual light
  dim: median of the Gaia visits within 60 days
- label: Color of the extra light
  value: BP-RP -0.6 to +0.5
  dim: bluer than a normal supernova after peak
- label: Redshifts
  value: 0.044 to 0.18
  dim: partly rough estimates
viewer_data:
  export_pill: Gaia and NEOWISE
  plot:
    mode: scatter
    x_label: Year
    y_label: Light of the center (usual = 1)
    series:
    - label: Gaia G, visible
      color: '#d9a441'
      style: scatter
      points:
      - - 2014.715
        - 1.45
      - - 2014.715
        - 1.23
      - - 2014.716
        - 1.12
      - - 2014.841
        - 0.96
      - - 2014.945
        - 1.12
      - - 2015.031
        - 1.0
      - - 2015.098
        - 0.95
      - - 2015.204
        - 1.31
      - - 2015.247
        - 0.96
      - - 2015.362
        - 0.94
      - - 2015.52
        - 0.98
      - - 2015.61
        - 0.95
      - - 2015.61
        - 0.97
      - - 2015.689
        - 1.02
      - - 2015.689
        - 1.09
      - - 2015.81
        - 1.1
      - - 2015.881
        - 0.92
      - - 2015.881
        - 0.91
      - - 2015.976
        - 0.97
      - - 2015.977
        - 0.94
      - - 2016.067
        - 1.18
      - - 2016.127
        - 0.99
      - - 2016.127
        - 0.9
      - - 2016.237
        - 1.02
      - - 2016.237
        - 0.98
      - - 2016.279
        - 1.06
      - - 2016.725
        - 1.14
      - - 2016.725
        - 1.12
      - - 2016.846
        - 1.19
      - - 2017.312
        - 1.07
      - - 2017.586
        - 1.06
      - - 2017.692
        - 0.94
      - - 2017.762
        - 1.04
      - - 2017.88
        - 1.03
      - - 2017.958
        - 0.92
      - - 2018.186
        - 0.84
      - - 2018.3
        - 0.89
      - - 2018.62
        - 1.37
      - - 2018.733
        - 2.52
      - - 2018.733
        - 2.53
      - - 2018.801
        - 2.82
      - - 2018.801
        - 3.16
      - - 2018.913
        - 3.2
      - - 2018.913
        - 3.35
      - - 2018.995
        - 3.23
      - - 2018.995
        - 3.09
      - - 2019.068
        - 3.19
      - - 2019.217
        - 2.93
      - - 2019.331
        - 2.73
      - - 2019.332
        - 2.76
      - - 2019.381
        - 2.68
      - - 2019.574
        - 2.58
      - - 2019.574
        - 2.15
      - - 2019.683
        - 1.99
      - - 2019.729
        - 1.76
      - - 2019.891
        - 1.6
      - - 2019.891
        - 1.72
      - - 2019.991
        - 1.43
    - label: NEOWISE 4.6 micron
      color: '#c4573a'
      style: scatter
      points:
      - - 2014.03
        - 0.996
      - - 2014.51
        - 0.977
      - - 2015.02
        - 1.026
      - - 2015.5
        - 1.041
      - - 2016.02
        - 1.044
      - - 2016.48
        - 1.085
      - - 2017.02
        - 0.946
      - - 2017.47
        - 0.99
      - - 2018.02
        - 0.999
      - - 2018.46
        - 1.001
      - - 2019.02
        - 1.044
      - - 2019.46
        - 1.047
      - - 2020.02
        - 1.341
      - - 2020.45
        - 1.3
      - - 2021.02
        - 1.381
      - - 2021.45
        - 1.319
      - - 2022.02
        - 1.325
      - - 2022.46
        - 1.182
      - - 2023.02
        - 1.248
      - - 2023.46
        - 1.157
      - - 2024.02
        - 1.101
      - - 2024.45
        - 1.073
reproduce:
  command: python3 findings/code/ten-nuclear-flares-gaia-hendrik/analyze.py
  files:
  - path: findings/code/ten-nuclear-flares-gaia-hendrik/analyze.py
    label: Quiet level, peak, color, infrared echo
  - path: findings/code/ten-nuclear-flares-gaia-hendrik/flares.csv
    label: Positions, redshifts, peak dates
  - path: findings/code/ten-nuclear-flares-gaia-hendrik/gaia.csv
    label: Gaia DR4 visits of all ten centers
  - path: findings/code/ten-nuclear-flares-gaia-hendrik/infrared.csv
    label: NEOWISE half-year medians for flare 1
  - path: findings/code/ten-nuclear-flares-gaia-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Gaia DR4 epoch photometry, NEOWISE single exposures (IRSA), ZTF light curves (IRSA).
credit:
  observed_by: ESA Gaia, NASA NEOWISE, Zwicky Transient Facility
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching Gaia DR4 light curves for galaxy centers that flared once
data:
  survey: Gaia
  release: DR4
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position
  - Transient Name Server (copy of 27 December 2026)
  - Gaia Photometric Science Alerts
  - ZTF nuclear transient candidates, Zenodo 21628415
  - Gaia DR4 transient catalogue, Zenodo 25661024
  - AAVSO VSX (mirror copy, not up to date)
  - VLASS-selected events, arXiv 2310.03791
  - OpenAlex
  - Zenodo
  result: No report of any of the ten flares found. An eleventh one from the same search, 307.69726 +4.22527, turned out to be the published event VT J2030 (Somalwar et al., arXiv 2310.03791) and is not part of this entry. None is among the 53 flares and 580 slow flares of the Skydex entry flares-in-galaxy-centers-2014-2020 (28 December 2026), which searched the same Gaia data with other limits. A later X-ray source at flare 10 (eRASSt J213649-603622) was targeted by another team, but we found no mention of the optical flare. SIMBAD did not answer for all positions.
reported_to: not yet
---

## Plain-language summary
Most large galaxies have a giant black hole in the center that does nothing for a long time. When a star comes too close, it is torn apart, and its gas glows hot for months. In ten galaxies the center flared up once like this and then went quiet again. The flares happened between 2014 and 2018 and were sitting in the archive.

## Evidence
- **One flare, otherwise quiet.** Before and after the flare the centers vary by 6 to 16 percent, during the flare they reach 1.6 to 15 times their usual light.
- **Hot light.** The extra light is blue, which fits gas hotter than about 10,000 K. For flares 1, 2, 3, 4 and 5 our temperature estimate is above 20,000 K.
- **In the center.** The Gaia positions of the extra light agree with the galaxy centers to about 10 milliarcseconds.
- **Seen by a second telescope.** ZTF shows the decline of flares 1, 3, 4 and 6 independently. Flare 1 is 0.5 mag brighter than usual in g and 0.15 mag in r.
- **An echo.** At flare 1 the infrared light rises a year after the peak and stays high until 2022, as expected when dust around the center is heated.

Output of the script:
- Flare 1 (225.21651 47.27406): 7 visits near the peak, 3.2 times the usual light, quiet scatter 9 %, 37 quiet visits, color of the extra light BP-RP -0.58
- Flare 2 (335.65203 -69.91857): 4 visits near the peak, 4.2 times the usual light, quiet scatter 16 %, 43 quiet visits, color of the extra light BP-RP -0.24
- Flare 3 (145.16554 -7.15372): 5 visits near the peak, 5.4 times the usual light, quiet scatter 15 %, 20 quiet visits, color of the extra light BP-RP +0.17
- Flare 4 (20.15829 41.55416): 14 visits near the peak, 2.7 times the usual light, quiet scatter 16 %, 26 quiet visits, color of the extra light BP-RP +0.05
- Flare 5 (256.94129 21.52924): 12 visits near the peak, 1.7 times the usual light, quiet scatter 6 %, 113 quiet visits, color of the extra light BP-RP -0.43
- Flare 6 (37.21605 37.72414): 6 visits near the peak, 3.9 times the usual light, quiet scatter 8 %, 20 quiet visits, color of the extra light BP-RP -0.00
- Flare 7 (169.52143 2.02934): 19 visits near the peak, 1.6 times the usual light, quiet scatter 7 %, 30 quiet visits, color of the extra light BP-RP -0.24
- Flare 8 (21.2472 -29.4473): 4 visits near the peak, 2.3 times the usual light, quiet scatter 8 %, 18 quiet visits, color of the extra light BP-RP +0.21
- Flare 9 (122.34575 23.18036): 7 visits near the peak, 15.2 times the usual light, quiet scatter 7 %, 6 quiet visits, color of the extra light BP-RP -0.16
- Flare 10 (324.20599 -60.60526): 4 visits near the peak, 4.8 times the usual light, quiet scatter 7 %, 53 quiet visits, color of the extra light BP-RP +0.05
- Flare 1 infrared W1: 0.18 mag brighter in 2020 to 2022, earlier scatter 0.01 mag
- Flare 1 infrared W2: 0.31 mag brighter in 2020 to 2022, earlier scatter 0.04 mag

## Limits
- There is no spectrum from any flare. Unusual supernovae in the center, or a short outburst of a weakly active black hole, remain possible for single cases.
- Several redshifts are only estimated from colors. Flares 1, 3, 5 and 7 have a spectrum of the galaxy.
- Flare 9 has only six quiet visits in the script, and the rise of flare 8 is barely covered.
- Flare 6 gets slightly brighter again in early 2020. That could be a second flare or a restless center.
- The position of flare 10 differs from the center by 9 +- 1 milliarcseconds. This could be a small systematic error or a real offset.

- Spectra taken years after the flare exist for flares 3 (DESI 2021, SDSS-V 2024), 5 (MaNGA 2019, DESI 2022) and 7 (DESI 2022, SDSS-V 2023). They show no clear change compared with quiet galaxies, which neither proves nor excludes the interpretation.

## Confidence
- **The flares are real:** very high.
- **Stars torn apart by black holes:** very likely for flares 1 to 4, likely for the others.

## What would help now
Late spectra of the galaxies to rule out a normally active center, and a check of old spectra from 2018 and 2019 that happened to be taken during a flare.
