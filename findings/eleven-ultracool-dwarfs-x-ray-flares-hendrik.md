---
id: eleven-ultracool-dwarfs-x-ray-flares-hendrik
name: X-ray flares on eleven ultracool dwarfs, five of them at the edge of the brown dwarfs
short_description: Dwarfs of only about 2000 to 2500 K that flared in archival XMM-Newton and Chandra data
batch_count: 11
claim: Eleven dwarfs with spectral types around M8 or later flared in X-rays for minutes to hours during archival observations between 2006 and 2024. Four of them are probably L dwarfs and one more may be. X-ray flares on L dwarfs have been described only a few times. The strongest flares released roughly 1e33 erg, similar to the known flare of the L dwarf J0331-27. For none of the eleven flares did we find an earlier report.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- L dwarfs
- Late-type dwarf stars
- Stellar flares
- Stellar x-ray flares
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/eleven-ultracool-dwarfs-x-ray-flares-hendrik/light_curves.webp
  cutouts:
  - src: findings/assets/eleven-ultracool-dwarfs-x-ray-flares-hendrik/light_curves.webp
    label: X-ray photons, hours since the start of each flare
  - src: findings/assets/eleven-ultracool-dwarfs-x-ray-flares-hendrik/dwarfs.webp
    label: The dwarfs in the Legacy Survey (J1032-4209 in 2MASS), 30 arcsec wide
  cutout_label: XMM-Newton and Chandra
  crosshair: false
  survey: auto
coords:
  ra_deg: 313.02378
  dec_deg: -61.06509
  epoch_mjd: 56043.4
identifiers:
- J1257+5654
- J2052-6103
- J2326-5433
- J0916+5124
- J0119+1122
- J1616+2209
- J1019+7324
- J0837-0205
- J1753+6622
- J0200+0038
- J1032-4209
summary_rows:
- label: J1257+5654
  value: 194.2516 +56.9104
  dim: L type from colors, about 150 pc, estimate from colors, XMM-Newton, 30 April 2024
- label: J2052-6103
  value: 313.0238 -61.0651
  dim: L1 from colors, about 320 pc from colors, XMM-Newton 0674370101, 26 April 2012
- label: J2326-5433
  value: 351.5173 -54.5610
  dim: L0 from colors and luminosity, 89 pc, XMM-Newton 0505383301, 28 November 2007
- label: J0916+5124
  value: 139.2465 +51.4140
  dim: L0, 50 pc, Chandra 13593, 24 September 2012
- label: J0119+1122
  value: 19.9283 +11.3782
  dim: M8 to L1, 126 pc, Chandra 11865, 24 June 2010
- label: J1616+2209
  value: 244.1296 +22.1601
  dim: M9, 81 pc, XMM-Newton 0843550401, 24 February 2022
- label: J1019+7324
  value: 154.9952 +73.4024
  dim: M8.5, known binary, 21.6 pc, XMM-Newton 0405020601, 6 October 2006
- label: J0837-0205
  value: 129.3926 -2.0945
  dim: M8, 130 pc, XMM-Newton 0920001601, 23 October 2023
- label: J1753+6622
  value: 268.4507 +66.3678
  dim: M8 from Gaia, 109 pc, Chandra 12928, 1 January 2011
- label: J0200+0038
  value: 30.0989 +0.6460
  dim: M8 from Gaia, 80 pc, Chandra 18639, 9 September 2016
- label: J1032-4209
  value: 158.0576 -42.1499
  dim: M8 from Gaia, 25 pc, XMM-Newton 0883210601, 19 June 2021
viewer_data:
  export_pill: XMM-Newton and Chandra
  plot:
    mode: scatter
    x_label: Hours since the start of the flare
    y_label: Photons
    series:
    - label: J1257+5654, photons per 7 min
      color: '#d98a3d'
      points:
      - - -1.59
        - 0
      - - -1.48
        - 0
      - - -1.36
        - 0
      - - -1.24
        - 0
      - - -1.12
        - 1
      - - -1.0
        - 2
      - - -0.89
        - 0
      - - -0.77
        - 0
      - - -0.65
        - 0
      - - -0.53
        - 0
      - - -0.41
        - 0
      - - -0.3
        - 0
      - - -0.18
        - 0
      - - -0.06
        - 4
      - - 0.06
        - 10
      - - 0.18
        - 7
      - - 0.3
        - 1
      - - 0.41
        - 0
      - - 0.53
        - 1
      - - 0.65
        - 2
      - - 0.77
        - 0
      - - 0.89
        - 1
      - - 1.0
        - 0
      - - 1.12
        - 0
      - - 1.24
        - 2
      - - 1.36
        - 1
      - - 1.48
        - 2
      - - 1.59
        - 2
    - label: J2052-6103, photons per 30 min
      color: '#e8d5a8'
      points:
      - - -5.25
        - 2
      - - -4.75
        - 2
      - - -4.25
        - 2
      - - -3.75
        - 1
      - - -3.25
        - 2
      - - -2.75
        - 2
      - - -2.25
        - 3
      - - -1.75
        - 1
      - - -1.25
        - 1
      - - -0.75
        - 4
      - - -0.25
        - 3
      - - 0.25
        - 24
      - - 0.75
        - 7
      - - 1.25
        - 10
      - - 1.75
        - 7
      - - 2.25
        - 6
      - - 2.75
        - 5
      - - 3.25
        - 3
      - - 3.75
        - 0
    - label: J2326-5433, photons per 10 min
      color: '#b5564e'
      points:
      - - -1.25
        - 27
      - - -1.08
        - 27
      - - -0.92
        - 20
      - - -0.75
        - 30
      - - -0.58
        - 0
      - - -0.42
        - 2
      - - -0.25
        - 1
      - - -0.08
        - 0
      - - 0.08
        - 15
      - - 0.25
        - 7
      - - 0.42
        - 1
      - - 0.58
        - 1
      - - 0.75
        - 0
      - - 0.92
        - 2
      - - 1.08
        - 1
      - - 1.25
        - 0
    - label: J0916+5124, photons per 5 min
      color: '#8fae6b'
      points:
      - - -0.96
        - 0
      - - -0.88
        - 0
      - - -0.79
        - 0
      - - -0.71
        - 1
      - - -0.62
        - 0
      - - -0.54
        - 0
      - - -0.46
        - 0
      - - -0.38
        - 0
      - - -0.29
        - 0
      - - -0.21
        - 0
      - - -0.12
        - 0
      - - -0.04
        - 0
      - - 0.04
        - 5
      - - 0.12
        - 2
      - - 0.21
        - 0
      - - 0.29
        - 2
    - label: J0119+1122, photons per 15 min
      color: '#c9a0c8'
      points:
      - - -0.12
        - 1
      - - 0.12
        - 5
      - - 0.38
        - 2
      - - 0.62
        - 3
      - - 0.88
        - 0
      - - 1.12
        - 0
      - - 1.38
        - 0
      - - 1.62
        - 0
      - - 1.88
        - 1
      - - 2.12
        - 0
      - - 2.38
        - 0
    - label: J1616+2209, photons per 25 min
      color: '#d9c441'
      points:
      - - -1.04
        - 0
      - - -0.62
        - 1
      - - -0.21
        - 2
      - - 0.21
        - 9
      - - 0.62
        - 16
      - - 1.04
        - 7
      - - 1.46
        - 2
      - - 1.88
        - 1
      - - 2.29
        - 1
      - - 2.71
        - 2
      - - 3.12
        - 6
      - - 3.54
        - 2
      - - 3.96
        - 1
      - - 4.38
        - 4
      - - 4.79
        - 1
      - - 5.21
        - 2
    - label: J1019+7324, photons per 15 min
      color: '#9c7a55'
      points:
      - - -1.38
        - 0
      - - -1.12
        - 1
      - - -0.88
        - 0
      - - -0.62
        - 0
      - - -0.38
        - 1
      - - -0.12
        - 2
      - - 0.12
        - 11
      - - 0.38
        - 3
      - - 0.62
        - 1
      - - 0.88
        - 2
      - - 1.12
        - 3
      - - 1.38
        - 3
    - label: J0837-0205, photons per 15 min
      color: '#e07b9a'
      points:
      - - -1.62
        - 0
      - - -1.38
        - 0
      - - -1.12
        - 1
      - - -0.88
        - 0
      - - -0.62
        - 0
      - - -0.38
        - 7
      - - -0.12
        - 1
      - - 0.12
        - 19
      - - 0.38
        - 14
      - - 0.62
        - 8
      - - 0.88
        - 6
      - - 1.12
        - 13
      - - 1.38
        - 7
      - - 1.62
        - 4
    - label: J1753+6622, photons per 15 min
      color: '#a8a8a8'
      points:
      - - -1.38
        - 0
      - - -1.12
        - 0
      - - -0.88
        - 0
      - - -0.62
        - 0
      - - -0.38
        - 0
      - - -0.12
        - 0
      - - 0.12
        - 20
      - - 0.38
        - 2
      - - 0.62
        - 0
      - - 0.88
        - 0
      - - 1.12
        - 0
      - - 1.38
        - 0
    - label: J0200+0038, photons per 15 min
      color: '#c46a2b'
      points:
      - - -2.38
        - 0
      - - -2.12
        - 1
      - - -1.88
        - 3
      - - -1.62
        - 1
      - - -1.38
        - 1
      - - -1.12
        - 1
      - - -0.88
        - 1
      - - -0.62
        - 0
      - - -0.38
        - 1
      - - -0.12
        - 0
      - - 0.12
        - 18
      - - 0.38
        - 7
      - - 0.62
        - 12
      - - 0.88
        - 9
      - - 1.12
        - 8
      - - 1.38
        - 6
      - - 1.62
        - 2
      - - 1.88
        - 5
      - - 2.12
        - 2
      - - 2.38
        - 1
      - - 2.62
        - 5
      - - 2.88
        - 4
      - - 3.12
        - 1
      - - 3.38
        - 3
    - label: J1032-4209, photons per 15 min
      color: '#f0f0e0'
      points:
      - - -4.38
        - 6
      - - -4.12
        - 8
      - - -3.88
        - 56
      - - -3.62
        - 50
      - - -3.38
        - 47
      - - -3.12
        - 51
      - - -2.88
        - 38
      - - -2.62
        - 24
      - - -2.38
        - 22
      - - -2.12
        - 17
      - - -1.88
        - 16
      - - -1.62
        - 16
      - - -1.38
        - 6
      - - -1.12
        - 5
      - - -0.88
        - 10
      - - -0.62
        - 15
      - - -0.38
        - 6
      - - -0.12
        - 9
      - - 0.12
        - 14
      - - 0.38
        - 96
      - - 0.62
        - 168
      - - 0.88
        - 139
      - - 1.12
        - 131
      - - 1.38
        - 126
      - - 1.62
        - 140
      - - 1.88
        - 94
      - - 2.12
        - 23
      - - 2.38
        - 23
      - - 2.62
        - 16
      - - 2.88
        - 14
      - - 3.12
        - 8
      - - 3.38
        - 1
reproduce:
  command: python3 findings/code/eleven-ultracool-dwarfs-x-ray-flares-hendrik/analyze.py
  files:
  - path: findings/code/eleven-ultracool-dwarfs-x-ray-flares-hendrik/analyze.py
    label: Photon counts
  - path: findings/code/eleven-ultracool-dwarfs-x-ray-flares-hendrik/photons.csv
    label: Photon arrival times
  - path: findings/code/eleven-ultracool-dwarfs-x-ray-flares-hendrik/flares.csv
    label: Positions and time windows
  - path: findings/code/eleven-ultracool-dwarfs-x-ray-flares-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: Public XMM-Newton and Chandra event lists named in the summary, Legacy Surveys images, Gaia and published lists of ultracool dwarfs.
credit:
  observed_by: ESA XMM-Newton, NASA Chandra
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude, by searching the archives at the positions of about 80,000 ultracool dwarfs
data:
  survey: XMM-Newton, Chandra
  release: public archives
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position
  - OpenAlex full text, by names
  - EXTraS and CuDiDi flare and transient lists of 2026
  - 5XMM catalogue
  - NED and VSX through the Skydex check
  result: No report of these flares found. J1019+7324 and J1032-4209 are listed as X-ray sources in 5XMM, J1032-4209 as variable, without a link to a dwarf. Similar flares found in the same search but already listed elsewhere were left out. NED lists J2052-6103 only as an infrared source. SIMBAD, Astronomer's Telegram and the Chandra Source Catalog could not be checked.
reported_to: not yet
---

## Plain-language summary
The coolest stars and the warmest brown dwarfs glow at only about 2000 to 2500 kelvin. Their gas is so cool that it hardly couples to magnetic fields, so strong magnetic outbursts are not expected there. Still, now and then one of them flares in X-rays. We found eleven such outbursts in old data. Four or five happened on dwarfs of type L, where only a few X-ray flares were known.

## Evidence
- **Photon counts.** Every flare stands far above the background, see the output below.
- **Several cameras.** Each XMM-Newton flare appears in at least two cameras at the same time.
- **Right place.** The X-ray positions agree with the dwarfs. Proper motion was included where it is known.
- **Few false alarms.** The same search at shifted positions gave about 0.1 to 0.5 false detections at the level of the stronger flares.

Output of analyze.py:
- J1257+5654: 17 photons in 13 minutes, 1.7 expected from the background
- J2052-6103: 37 photons in 80 minutes, 5.6 expected from the background
- J2326-5433: 22 photons in 20 minutes, 2.2 expected from the background
- J0916+5124: 9 photons in 20 minutes, 0.1 expected from the background
- J0119+1122: 10 photons in 40 minutes, 0.2 expected from the background
- J1616+2209: 32 photons in 80 minutes, 7.8 expected from the background
- J1019+7324: 11 photons in 10 minutes, 0.6 expected from the background
- J0837-0205: 39 photons in 40 minutes, 4.6 expected from the background
- J1753+6622: 22 photons in 20 minutes, 0.0 expected from the background
- J0200+0038: 58 photons in 80 minutes, 0.7 expected from the background
- J1032-4209: 583 photons in 80 minutes, 69.5 expected from the background

## Limits
- J1257+5654, J2052-6103 and J2326-5433 have no spectrum. Their types come from colors, for J2326-5433 also from its Gaia luminosity.
- J0916+5124 and J0119+1122 have only about ten flare photons. Both flares are cut off by the start or end of the observation.
- J0119+1122 has a second red object about 4 arcsec away, which Chandra cannot separate at that place in the field.
- One hour before the flare of J2326-5433 there was a storm of background radiation. It was over when the flare began.
- J0200+0038 and J1032-4209 also emit weakly outside the flares.
- The energies are rough estimates, uncertain by a factor of three.

## Confidence
- **The flares are real:** very high for eight, high for J0916+5124, J0119+1122 and J1257+5654.
- **They come from the dwarfs:** very high for those with Gaia data, likely for J2052-6103 and J1257+5654.

## What would help now
Infrared spectra of J1257+5654, J2052-6103 and J2326-5433 would settle their types.
