---
id: 2013-bu1-comet-activity-hendrik
name: '2013 BU1: asteroid that behaves like a comet'
short_description: Listed as an asteroid, but it shows a faint one-sided tail and brightened at both of its last passages by the Sun
claim: 2013 BU1, listed as an asteroid (a = 5.59 au, e = 0.62, q = 2.14 au, Jupiter Tisserand parameter 2.55), is very probably a comet. A stack of 54 public ZTF images from March to May 2026 shows light on one side of the core only, at position angle 126 ± 8 degrees and 10.6 sigma in the strongest sector. Dust released over the previous weeks to about 100 days should lie at 110 to 160 degrees. After correction for distance and phase angle, the object also brightened by about 3 mag around perihelion in 2013 and by about 2.5 mag in 2026.
claim_type: new discovery
status: candidate
kind: cometary-activity-candidate
uat:
- Comets
- Asteroids
- Comet tails
moving: true
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-25'
viewer: data-plot
images:
  cutout: findings/assets/2013-bu1-comet-activity-hendrik/stack_object.webp
  cutouts:
  - src: findings/assets/2013-bu1-comet-activity-hendrik/stack_object.webp
    label: 2013 BU1, 54 ZTF images stacked, 29 arcsec wide (N up, E left)
  - src: findings/assets/2013-bu1-comet-activity-hendrik/stack_stars.webp
    label: Stars from the same images, same scale
  - src: findings/assets/2013-bu1-comet-activity-hendrik/stack_difference.webp
    label: 'Difference: light beside the core, same scale'
  cutout_label: 2013 BU1, 54 ZTF images stacked, 29 arcsec wide (N up, E left)
  crosshair: false
  fov_arcsec: 29
  survey: auto
coords:
  ra_deg: 129.21253
  dec_deg: 26.82473
  epoch_mjd: 61135.165
identifiers:
- 2013 BU1
summary_rows:
- label: light beside the core
  value: 0.43 ± 0.07 of the core flux
  dim: 3 to 9 arcsec, 54 ZTF images, Mar-May 2026
- label: direction of the tail
  value: position angle 126 ± 8 deg
  dim: 'expected for dust weeks to 100 days old: 110 to 160 deg'
- label: brightening 2013
  value: H 18.2 to 14.8
  dim: Catalina G96, V band, same telescope
- label: brightening 2026
  value: H 17.9 to 15.3
  dim: F51 and G96; G96 alone 17.1 to 15.3
- label: orbit
  value: a 5.59 au, e 0.62, i 6.0 deg, q 2.14 au
  dim: Jupiter Tisserand parameter 2.55
- label: perihelion
  value: 24 Apr 2013 and 8 Apr 2026
  dim: ''
- label: not done
  value: no deep image, no spectrum
  dim: not reported to the MPC
viewer_data:
  export_pill: 2013 BU1 · tail and repeated brightening
  plot:
    mode: scatter
    x_label: Days from perihelion
    y_label: Absolute magnitude H
    invert_y: true
    highlight_x: 0
    series:
    - label: 2013 passage
      color: '#b7791f'
      style: points
      points:
      - - -121
        - 18.02
      - - -97
        - 18.19
      - - -95
        - 17.98
      - - -81
        - 18.22
      - - -67
        - 17.73
      - - -13
        - 15.77
      - - 27
        - 14.81
      - - 47
        - 14.92
    - label: 2026 passage
      color: '#2b6cc8'
      style: points
      points:
      - - -90
        - 17.33
      - - -90
        - 17.87
      - - -90
        - 17.94
      - - -86
        - 17.74
      - - -85
        - 17.47
      - - -85
        - 17.67
      - - -84
        - 17.9
      - - -83
        - 17.63
      - - -82
        - 17.8
      - - -81
        - 17.85
      - - -80
        - 17.82
      - - -75
        - 17.63
      - - -75
        - 17.68
      - - -74
        - 17.9
      - - -62
        - 17.08
      - - -60
        - 17.69
      - - -56
        - 17.06
      - - -53
        - 16.98
      - - -49
        - 16.92
      - - -49
        - 17.29
      - - -48
        - 16.13
      - - -46
        - 16.56
      - - -43
        - 16.85
      - - -31
        - 16.92
      - - -31
        - 16.97
      - - -31
        - 17.05
      - - -30
        - 16.42
      - - -30
        - 16.95
      - - -27
        - 16.21
      - - -26
        - 16.08
      - - -26
        - 16.8
      - - -26
        - 16.82
      - - 6
        - 15.55
      - - 32
        - 15.27
      - - 56
        - 16.0
reproduce:
  command: python3 findings/code/2013-bu1-comet-activity-hendrik/analyze.py
  files:
  - path: findings/code/2013-bu1-comet-activity-hendrik/analyze.py
    label: Brightness change and tail measurement
  - path: findings/code/2013-bu1-comet-activity-hendrik/README.md
    label: What each file contains
  - path: findings/code/2013-bu1-comet-activity-hendrik/pipeline/mpc_brightness.py
    label: Reduces the MPC measurements
  - path: findings/code/2013-bu1-comet-activity-hendrik/pipeline/mpc_brightness.csv
    label: Output of mpc_brightness.py
  - path: findings/code/2013-bu1-comet-activity-hendrik/pipeline/tail_stack.py
    label: Stacks the ZTF images and measures the tail
  - path: findings/code/2013-bu1-comet-activity-hendrik/pipeline/ztf_images.csv
    label: List of the ZTF images
  - path: findings/code/2013-bu1-comet-activity-hendrik/pipeline/tail_result.csv
    label: Output of tail_stack.py
  - path: findings/code/2013-bu1-comet-activity-hendrik/pipeline/dust_directions.py
    label: Expected directions of dust
  - path: findings/code/2013-bu1-comet-activity-hendrik/pipeline/dust_directions.txt
    label: Output of dust_directions.py
  repo: null
  data_inputs: MPC observation API, JPL Horizons, ZTF single-exposure science images (IRSA).
credit:
  observed_by: ZTF, Catalina, Pan-STARRS and the other observers in the MPC file
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude (activity); object discovered in 2013
data:
  survey: ZTF; MPC
  release: ZTF public images March to May 2026; MPC observations as of 25 December 2026
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-25'
  sources:
  - Skydex main and pull requests (designation)
  - Minor Planet Center observation file and object type
  - JPL Small-Body Database
  - arXiv and web search
  result: MPC and JPL list the object without comet status. No report of activity was found.
reported_to: not yet
---

## Plain-language summary
2013 BU1 circles the Sun once every 13 years and is listed as an asteroid. In images from spring 2026 it has a faint tail. It also became much brighter than expected at both of its last passages by the Sun. Comets do this when their ice evaporates and carries dust away.

## Evidence
- **Light on one side only.** Compared with stars in the same images, there is extra light to the southeast and none to the northwest.
- **It repeats.** The excess appears in March and in April, in g, r and i, and in both halves of the data:

| Sample | Images | Light beside the core | Position angle | Strongest sector |
|---|---|---|---|---|
| all | 54 | 0.43 ± 0.07 | 126 ± 8° | 10.6 sigma |
| March 2026 | 37 | 0.45 ± 0.08 | 117 ± 10° | 8.0 sigma |
| April 2026 | 16 | 0.47 ± 0.11 | 142 ± 6° | 6.7 sigma |
| g | 10 | 0.42 ± 0.16 | 128 ± 28° | 2.5 sigma |
| r | 23 | 0.52 ± 0.09 | 121 ± 10° | 9.0 sigma |
| i | 21 | 0.31 ± 0.11 | 139 ± 8° | 4.9 sigma |

- **The direction fits dust.** Sunlight pushes fresh dust towards 108 to 113°. Dust about 60 to 100 days old lies between 114 and 161° in April (133 to 220° in March).
- **It brightened twice.** Catalina (G96, V band) measured H = 18.2 at 81 days before perihelion in 2013 and 14.8 at 27 days after. In 2026 H went from 17.9 (F51, 90 days before) to 15.3 (G96, 32 days after).

## Inferred
- **Cause.** Repeated activity near the Sun points to evaporating ice. An impact or fast rotation would not be expected to repeat at the same point of the orbit.
- **Orbit.** A Jupiter Tisserand parameter of 2.55 is typical of Jupiter-family comets.

## Limits
- H uses a standard phase law and fixed colour shifts. Phase angles reach 28°, so single values may be off by a few tenths. The change is far larger.
- A second, separate analysis of ZTF images gave the same one-sided light. Both use the same telescope.
- The quoted errors come from random stars in the same images and from resampling the images.

## Confidence
Judgment calls, not computed probabilities.
- **The brightening is real:** high.
- **The tail is real:** high.
- **Not reported before:** medium.

## Open questions
- **A deep image** from another telescope would show the tail directly.
- **Archive images of 2013** near perihelion may show it as well.

## Reproduce
- `python3 findings/code/2013-bu1-comet-activity-hendrik/analyze.py` prints all numbers.
- The scripts in `pipeline/` rebuild them from public data.

## Corrections
- None yet.
