---
id: pulsar-sxp1323-spin-reversal-2024-hendrik
name: X-ray pulsar SXP1323 reversed from spin-up to spin-down by October 2024
short_description: Fast spin-up of a neutron star in the Small Magellanic Cloud has ended
claim: The X-ray pulsar SXP1323 in the Small Magellanic Cloud is known for its very fast spin-up. Its period fell from 1356 s in April 2005 to 925 to 929 s in October 2023. In October 2024 it was 974.3 +- 1.0 s with XMM-Newton and 973.3 +- 1.2 s with NuSTAR, about 47 s longer than a year before. Chandra data from May 2024 give 943 +- 6 s, in between. The torque on the neutron star must have reversed around the turn of the year 2023/2024. We found no earlier report of this reversal.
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
  cutout: findings/assets/pulsar-sxp1323-spin-reversal-2024-hendrik/periods.webp
  cutouts:
  - src: findings/assets/pulsar-sxp1323-spin-reversal-2024-hendrik/periods.webp
    label: Rotation period from 2005 to 2024
  - src: findings/assets/pulsar-sxp1323-spin-reversal-2024-hendrik/star.webp
    label: Position in the SkyMapper survey, 60 arcsec wide
  cutout_label: XMM-Newton, NuSTAR, Chandra
  crosshair: false
  survey: auto
coords:
  ra_deg: 15.906
  dec_deg: -72.026
  epoch_mjd: 60610.0
identifiers:
- SXP1323
- RX J0103.6-7201
summary_rows:
- label: '2005-04-17'
  value: 1355.8 +- 3.3 s
  dim: XMM-Newton 0135722501
- label: '2016-10-26'
  value: 1091.6 +- 2.2 s
  dim: XMM-Newton 0412983201
- label: '2021-10-30'
  value: 955.6 +- 2.1 s
  dim: XMM-Newton 0810880801
- label: '2023-10-25'
  value: 929.0 +- 1.5 s
  dim: XMM-Newton 0810881501
- label: '2024-10-26'
  value: 974.3 +- 1.0 s
  dim: XMM-Newton 0810881701
- label: '2024-10-27'
  value: 973.3 +- 1.2 s
  dim: NuSTAR 91001352002
viewer_data:
  export_pill: XMM-Newton, NuSTAR, Chandra
  plot:
    mode: scatter
    x_label: Year
    y_label: Rotation period (s)
    series:
    - label: XMM-Newton
      color: '#d98a3d'
      points:
      - - 2005.3
        - 1355.8
      - - 2006.3
        - 1341.0
      - - 2007.32
        - 1299.4
      - - 2007.82
        - 1292.9
      - - 2008.3
        - 1273.3
      - - 2014.8
        - 1149.3
      - - 2015.83
        - 1135.8
      - - 2015.83
        - 1134.6
      - - 2016.32
        - 1123.7
      - - 2016.82
        - 1091.6
      - - 2016.92
        - 1088.5
      - - 2017.84
        - 1062.3
      - - 2017.84
        - 1061.7
      - - 2018.83
        - 1032.4
      - - 2018.83
        - 1037.2
      - - 2019.84
        - 1006.8
      - - 2020.83
        - 979.5
      - - 2020.83
        - 977.2
      - - 2021.83
        - 955.6
      - - 2021.83
        - 958.6
      - - 2022.82
        - 947.2
      - - 2023.82
        - 929.0
      - - 2023.82
        - 925.2
      - - 2024.82
        - 974.3
    - label: NuSTAR
      color: '#e8d5a8'
      points:
      - - 2024.82
        - 973.3
    - label: Chandra
      color: '#b05a4a'
      points:
      - - 2024.39
        - 943.5
reproduce:
  command: python3 findings/code/pulsar-sxp1323-spin-reversal-2024-hendrik/analyze.py
  files:
  - path: findings/code/pulsar-sxp1323-spin-reversal-2024-hendrik/analyze.py
    label: Period search
  - path: findings/code/pulsar-sxp1323-spin-reversal-2024-hendrik/counts.csv
    label: Photon counts in steps of 20 s
  - path: findings/code/pulsar-sxp1323-spin-reversal-2024-hendrik/counts_chandra.csv
    label: The same for Chandra, May 2024
  - path: findings/code/pulsar-sxp1323-spin-reversal-2024-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: 'Public event lists: 0135722501, 0135722701, 0412980201, 0412980301, 0412980501, 0412982201, 0412982501, 0412982401, 0791580701, 0412983201, 0412983301, 0412983401, 0412983501, 0810880101, 0810880201, 0810880501, 0810880601, 0810880701, 0810880801, 0810880901, 0810881001, 0810881501, 0810881401, 0810881701, 91001352002, 28432, 28433, 28434.'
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
  result: The pulsar and its spin-up until 2020 are known (arXiv 2108.11517 and 2107.05589). No report of a reversal found. SIMBAD and Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
SXP1323 is a neutron star that circles a hot, massive star. Gas from the star falls onto it. For eighteen years this gas pushed the neutron star around faster and faster. One turn became more than seven minutes shorter. Then the trend turned. Within a year after October 2023, one turn became 47 seconds longer. The same gas that sped it up may now be slowing it down.

## Evidence
- **Long, steady trend before.** Clear detections from 2005 to 2023 follow one downward line.
- **Clear jump up.** In October 2023 two observations gave 929 and 925 s. In October 2024 all three XMM-Newton cameras gave 971 to 979 s.
- **Two telescopes.** NuSTAR observed one day later. Both of its telescopes gave 973 to 974 s independently.
- **A step in between.** Three Chandra observations from May 2024 are too short to measure the period well one by one. Together they give 943 s. In 300 simulated data sets without a signal, none reached this strength.
- **Not the orbit.** Motion in the 26-day orbit changes the period by less than one second.

Output of the script:
- 2005-04-17 0135722501: 1356.7 +- 3.3 s, power 139, 12462 photons
- 2006-04-20 0135722701: 1341.0 +- 3.2 s, power 206, 14876 photons
- 2007-04-25 0412980201: 1299.4 +- 2.3 s, power 239, 11276 photons
- 2007-10-26 0412980301: 1291.4 +- 3.6 s, power 97, 8631 photons
- 2008-04-19 0412980501: 1272.5 +- 4.5 s, power 89, 12214 photons
- 2014-10-20 0412982201: 1149.2 +- 4.6 s, power 44, 3940 photons
- 2015-10-28 0412982501: 1134.5 +- 4.7 s, power 40, 3088 photons
- 2015-10-30 0412982401: 1135.1 +- 3.2 s, power 69, 15229 photons
- 2016-04-26 0791580701: 1123.6 +- 5.7 s, power 32, 2199 photons
- 2016-10-26 0412983201: 1092.7 +- 2.2 s, power 142, 8103 photons
- 2016-12-03 0412983301: 1088.4 +- 4.2 s, power 43, 3689 photons
- 2017-11-02 0412983401: 1062.3 +- 2.1 s, power 91, 23109 photons
- 2017-11-04 0412983501: 1061.7 +- 3.3 s, power 48, 8017 photons
- 2018-10-28 0810880101: 1031.9 +- 1.7 s, power 188, 8295 photons
- 2018-10-28 0810880201: 1037.2 +- 2.8 s, power 71, 4424 photons
- 2019-11-04 0810880501: 1007.3 +- 2.5 s, power 61, 9057 photons
- 2020-10-29 0810880601: 979.1 +- 1.8 s, power 141, 7260 photons
- 2020-10-30 0810880701: 977.6 +- 3.2 s, power 45, 4350 photons
- 2021-10-30 0810880801: 955.6 +- 2.1 s, power 98, 2881 photons
- 2021-10-30 0810880901: 958.2 +- 2.4 s, power 63, 1675 photons
- 2022-10-26 0810881001: 948.0 +- 3.7 s, power 31, 1462 photons
- 2023-10-25 0810881501: 929.0 +- 1.5 s, power 188, 7909 photons
- 2023-10-26 0810881401: 925.6 +- 1.9 s, power 110, 3231 photons
- 2024-10-26 0810881701: 974.3 +- 1.0 s, power 267, 9917 photons
- 2024-10-27 91001352002: 973.5 +- 1.2 s, power 68, 1078 photons
- May 2024, three Chandra observations together: 944 s, range 938 to 950 s, power 49

## Limits
- The exact time of the reversal is not known. It lies between October 2023 and May 2024.
- The two best measurements after the reversal were made within two days.
- In October 2025 the source was too faint for a secure period.
- XMM-Newton observed the field again in October 2026. These data are not public yet.
- Observations with weak pulsations are left out. This explains most of the gap between 2008 and 2014.

## Confidence
- **The period became longer after October 2023:** very high.
- **It is a true reversal of the torque:** high.
- **Not reported before:** likely, with the gaps named above.

## What would help now
A new X-ray observation would show whether the pulsar is still slowing down. Monitoring data from 2024 could narrow down the moment of the reversal.
