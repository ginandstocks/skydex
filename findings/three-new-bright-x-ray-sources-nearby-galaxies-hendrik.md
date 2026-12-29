---
id: three-new-bright-x-ray-sources-nearby-galaxies-hendrik
name: Three new bright X-ray sources in NGC 1316, M86 and NGC 4302
short_description: Switched on between 2018 and 2026, about 1.3 to 3.1e39 erg/s in Chandra data
claim: Three galaxies each show an X-ray source that older Chandra observations do not contain. In NGC 1316 it was absent on 4 January 2026 and shone with about 3e39 erg/s on 29 April and 1 May 2026. In M86 it appears on 18 December 2025 with about 1.3e39 erg/s. In NGC 4302 it was absent in 2018, faint in June 2025 and reached about 1.4e39 erg/s in July 2026. Gas falling onto a black hole or a neutron star in a binary is the likely explanation. We found no earlier report.
claim_type: archival candidate
status: candidate
kind: transient
batch_count: 3
uat:
- X-ray transient sources
- Ultraluminous x-ray sources
- X-ray binary stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/three-new-bright-x-ray-sources-nearby-galaxies-hendrik/before-after.webp
  cutouts:
  - src: findings/assets/three-new-bright-x-ray-sources-nearby-galaxies-hendrik/before-after.webp
    label: X-ray images before and after, 36 arcsec wide
  - src: findings/assets/three-new-bright-x-ray-sources-nearby-galaxies-hendrik/rates.webp
    label: X-ray count rates since 2000
  - src: findings/assets/three-new-bright-x-ray-sources-nearby-galaxies-hendrik/ngc1316.webp
    label: Position in NGC 1316, Legacy Surveys, 13 arcmin wide
  cutout_label: Chandra
  crosshair: false
  survey: auto
coords:
  ra_deg: 50.67652
  dec_deg: -37.14884
  epoch_mjd: 61159.3
identifiers:
- NGC 1316
- M86
- NGC 4406
- NGC 4302
summary_rows:
- label: NGC 1316
  value: 50.67652 -37.14884
  dim: 0 counts in 42 ks on 4 January 2026, then 45 and 54 counts in 14 and 15 ks
- label: M86
  value: 186.62240 +12.96329
  dim: 44 counts in 19 ks on 18 December 2025
- label: NGC 4302
  value: 185.42623 +14.58565
  dim: 1 count in 22 ks in 2018, 27, 27 and 15 counts in July 2026
- label: Luminosity
  value: about 1.3 to 3.1e39 erg/s
  dim: 0.5 to 7 keV, simple spectrum, good to about 30 percent, M86 0.7 to 1.8e39
viewer_data:
  export_pill: Chandra
  plot:
    mode: scatter
    x_label: Year
    y_label: Counts per ks, 0.5 to 7 keV
    series:
    - label: NGC 1316
      color: '#e2b04a'
      points:
      - - 2001.3
        - -0.043
      - - 2019.29
        - -0.002
      - - 2019.3
        - -0.062
      - - 2019.3
        - 0.062
      - - 2019.31
        - -0.036
      - - 2019.32
        - -0.018
      - - 2025.33
        - 0.072
      - - 2025.34
        - -0.04
      - - 2025.46
        - -0.036
      - - 2026.01
        - -0.026
      - - 2026.33
        - 3.277
      - - 2026.34
        - 3.669
    - label: M86
      color: '#f3e3c2'
      points:
      - - 2000.27
        - 0.087
      - - 2005.19
        - -0.099
      - - 2008.29
        - -0.111
      - - 2008.29
        - -0.11
      - - 2016.34
        - -0.038
      - - 2025.97
        - 2.239
    - label: NGC 4302
      color: '#c9704a'
      points:
      - - 2018.27
        - 0.023
      - - 2018.27
        - -0.066
      - - 2025.5
        - 0.627
      - - 2026.54
        - 1.335
      - - 2026.54
        - 1.355
      - - 2026.55
        - 1.456
reproduce:
  command: python3 findings/code/three-new-bright-x-ray-sources-nearby-galaxies-hendrik/measure.py
  files:
  - path: findings/code/three-new-bright-x-ray-sources-nearby-galaxies-hendrik/measure.py
    label: Count rates before and after
  - path: findings/code/three-new-bright-x-ray-sources-nearby-galaxies-hendrik/observations.csv
    label: All Chandra observations that contain the positions
  repo: null
  data_inputs: Public Chandra ACIS event files, observation numbers in observations.csv.
credit:
  observed_by: NASA Chandra
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event files
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing old and new Chandra data of 379 galaxies
data:
  survey: Chandra
  release: public archive
  usage_rules: public data; derived counts only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position
  - NED, by position
  - OpenAlex
  - arXiv
  result: No report of these three sources found. The teams behind the recent Chandra observations may already know them. SIMBAD, TNS and the Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
In three galaxies, about 50 to 70 million light-years away, an X-ray source has switched on. Each gives off several hundred thousand times as much energy in X-rays as the Sun does in total. Most likely a black hole or a neutron star has started to swallow a lot of gas from a companion star. The start of such an outburst is rarely caught.

## Evidence
- **Same measurement for all.** Counts between 0.5 and 7 keV in a circle around each position, background from a ring around it. The circle grows toward the edge of the detector, where images get blurred.
- **NGC 1316.** Ten observations before, the last one in January 2026, show nothing. Two observations three days apart in spring 2026 show it clearly.
- **NGC 4302.** Seen in all four observations since June 2025, on three different days.
- **Second method.** A separate fit with a model of the telescope blur confirms all three.
- **Not a flaring star nearby.** The Legacy Surveys show no star or bright cluster at the positions in NGC 1316 and M86. NED lists a faint star cluster candidate 2.0 arcsec from the source in NGC 1316, which is probably too far away. In NGC 4302 the position lies in the dust lane.

Output of measure.py:
- NGC 1316 before: 10 observations within 10 arcmin of the axis, 332 ks, 19 counts, 25.9 expected from the background
- NGC 1316 2026-04-29: 45 counts, 0.4 from the background, 3.28 +- 0.49 counts/ks
- NGC 1316 2026-05-01: 54 counts, 0.4 from the background, 3.67 +- 0.50 counts/ks
- M86 before: 5 observations within 10 arcmin of the axis, 120 ks, 57 counts, 65.5 expected from the background
- M86 2025-12-18: 44 counts, 1.2 from the background, 2.24 +- 0.35 counts/ks
- NGC 4302 before: 2 observations within 10 arcmin of the axis, 22 ks, 1 counts, 1.2 expected from the background
- NGC 4302 2025-06-29: 21 counts, 0.9 from the background, 0.63 +- 0.14 counts/ks
- NGC 4302 2026-07-15: 27 counts, 0.7 from the background, 1.33 +- 0.26 counts/ks
- NGC 4302 2026-07-15: 27 counts, 0.6 from the background, 1.36 +- 0.27 counts/ks
- NGC 4302 2026-07-19: 15 counts, 0.3 from the background, 1.46 +- 0.38 counts/ks

## Limits
- M86 rests on a single bright observation.
- In 2013 the M86 position lies far off-axis in the hot gas of the galaxy. The counts there follow the gas, but a fainter source could hide in it. This observation is in the table and not in the plot.
- The background ring near M86 is uneven for the same reason, so older limits there are approximate.
- A distant active galaxy behind one of them is not fully excluded.
- The luminosities assume a simple spectrum and that the sources belong to the galaxies.

## Confidence
- **Sources brightened strongly:** very high for NGC 1316 and NGC 4302, high for M86.
- **They belong to the galaxies:** likely.
- **Black hole or neutron star:** open.

## What would help now
A short X-ray observation of each galaxy to see whether the sources still shine, and a longer one to look for pulsations.
