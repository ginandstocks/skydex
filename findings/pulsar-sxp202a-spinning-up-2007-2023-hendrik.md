---
id: pulsar-sxp202a-spinning-up-2007-2023-hendrik
name: X-ray pulsar SXP202A spinning up from 200.6 to 194.5 seconds
short_description: Neutron star in the Small Magellanic Cloud, spin-up faster since 2020
claim: The known X-ray pulsar SXP202A in the Small Magellanic Cloud rotated once every 200.58 +- 0.12 s in June 2007 and every 194.46 +- 0.04 s in August 2023. Eleven public observations follow one downward trend. The average change was 0.28 s per year until March 2020 and 0.75 s per year after that. We found no earlier report of this spin-up.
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
  cutout: findings/assets/pulsar-sxp202a-spinning-up-2007-2023-hendrik/periods.webp
  cutouts:
  - src: findings/assets/pulsar-sxp202a-spinning-up-2007-2023-hendrik/periods.webp
    label: Rotation period in eleven observations
  - src: findings/assets/pulsar-sxp202a-spinning-up-2007-2023-hendrik/star.webp
    label: Position in the SkyMapper survey, 60 arcsec wide
  cutout_label: XMM-Newton, NuSTAR
  crosshair: false
  survey: auto
coords:
  ra_deg: 14.837
  dec_deg: -72.388
  epoch_mjd: 60181.0
identifiers:
- SXP202A
- XMMU J005921.0-722317
summary_rows:
- label: '2007-06-06'
  value: 200.58 +- 0.12 s
  dim: XMM-Newton 0500980201
- label: '2013-11-20'
  value: 199.07 +- 0.30 s
  dim: XMM-Newton 0700580401
- label: '2016-12-02'
  value: 197.99 +- 0.05 s
  dim: XMM-Newton 0780090901
- label: '2020-03-16'
  value: 197.05 +- 0.02 s
  dim: XMM-Newton 0841450101
- label: '2023-08-25'
  value: 194.46 +- 0.04 s
  dim: NuSTAR 40901003002
viewer_data:
  export_pill: XMM-Newton, NuSTAR
  plot:
    mode: scatter
    x_label: Year
    y_label: Rotation period (s)
    series:
    - label: XMM-Newton
      color: '#d98a3d'
      points:
      - - 2007.43
        - 200.58
      - - 2013.89
        - 199.07
      - - 2016.72
        - 197.87
      - - 2016.72
        - 198.0
      - - 2016.79
        - 197.95
      - - 2016.8
        - 198.27
      - - 2016.81
        - 197.88
      - - 2016.82
        - 198.12
      - - 2016.92
        - 197.99
      - - 2020.21
        - 197.05
    - label: NuSTAR
      color: '#e8d5a8'
      points:
      - - 2023.65
        - 194.46
reproduce:
  command: python3 findings/code/pulsar-sxp202a-spinning-up-2007-2023-hendrik/analyze.py
  files:
  - path: findings/code/pulsar-sxp202a-spinning-up-2007-2023-hendrik/analyze.py
    label: Period search
  - path: findings/code/pulsar-sxp202a-spinning-up-2007-2023-hendrik/photons.csv
    label: Photon arrival times
  - path: findings/code/pulsar-sxp202a-spinning-up-2007-2023-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: 'Public event lists: 0500980201, 0700580401, 0780090301, 0780090401, 0780090501, 0780090601, 0780090701, 0780090801, 0780090901, 0841450101, 40901003002.'
credit:
  observed_by: XMM-Newton (ESA), NuSTAR (NASA)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: XMM-Newton and NuSTAR
  release: public archive event lists
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position and name
  - OpenAlex full text, by names
  - arXiv
  result: The pulsar is known. No report of this spin-up found. SIMBAD and Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
SXP202A is a neutron star that circles a hot, massive star. Gas from the star falls onto it and pushes it around, like water on a mill wheel. We measured its rotation in all public XMM-Newton observations and in one from NuSTAR. In sixteen years one turn became six seconds shorter. Almost half of that came after 2020.

## Evidence
- **One smooth trend.** All eleven clear detections fall on the same downward line.
- **Repeatable.** Seven observations from autumn 2016 agree within their errors, at about 198 s.
- **Two telescopes.** Both NuSTAR telescopes show 194.4 to 194.5 s independently. There is no comparable signal near the old value of 202 s.
- **Not the orbit.** Motion around the companion star changes the period by about 0.1 s at most.

Output of the script:
- 2007-06-06 0500980201: 200.58 +- 0.12 s, power 89, 4980 photons
- 2013-11-20 0700580401: 199.07 +- 0.30 s, power 26, 1609 photons
- 2016-09-19 0780090301: 197.87 +- 0.12 s, power 141, 2398 photons
- 2016-09-21 0780090401: 198.00 +- 0.10 s, power 135, 2056 photons
- 2016-10-15 0780090501: 197.95 +- 0.12 s, power 82, 1427 photons
- 2016-10-19 0780090601: 198.27 +- 0.14 s, power 106, 1426 photons
- 2016-10-23 0780090701: 197.88 +- 0.14 s, power 87, 1249 photons
- 2016-10-25 0780090801: 198.12 +- 0.22 s, power 44, 605 photons
- 2016-12-02 0780090901: 197.99 +- 0.05 s, power 352, 5030 photons
- 2020-03-16 0841450101: 197.05 +- 0.02 s, power 141, 7199 photons
- 2023-08-25 40901003002: 194.46 +- 0.04 s, power 61, 1274 photons

## Limits
- There is no measurement between March 2020 and August 2023. The spin-up may have been steady or may have come in one burst.
- The value from 2023 comes from a single observation.
- The estimate of the orbital effect assumes a speed of up to 150 km/s along the line of sight.
- Older observations show only weak pulsations and are left out.

## Confidence
- **The spin-up is real:** very high.
- **It became faster after 2020:** high.
- **Not reported before:** likely, with the gaps named above.

## What would help now
A new X-ray observation would show whether the pulsar is still speeding up. The optical history of the companion star could show whether it lost more gas after 2020.
