---
id: x-ray-bursts-j1816-2510-may-2026-hendrik
name: Neutron star candidate with nearly regular X-ray bursts, 4XMM J181622.9-251032
short_description: Three bursts 7.9 and 8.0 hours apart in a NuSTAR observation of May 2026
claim: The unclassified X-ray source 4XMM J181622.9-251032 at 274.0958 -25.1757 shows three X-ray bursts in NuSTAR observation 41102016002 of 2 and 3 May 2026. They are 7.88 and 7.98 hours apart and last about 20 to 40 seconds each. Both NuSTAR modules see every burst, and the rest of the field stays quiet. The shape and the spacing fit thermonuclear bursts on a neutron star that takes in gas from a companion.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- X-ray bursts
- X-ray bursters
- Low-mass x-ray binary stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/x-ray-bursts-j1816-2510-may-2026-hendrik/bursts.webp
  cutouts:
  - src: findings/assets/x-ray-bursts-j1816-2510-may-2026-hendrik/bursts.webp
    label: NuSTAR light curve and the three bursts
  - src: findings/assets/x-ray-bursts-j1816-2510-may-2026-hendrik/optical.webp
    label: Visible light, Pan-STARRS, 60 arcsec wide, circle marks the X-ray source
  cutout_label: NuSTAR May 2026
  crosshair: false
  survey: auto
coords:
  ra_deg: 274.0958
  dec_deg: -25.1757
  epoch_mjd: 61162.9
identifiers:
- 4XMM J181622.9-251032
- 2CXO J181623.0-251033
- NuSTAR ObsID 41102016002
summary_rows:
- label: Position
  value: 274.0958 -25.1757
  dim: from 4XMM, good to about 1 arcsec
- label: Bursts
  value: 3 in 18 hours
  dim: spacing 7.88 and 7.98 hours
- label: Photons in the bursts
  value: 122, with 7 expected
  dim: both modules, first 26 seconds of each burst
- label: X-ray flux
  value: about 1.6e-12 erg/cm2/s
  dim: 0.2 to 12 keV, from 4XMM
- label: Distance
  value: not known
  dim: ''
viewer_data:
  export_pill: NuSTAR
  plot:
    mode: scatter
    x_label: Seconds from burst start
    y_label: Photons per 5 seconds
    series:
    - label: Burst 1
      color: '#d9a441'
      style: line
      points:
      - - -37.5
        - 0
      - - -32.5
        - 0
      - - -27.5
        - 1
      - - -22.5
        - 0
      - - -17.5
        - 0
      - - -12.5
        - 0
      - - -7.5
        - 0
      - - -2.5
        - 1
      - - 2.5
        - 8
      - - 7.5
        - 6
      - - 12.5
        - 7
      - - 17.5
        - 0
      - - 22.5
        - 7
      - - 27.5
        - 2
      - - 32.5
        - 1
      - - 37.5
        - 1
      - - 42.5
        - 3
      - - 47.5
        - 1
      - - 52.5
        - 0
      - - 57.5
        - 3
      - - 62.5
        - 0
      - - 67.5
        - 1
      - - 72.5
        - 0
      - - 77.5
        - 0
      - - 82.5
        - 0
      - - 87.5
        - 0
    - label: Burst 2
      color: '#e8e6e1'
      style: line
      points:
      - - -37.5
        - 1
      - - -32.5
        - 0
      - - -27.5
        - 0
      - - -22.5
        - 0
      - - -17.5
        - 0
      - - -12.5
        - 0
      - - -7.5
        - 0
      - - -2.5
        - 3
      - - 2.5
        - 17
      - - 7.5
        - 11
      - - 12.5
        - 12
      - - 17.5
        - 5
      - - 22.5
        - 5
      - - 27.5
        - 1
      - - 32.5
        - 2
      - - 37.5
        - 2
      - - 42.5
        - 6
      - - 47.5
        - 1
      - - 52.5
        - 0
      - - 57.5
        - 1
      - - 62.5
        - 1
      - - 67.5
        - 0
      - - 72.5
        - 1
      - - 77.5
        - 0
      - - 82.5
        - 1
      - - 87.5
        - 0
    - label: Burst 3
      color: '#b5533c'
      style: line
      points:
      - - -37.5
        - 0
      - - -32.5
        - 1
      - - -27.5
        - 1
      - - -22.5
        - 2
      - - -17.5
        - 0
      - - -12.5
        - 0
      - - -7.5
        - 1
      - - -2.5
        - 2
      - - 2.5
        - 10
      - - 7.5
        - 15
      - - 12.5
        - 10
      - - 17.5
        - 5
      - - 22.5
        - 2
      - - 27.5
        - 2
      - - 32.5
        - 0
      - - 37.5
        - 0
      - - 42.5
        - 1
      - - 47.5
        - 1
      - - 52.5
        - 0
      - - 57.5
        - 2
      - - 62.5
        - 0
      - - 67.5
        - 1
      - - 72.5
        - 1
      - - 77.5
        - 1
      - - 82.5
        - 2
      - - 87.5
        - 0
reproduce:
  command: python3 findings/code/x-ray-bursts-j1816-2510-may-2026-hendrik/analyze.py
  files:
  - path: findings/code/x-ray-bursts-j1816-2510-may-2026-hendrik/analyze.py
    label: Burst search
  - path: findings/code/x-ray-bursts-j1816-2510-may-2026-hendrik/source_fpma.txt
    label: Photons of the source, FPMA
  - path: findings/code/x-ray-bursts-j1816-2510-may-2026-hendrik/source_fpmb.txt
    label: Photons of the source, FPMB
  - path: findings/code/x-ray-bursts-j1816-2510-may-2026-hendrik/field_fpma.txt
    label: Photons from the rest of the field, FPMA
  - path: findings/code/x-ray-bursts-j1816-2510-may-2026-hendrik/field_fpmb.txt
    label: Photons from the rest of the field, FPMB
  - path: findings/code/x-ray-bursts-j1816-2510-may-2026-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NuSTAR cleaned event lists of ObsID 41102016002, 4XMM and Chandra source catalogs, Pan-STARRS image.
credit:
  observed_by: NASA NuSTAR, ESA XMM-Newton, NASA Chandra, Pan-STARRS
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching public NuSTAR observations for bursts of sources that are in the field by chance
data:
  survey: NuSTAR
  release: ObsID 41102016002, public event lists
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main, by position and name
  - arXiv
  - OpenAlex
  - Zenodo
  - VizieR tables at the position
  - Web search
  result: The source is in the 4XMM and Chandra catalogs. We found no report of bursts and no classification. SIMBAD could not be reached and the Astronomer's Telegram archive could not be searched.
reported_to: not yet
---

## Plain-language summary
A neutron star can pull gas from a companion star. The gas piles up on its surface until it explodes in a flash that lasts less than a minute. Then the cycle starts again. This source did that three times in one observation, with almost the same pause each time. Most neutron stars of this kind burst irregularly. Only a few keep a steady rhythm.

## Evidence
- **All three bursts are clear.** The strongest random cluster of photons in the rest of the observation is far weaker.
- **Both modules agree.** The two NuSTAR telescopes see about the same number of photons in every burst.
- **It is this source.** The photons come from a point at the position of the X-ray source. The rest of the field does not brighten.
- **The shape fits.** The bursts rise within seconds and fade more slowly.

Output of the script:
- Photons in the strongest 20 second windows: 46 40 22 7 (the fourth is the noise level)
- Burst starts in seconds: 7684 36069 64795 - spacing in hours: 7.88 7.98
- Burst 1, first 26 seconds: FPMA 11, FPMB 18 photons
- Burst 2, first 26 seconds: FPMA 25, FPMB 26 photons
- Burst 3, first 26 seconds: FPMA 23, FPMB 19 photons
- Source: 122 photons in all three bursts, 7 expected from the quiet time before
- Rest of the field: 88 photons in all three bursts, 79 expected from the quiet time before

## Limits
- Three bursts are few. The even spacing is a strong hint, not proof of a steady rhythm.
- NuSTAR has gaps because the Earth blocks the view. More bursts could hide there, and the true spacing could be one half or one third of what we see.
- There are too few photons to prove from the spectrum that the source cools during a burst. That would settle the thermonuclear origin.
- The distance and the companion star are unknown.
- NuSTAR was pointed at a background field near V4641 Sgr, so the source is off center.

## Confidence
- **The bursts are real:** very high.
- **Thermonuclear bursts on a neutron star:** very likely.
- **Regular rhythm:** possible.
- **Not reported before:** likely, with the gaps named above.

## What would help now
A longer X-ray observation without gaps would show whether the rhythm is steady. Bright bursts would also give a first distance.
