---
id: two-stars-massive-white-dwarf-companions-hendrik
name: Two stars orbiting a massive white dwarf within a day
short_description: Two dwarf stars circle an almost unseen companion in 18.6 and 9.8 hours, most likely massive white dwarfs
claim: Two dwarf stars in DESI DR1 move around a companion that is dark or faint in visible light. J0833+0017 has a period of 18.64 hours and a velocity half range of 150 km/s, so its companion has at least 0.96 solar masses. J2230+3013 has 9.79 hours and 184 km/s, companion at least 0.79 solar masses. Strong ultraviolet light, no second set of lines and light curves with the same periods point to massive white dwarfs.
claim_type: new discovery
status: candidate
kind: white-dwarf-candidate
uat:
- White dwarf stars
- Close binary stars
- Radial velocity
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/two-stars-massive-white-dwarf-companions-hendrik/j0833.webp
  cutouts:
  - src: findings/assets/two-stars-massive-white-dwarf-companions-hendrik/j0833.webp
    label: J0833+0017 at the centre, optical colour image, north up
  - src: findings/assets/two-stars-massive-white-dwarf-companions-hendrik/j2230.webp
    label: J2230+3013 at the centre, optical colour image, north up
  cutout_label: J0833+0017 at the centre, optical colour image, north up
  crosshair: false
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 128.41944
  dec_deg: 0.2926
  epoch_mjd: null
identifiers:
- Gaia DR3 3076790673933684608
- Gaia DR3 1900525884638089984
summary_rows:
- label: J0833+0017
  value: 18.64 hours, 150.1 ± 1.0 km/s
  dim: G 16.46, about 1300 pc, 9 exposures
- label: its companion
  value: at least 0.96 solar masses
  dim: for a visible star of 0.85 solar masses
- label: J2230+3013
  value: 9.79 hours, 183.6 ± 1.0 km/s
  dim: G 17.13, 515 pc, 14 exposures
- label: its companion
  value: at least 0.79 solar masses
  dim: for a visible star of 0.58 solar masses
- label: ultraviolet
  value: FUV 19.8 and 18.4
  dim: GALEX, far too bright for the visible stars
viewer_data:
  export_pill: Two orbits from DESI exposures
  plot:
    mode: phase
    x_label: Orbital phase (two cycles shown)
    y_label: Velocity (km/s)
    x_min: 0
    x_max: 2
    series:
    - label: J0833+0017, 18.64 h
      color: '#c8432b'
      style: points
      points:
      - - 0.201
        - 145.6
        - 2.1
      - - 0.209
        - 143.6
        - 2.0
      - - 0.447
        - 49.2
        - 2.0
      - - 0.596
        - -86.7
        - 2.0
      - - 0.64
        - -114.9
        - 2.1
      - - 0.831
        - -129.2
        - 2.0
      - - 0.844
        - -124.5
        - 2.0
      - - 0.94
        - -55.5
        - 2.1
      - - 0.947
        - -51.4
        - 2.1
      - - 1.201
        - 145.6
        - 2.1
      - - 1.209
        - 143.6
        - 2.0
      - - 1.447
        - 49.2
        - 2.0
      - - 1.596
        - -86.7
        - 2.0
      - - 1.64
        - -114.9
        - 2.1
      - - 1.831
        - -129.2
        - 2.0
      - - 1.844
        - -124.5
        - 2.0
      - - 1.94
        - -55.5
        - 2.1
      - - 1.947
        - -51.4
        - 2.1
    - label: J2230+3013, 9.79 h
      color: '#7a5fc0'
      style: points
      points:
      - - 0.002
        - 9.1
        - 4.0
      - - 0.041
        - 46.9
        - 2.2
      - - 0.055
        - 55.9
        - 4.0
      - - 0.108
        - 117.3
        - 4.1
      - - 0.213
        - 177.3
        - 2.2
      - - 0.367
        - 134.2
        - 2.2
      - - 0.461
        - 47.1
        - 2.3
      - - 0.519
        - -19.2
        - 2.2
      - - 0.702
        - -180.3
        - 2.4
      - - 0.744
        - -185.5
        - 2.2
      - - 0.798
        - -171.1
        - 2.3
      - - 0.941
        - -70.5
        - 2.2
      - - 0.952
        - -53.3
        - 2.2
      - - 0.994
        - -3.9
        - 2.3
      - - 1.002
        - 9.1
        - 4.0
      - - 1.041
        - 46.9
        - 2.2
      - - 1.055
        - 55.9
        - 4.0
      - - 1.108
        - 117.3
        - 4.1
      - - 1.213
        - 177.3
        - 2.2
      - - 1.367
        - 134.2
        - 2.2
      - - 1.461
        - 47.1
        - 2.3
      - - 1.519
        - -19.2
        - 2.2
      - - 1.702
        - -180.3
        - 2.4
      - - 1.744
        - -185.5
        - 2.2
      - - 1.798
        - -171.1
        - 2.3
      - - 1.941
        - -70.5
        - 2.2
      - - 1.952
        - -53.3
        - 2.2
      - - 1.994
        - -3.9
        - 2.3
reproduce:
  command: python3 findings/code/two-stars-massive-white-dwarf-companions-hendrik/analyze.py
  files:
  - path: findings/code/two-stars-massive-white-dwarf-companions-hendrik/analyze.py
    label: Orbit fit and minimum companion mass (needs numpy)
  - path: findings/code/two-stars-massive-white-dwarf-companions-hendrik/velocities.csv
    label: Velocities of the single exposures
  - path: findings/code/two-stars-massive-white-dwarf-companions-hendrik/catalog.csv
    label: Machine-readable list of both stars
  - path: findings/code/two-stars-massive-white-dwarf-companions-hendrik/pipeline/desi_exposures.py
    label: Reads single exposures from the public DESI files
  - path: findings/code/two-stars-massive-white-dwarf-companions-hendrik/pipeline/velocities.py
    label: Measures the velocities
  - path: findings/code/two-stars-massive-white-dwarf-companions-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: DESI DR1 single-exposure spectra, TESS sector 88, ZTF, GALEX.
credit:
  observed_by: DESI, TESS, ZTF, GALEX and Gaia teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: DESI; TESS; ZTF; GALEX; Gaia
  release: DESI DR1; TESS sector 88; ZTF public light curves; Gaia DR3
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main and pull requests, by position
  - Gaia DR4 binary lists
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex by Gaia number
  - Rebassa-Mansergas 2013
  - Chen 2020
  result: No orbit found for either star. J0833+0017 is listed as variable (RS) without a period. J2230+3013 is a known candidate for a white dwarf plus red dwarf pair and a known variable with this period. New are both orbits and the companion masses. SIMBAD could not be reached.
reported_to: not yet
---

## Plain-language summary
Each of these two stars is pulled around by something that hardly shows in visible light. Their speed tells how heavy it must be at least. A white dwarf, the burnt-out core of an earlier star, fits best. The one next to J0833+0017 has at least about one solar mass, while most white dwarfs have only about 0.6. Heavy pairs like this are rare and are discussed as possible origins of supernovae.

## Evidence
- **Measured twice.** Two separate analyses of the DESI exposures give the same orbits. All camera arms agree.
- **Same rhythm in the light.** TESS shows 0.7753 ± 0.0003 days for J0833+0017. ZTF, Gaia and TESS show the orbital period of J2230+3013.
- **Hot companion.** Both are far too bright in the ultraviolet for the visible star alone.
- **No second star.** J0833+0017 shows no second set of lines. A normal star of one solar mass would outshine it.

## Measured
| Star | Period (h) | Half range (km/s) | Mass function | Companion at least |
|---|---|---|---|---|
| J0833+0017 | 18.64 | 150.1 ± 1.0 | 0.272 | 0.96 solar masses |
| J2230+3013 | 9.79 | 183.6 ± 1.0 | 0.262 | 0.79 solar masses |

## Inferred
- **Massive white dwarfs.** The broad hydrogen lines of the white dwarf in J2230+3013 show up in the blue spectrum. In J0833+0017 it is seen only through its ultraviolet light.

## Limits
- The nights are few: 6 for J0833+0017 (one of them from SDSS-V, not in the table) and 7 for J2230+3013.
- The inclinations are unknown, so the masses are lower limits.
- The ultraviolet light alone would favour a somewhat lower white dwarf mass in both.

## Confidence
Judgment calls, not computed probabilities.
- **The orbits are real:** very high.
- **The companions are white dwarfs:** high.
- **The one in J0833+0017 is heavier than 0.9 solar masses:** high.

## Open questions
- **An ultraviolet spectrum** would show the white dwarf in J0833+0017 directly.
- **A precise light curve** could give the inclination.

## Reproduce
- `python3 findings/code/two-stars-massive-white-dwarf-companions-hendrik/analyze.py` prints both orbits and the minimum masses.

## Corrections
- None yet.
