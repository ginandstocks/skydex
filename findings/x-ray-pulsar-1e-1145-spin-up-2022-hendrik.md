---
id: x-ray-pulsar-1e-1145-spin-up-2022-hendrik
name: X-ray pulsar 1E 1145.1-6141 spinning clearly faster in 2022
short_description: A wind-fed neutron star lost about 0.7 s of spin period between 2019 and 2022
claim: The X-ray pulsar 1E 1145.1-6141 rotated with a period of 296.17 to 296.18 s in May, June and July 2022, corrected for its binary orbit. Our own measurement for July 2019 is 296.89 +- 0.05 s, so the period became about 0.7 s shorter in less than three years. A paper on the same 2019 NuSTAR observation gives 296.653 +- 0.021 s. Even with that value the period fell by almost 0.5 s. We found no earlier report of this spin-up.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- X-ray pulsars
- High mass X-ray binaries
- Neutron star accretion
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/x-ray-pulsar-1e-1145-spin-up-2022-hendrik/periods.webp
  cutouts:
  - src: findings/assets/x-ray-pulsar-1e-1145-spin-up-2022-hendrik/periods.webp
    label: Spin period from 2003 to 2022
  - src: findings/assets/x-ray-pulsar-1e-1145-spin-up-2022-hendrik/star.webp
    label: Position in the Digitized Sky Survey, 90 arcsec wide
  cutout_label: NICER, NuSTAR
  crosshair: false
  survey: auto
coords:
  ra_deg: 176.8689
  dec_deg: -61.9537
  epoch_mjd: 59715.0
identifiers:
- 1E 1145.1-6141
summary_rows:
- label: Jul 2019
  value: 296.89 +- 0.05 s
  dim: NuSTAR 30501002002, this work
- label: Jul 2019
  value: 296.653 +- 0.021 s
  dim: same observation, arXiv 2210.05163
- label: May 2022
  value: 296.17 +- 0.01 s
  dim: NICER 5200010107 to 112
- label: Jun 2022
  value: 296.18 +- 0.01 s
  dim: NICER 5200010114 to 122
- label: Jul 2022
  value: 296.18 +- 0.02 s
  dim: NICER 5200010126 to 135
viewer_data:
  export_pill: NICER, NuSTAR
  plot:
    mode: scatter
    x_label: Year
    y_label: Spin period (s)
    series:
    - label: This work
      color: '#d98a3d'
      points:
      - - 2019.56
        - 296.89
      - - 2022.37
        - 296.172
      - - 2022.46
        - 296.178
      - - 2022.54
        - 296.176
    - label: Published
      color: '#e8d5a8'
      points:
      - - 2003.9
        - 296.695
      - - 2019.56
        - 296.653
reproduce:
  command: python3 findings/code/x-ray-pulsar-1e-1145-spin-up-2022-hendrik/analyze.py
  files:
  - path: findings/code/x-ray-pulsar-1e-1145-spin-up-2022-hendrik/analyze.py
    label: Period search with orbit correction
  - path: findings/code/x-ray-pulsar-1e-1145-spin-up-2022-hendrik/light_curve.csv
    label: X-ray rate in steps of 10 s
  - path: findings/code/x-ray-pulsar-1e-1145-spin-up-2022-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: 'Public event lists: NuSTAR 30501002002, NICER 5200010107 to 5200010135.'
credit:
  observed_by: NICER and NuSTAR (NASA)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: NICER and NuSTAR
  release: public archive event lists
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position and name
  - OpenAlex full text, by names
  - arXiv
  result: The pulsar, its orbit (Ray & Chakrabarty 2002) and a 2019 period (arXiv 2210.05163) are known. No report of the 2022 periods found. SIMBAD and Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
1E 1145.1-6141 is a neutron star that circles a blue supergiant every 14 days. It catches gas from the wind of the giant star. For decades its rotation changed only slowly. In 2022 one turn suddenly took about 0.7 seconds less than in 2019. That is a strong push for a neutron star.

## Evidence
- **Three independent months.** May, June and July 2022 all give 296.17 to 296.18 s with one and the same orbit.
- **The orbit is needed and fits.** With the published orbit the signal becomes stronger in all three months.
- **2019 does not fit.** The 2019 data give 296.85 s without any orbit correction. At 296.18 s the signal is far weaker.
- **Second method.** A separately written program gave the same periods.

Output of the script:
- 2019-07 NuSTAR: no orbit correction 296.86 s, power 1232
- periastron MJD 59701.0: 296.92 s, power 1232
- periastron MJD 59701.2: 296.91 s, power 1232
- periastron MJD 59701.5: 296.90 s, power 1232
- 2022-05 NICER: no orbit correction 296.27 s, power 569
- periastron MJD 59701.0: 296.16 s, power 710
- periastron MJD 59701.2: 296.17 s, power 715
- periastron MJD 59701.5: 296.19 s, power 714
- 2022-06 NICER: no orbit correction 296.28 s, power 522
- periastron MJD 59701.0: 296.18 s, power 602
- periastron MJD 59701.2: 296.18 s, power 606
- periastron MJD 59701.5: 296.17 s, power 606
- 2022-07 NICER: no orbit correction 297.10 s, power 158
- periastron MJD 59701.0: 296.18 s, power 221
- periastron MJD 59701.2: 296.18 s, power 219
- periastron MJD 59701.5: 296.18 s, power 207

## Limits
- For July 2019 a paper lists 296.653 s from the same observation. We cannot explain the difference of 0.24 s. With the published value the spin-up is smaller, and a slowdown before it is not proven.
- The orbit has an uncertain phase after twenty years. We fitted the time of periastron to the 2022 data. This changes the 2019 value by at most a few hundredths of a second.
- July 2022 is weak on its own.
- We have no measurement between 2019 and 2022. The moment of the change is unknown.

## Confidence
- **Faster rotation in 2022 than in 2019:** very high.
- **Size of the change, 0.7 s:** likely. At least 0.45 s with the published value.
- **Not reported before:** likely, with the gaps named above.

## What would help now
A new X-ray observation would show whether the pulsar is still speeding up. An independent look at the 2019 data could settle the difference between the two values.
