---
id: rubin-170028517884952738-eclipsing-wd-hendrik
name: 'Rubin 170028517884952738: probable white dwarf totally eclipsed every 105.77 minutes'
short_description: A faint blue star vanishes for about 90 seconds in every orbit; the companion may be a brown dwarf
claim: A faint blue point source (g = 23.2) in public Rubin data of February 2026 disappears for about 90 seconds every 105.77 minutes. Six eclipses in five nights fit one period, and no flux is left at mid-eclipse. Color and duration point to a white dwarf with a dark companion of roughly 0.03 to 0.13 solar radii, possibly a brown dwarf. There is no spectrum.
claim_type: new analysis of a known object
status: candidate
kind: eclipsing-binary-candidate
uat:
- Eclipsing binary stars
- White dwarf stars
- Brown dwarfs
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/rubin-170028517884952738-eclipsing-wd-hendrik/field.webp
  cutouts:
  - src: findings/assets/rubin-170028517884952738-eclipsing-wd-hendrik/field.webp
    label: Legacy Survey color image, 27 arcsec wide, north up, east left. The circle marks the star
  - src: findings/assets/rubin-170028517884952738-eclipsing-wd-hendrik/normal.webp
    label: Rubin template image with the star at normal brightness
  - src: findings/assets/rubin-170028517884952738-eclipsing-wd-hendrik/eclipsed.webp
    label: Rubin image taken during an eclipse
  cutout_label: Legacy Survey color image, 27 arcsec wide, north up, east left. The circle marks the star
  crosshair: false
  fov_arcsec: 27
  survey: auto
coords:
  ra_deg: 149.19906
  dec_deg: 3.44946
  epoch_mjd: 61090.22
identifiers:
- LSST diaObject 170028517884952738
summary_rows:
- label: Orbital period
  value: 105.77 minutes
  dim: blind search
- label: Eclipse
  value: total, about 90 seconds
  dim: 6 eclipses in 5 nights
- label: Brightness
  value: g = 23.2 mag
  dim: blue point source
- label: Companion
  value: unknown
  dim: possibly a brown dwarf
viewer_data:
  export_pill: Eclipse, all orbits folded
  plot:
    mode: scatter
    x_label: Minutes from mid-eclipse
    y_label: Relative flux
    series:
    - label: g
      color: '#3f8f5a'
      style: points
      points:
      - - 7.5
        - 0.956
      - - -7.52
        - 1.024
      - - -6.8
        - 1.028
      - - -6.13
        - 0.974
      - - -4.34
        - 0.991
    - label: r
      color: '#c8432b'
      style: points
      points:
      - - -0.37
        - 0.184
      - - 0.3
        - -0.031
      - - -7.42
        - 1.032
      - - -6.75
        - 1.066
      - - -6.08
        - 0.981
      - - -5.4
        - 0.915
      - - -4.73
        - 0.998
      - - -3.82
        - 1.07
      - - -3.15
        - 0.943
      - - -0.14
        - -0.048
    - label: i
      color: '#8a5fb0'
      style: points
      points:
      - - 7.17
        - 1.081
      - - 7.84
        - 1.043
      - - -4.14
        - 0.915
      - - -2.8
        - 1.249
      - - -2.13
        - 1.153
      - - -1.37
        - 0.785
      - - 0.64
        - 0.15
      - - 1.31
        - 0.86
      - - 2.66
        - 0.964
      - - 4.0
        - 1.006
      - - 4.66
        - 1.209
      - - -0.54
        - 0.031
      - - 0.13
        - 0.068
      - - 0.8
        - 0.464
      - - 2.14
        - 1.214
      - - 3.49
        - 0.971
      - - 4.16
        - 1.271
      - - 4.83
        - 1.004
      - - 5.5
        - 0.907
      - - 6.17
        - 1.033
      - - 6.84
        - 1.035
      - - 7.51
        - 0.931
    - label: z
      color: '#7a7a7a'
      style: points
      points:
      - - -0.18
        - -0.088
      - - 0.49
        - 0.076
      - - 1.17
        - 0.662
      - - 1.91
        - 1.115
      - - 3.27
        - 0.992
      - - 3.94
        - 1.108
      - - 4.64
        - 0.83
      - - 5.31
        - 1.287
      - - 6.04
        - 1.251
      - - 6.71
        - 1.037
      - - 7.58
        - 1.08
      - - -6.9
        - 1.085
      - - -5.56
        - 0.978
      - - -4.89
        - 1.559
      - - -4.22
        - 1.209
      - - -3.55
        - 1.492
      - - -2.88
        - 0.939
      - - -2.21
        - 0.834
      - - -1.54
        - 1.073
      - - -0.87
        - 0.435
      - - -0.19
        - -0.237
      - - 0.47
        - 0.253
      - - 1.24
        - 0.762
      - - 1.91
        - 1.222
      - - 2.58
        - 0.823
      - - 3.26
        - 0.84
      - - 3.93
        - 1.204
      - - 4.6
        - 1.034
      - - 5.27
        - 1.599
      - - 5.94
        - 1.082
      - - 6.62
        - 1.296
      - - 7.29
        - 1.211
      - - 7.96
        - 1.088
      - - -7.63
        - 1.301
      - - -6.28
        - 0.963
      - - -5.61
        - 0.869
reproduce:
  command: python3 findings/code/rubin-170028517884952738-eclipsing-wd-hendrik/analyze.py
  files:
  - path: findings/code/rubin-170028517884952738-eclipsing-wd-hendrik/analyze.py
    label: Blind period search and random test (needs numpy)
  - path: findings/code/rubin-170028517884952738-eclipsing-wd-hendrik/photometry.csv
    label: Rubin photometry
  - path: findings/code/rubin-170028517884952738-eclipsing-wd-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Rubin alert and forced photometry from the public ALeRCE API, image cutouts from the public Fink API.
credit:
  observed_by: Vera C. Rubin Observatory
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, in public Rubin alert data
data:
  survey: Rubin LSST alerts
  release: public alerts via ALeRCE and Fink, February 2026
  usage_rules: public alert data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex and arXiv
  - web search
  result: Nothing found. TNS and SIMBAD could not be queried directly.
reported_to: not yet
---

## Plain-language summary
A small blue star goes dark every 106 minutes for about a minute and a half. Something moves in front of it that gives off no light we can measure. The star must be tiny, or it would not vanish so quickly. That fits a white dwarf, the burnt-out core of a star like the Sun. What hides it may be a brown dwarf, an object too light to shine like a star. Only about a dozen such pairs are confirmed.

## Evidence
- **Same period without a hint.** A blind search with all data points, outliers included, finds 105.77 minutes. None of 24 tests with randomly shifted nights comes close.
- **The course is resolved.** Several eclipses were seen in two or three images in a row, taken 40 seconds apart on different detectors. They show the star fading and coming back in steps.
- **Total.** At mid-eclipse the flux is zero within the errors, in r, i and z.

## Measured
From `analyze.py`:
- best period 105.77 minutes, score 47.9 (482 measurements, 214286 trial periods)
- 24 tests with randomly shifted nights: median score 28.5, highest 38.4
- 0 to 35 seconds from mid-eclipse: relative flux 0.02 ± 0.04 (n=9)
- 35 to 65 seconds from mid-eclipse: relative flux 0.34 ± 0.08 (n=3)
- 65 to 95 seconds from mid-eclipse: relative flux 0.82 ± 0.07 (n=5)
- 95 to 300 seconds from mid-eclipse: relative flux 1.06 ± 0.03 (n=28)

## Inferred
- **A white dwarf.** The colors fit a black body of about 8000 to 9300 K, and the short eclipse needs a very small star.
- **The companion.** Depending on the mass of the white dwarf, an eclipse this short gives a radius of roughly 0.03 to 0.13 solar radii. That fits a brown dwarf, but also a star of very low mass or a cool second white dwarf.

## Limits
- There is no spectrum, so the white dwarf is inferred from color and eclipse length only.
- Four single measurements at zero flux do not fit the period. The images 40 seconds before and after them are normal, so they are probably faulty measurements.
- All six eclipses lie within one week. The period is not precise enough to predict eclipses years ahead.
- The light curve rests on Rubin's forced photometry.

## Confidence
Judgment calls, not computed probabilities.
- **An eclipsing binary with this period:** very high.
- **A white dwarf:** high.
- **A brown dwarf as companion:** possible.

## Open questions
- **What is the companion?** Fast photometry over two orbits on a 4 to 8 meter telescope, then a spectrum, would settle it.

## Reproduce
- `python3 findings/code/rubin-170028517884952738-eclipsing-wd-hendrik/analyze.py` prints the numbers above.

## Corrections
- None yet.
