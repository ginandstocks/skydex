---
id: four-x-ray-pulsars-small-magellanic-cloud-spin-changes-hendrik
name: Four X-ray pulsars in the Small Magellanic Cloud with large spin changes
short_description: Three speed up strongly, one switched from slowing down to speeding up
batch_count: 4
claim: Four known X-ray pulsars in the Small Magellanic Cloud changed their rotation strongly. SXP202A went from 200.6 s (2007) to 194.5 s (2023), SXP172 from 172.2 s (2000) to 167.4 s (2024) and SXP755 from 751.7 s (2000) to 722.6 s (2021). SXP280 slowed down from 286.0 s (2005) to 294.2 s (2016) and was back at 289.7 to 290.7 s in 2025. We found no earlier report of these latest values.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- X-ray pulsars
- Be X-ray binaries
- Neutron star accretion
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/four-x-ray-pulsars-small-magellanic-cloud-spin-changes-hendrik/periods.webp
  cutouts:
  - src: findings/assets/four-x-ray-pulsars-small-magellanic-cloud-spin-changes-hendrik/periods.webp
    label: Rotation periods of the four pulsars
  - src: findings/assets/four-x-ray-pulsars-small-magellanic-cloud-spin-changes-hendrik/map.webp
    label: Positions in the Small Magellanic Cloud, 2.2 degrees wide, DSS2
  cutout_label: XMM-Newton, NuSTAR, Chandra
  crosshair: false
  survey: auto
coords:
  ra_deg: 14.837
  dec_deg: -72.388
  epoch_mjd: 60181.0
identifiers:
- SXP202A
- SXP172
- SXP755
- SXP280
summary_rows:
- label: SXP202A
  value: 200.6 to 194.5 s
  dim: 2007 to 2023, RA 14.8370, Dec -72.3880
- label: SXP172
  value: 172.2 to 167.4 s
  dim: 2000 to 2024, RA 12.9663, Dec -73.1758
- label: SXP755
  value: 751.7 to 722.6 s
  dim: 2000 to 2021, RA 12.4254, Dec -73.3875
- label: SXP280
  value: 286.0 to 290.7 s
  dim: 2005 to 2025, RA 14.4558, Dec -72.0433
viewer_data:
  export_pill: XMM-Newton, NuSTAR, Chandra
  plot:
    mode: scatter
    x_label: Year
    y_label: Change since the first point (percent)
    series:
    - label: SXP202A
      color: '#d98a3d'
      points:
      - - 2007.43
        - 0.0
      - - 2013.89
        - -0.75
      - - 2016.72
        - -1.35
      - - 2016.72
        - -1.29
      - - 2016.79
        - -1.31
      - - 2016.8
        - -1.15
      - - 2016.81
        - -1.35
      - - 2016.82
        - -1.23
      - - 2016.92
        - -1.29
      - - 2020.21
        - -1.76
      - - 2023.65
        - -3.05
    - label: SXP172
      color: '#e8d5a8'
      points:
      - - 2000.79
        - 0.0
      - - 2009.84
        - -0.89
      - - 2024.71
        - -2.79
    - label: SXP755
      color: '#b05a4a'
      points:
      - - 2000.79
        - 0.0
      - - 2007.28
        - -0.36
      - - 2021.28
        - -3.87
    - label: SXP280
      color: '#8fae7a'
      points:
      - - 2005.24
        - 0.0
      - - 2005.91
        - 0.21
      - - 2005.95
        - 0.54
      - - 2009.74
        - 1.61
      - - 2016.72
        - 2.82
      - - 2016.72
        - 2.96
      - - 2016.79
        - 2.94
      - - 2016.8
        - 2.83
      - - 2016.81
        - 2.98
      - - 2025.64
        - 1.32
      - - 2025.76
        - 1.66
reproduce:
  command: python3 findings/code/four-x-ray-pulsars-small-magellanic-cloud-spin-changes-hendrik/analyze.py
  files:
  - path: findings/code/four-x-ray-pulsars-small-magellanic-cloud-spin-changes-hendrik/analyze.py
    label: Period search
  - path: findings/code/four-x-ray-pulsars-small-magellanic-cloud-spin-changes-hendrik/counts.csv
    label: Photon counts in steps of 10 s
  - path: findings/code/four-x-ray-pulsars-small-magellanic-cloud-spin-changes-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: 'Public event lists: 0110000101, 0212282601, 0304250401, 0304250601, 0404680301, 0500980201, 0601210601, 0601211401, 0700580401, 0780090301, 0780090401, 0780090501, 0780090601, 0780090701, 0780090801, 0780090901, 0841450101, 0864440101, 0903450101, 28037, 30583, 40901003002.'
credit:
  observed_by: XMM-Newton (ESA), NuSTAR and Chandra (NASA)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: XMM-Newton, NuSTAR and Chandra
  release: public archive event lists
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position and name
  - OpenAlex full text, by names
  - arXiv
  result: All four pulsars are known. The spin-up of SXP755 until 2017 is known (arXiv 1802.08205). No report of the latest periods found. SIMBAD and Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
These neutron stars circle hot, massive stars and pull in their gas. The gas can push the neutron star to spin faster, or slow it down. We measured four of them in public X-ray data from 2000 to 2025. Three now turn much faster than before. The fourth slowed down for years and has since turned around.

## The four pulsars
- **SXP202A.** Eleven observations follow one downward trend. It lost 0.28 s per year until March 2020 and 0.75 s per year after that.
- **SXP172.** Its period fell by 0.17 s per year before 2009 and by 0.22 s per year after that.
- **SXP755.** One turn became about 26 s shorter between 2007 and 2021. A paper from 2018 already reported a steady spin-up of 1.1 s per year (arXiv 1802.08205). Our value lies about 5 s below that trend.
- **SXP280.** Nine XMM-Newton observations show it slowing down from 2005 to 2016. Two Chandra observations from August and October 2025 show a shorter period again.

## Evidence
- **Separate cameras agree.** All three XMM-Newton cameras give the same new period for SXP172 and SXP755. Both NuSTAR telescopes agree for SXP202A.
- **A second NuSTAR observation.** SXP202A was seen again two days later (40901003004) with the same period.
- **Not the orbit.** Motion around the companion star changes the periods by a few tenths of a second at most.

Output of the script:
- SXP202A 2007-06-06 0500980201: 200.57 +- 0.12 s, power 87
- SXP202A 2013-11-20 0700580401: 199.09 +- 0.31 s, power 25
- SXP202A 2016-09-19 0780090301: 197.88 +- 0.12 s, power 138
- SXP202A 2016-09-21 0780090401: 198.01 +- 0.10 s, power 134
- SXP202A 2016-10-15 0780090501: 197.97 +- 0.12 s, power 81
- SXP202A 2016-10-19 0780090601: 198.30 +- 0.14 s, power 103
- SXP202A 2016-10-23 0780090701: 197.88 +- 0.14 s, power 87
- SXP202A 2016-10-25 0780090801: 198.11 +- 0.22 s, power 44
- SXP202A 2016-12-02 0780090901: 198.00 +- 0.05 s, power 350
- SXP202A 2020-03-16 0841450101: 197.05 +- 0.02 s, power 138
- SXP202A 2023-08-25 40901003002: 194.46 +- 0.04 s, power 64
- SXP172 2000-10-15 0110000101: 172.21 +- 0.06 s, power 207
- SXP172 2009-11-04 0601211401: 170.69 +- 0.02 s, power 644
- SXP172 2024-09-15 0903450101: 167.40 +- 0.02 s, power 3001
- SXP755 2000-10-15 0110000101: 751.18 +- 1.38 s, power 141
- SXP755 2007-04-11 0404680301: 749.62 +- 2.45 s, power 58
- SXP755 2021-04-10 0864440101: 722.64 +- 0.89 s, power 168
- SXP280 2005-03-27 0212282601: 285.96 +- 0.36 s, power 45
- SXP280 2005-11-27 0304250401: 286.68 +- 0.36 s, power 102
- SXP280 2005-12-11 0304250601: 287.52 +- 0.81 s, power 33
- SXP280 2009-09-27 0601210601: 290.57 +- 0.13 s, power 172
- SXP280 2016-09-19 0780090301: 293.92 +- 0.21 s, power 215
- SXP280 2016-09-21 0780090401: 294.43 +- 0.20 s, power 159
- SXP280 2016-10-15 0780090501: 294.36 +- 0.23 s, power 115
- SXP280 2016-10-19 0780090601: 294.05 +- 0.36 s, power 70
- SXP280 2016-10-23 0780090701: 294.39 +- 0.48 s, power 35
- SXP280 2025-08-22 30583: 289.71 +- 0.42 s, power 31
- SXP280 2025-10-04 28037: 290.70 +- 0.53 s, power 42

## Limits
- There are gaps of many years between the measurements. The changes may have been steady or may have come in bursts.
- The latest values of SXP172 and SXP755 each come from a single observation.
- The turning point of SXP280 lies somewhere between 2016 and 2025.
- Observations with weak pulsations are left out.

## Confidence
- **The period changes are real:** very high for SXP202A, SXP172 and SXP755, high for SXP280.
- **Not reported before:** likely, with the gaps named above.

## What would help now
New X-ray observations would show whether the trends continue. The optical history of the companion stars could show whether they lost more gas in these years.
