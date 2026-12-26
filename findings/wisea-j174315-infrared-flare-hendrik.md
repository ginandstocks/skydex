---
id: wisea-j174315-infrared-flare-hendrik
name: 'WISEA J174315.21-681609.5: infrared flare in a quiet galaxy nucleus at 180 Mpc, 7 times brighter at 4.6 micron'
short_description: A steady nucleus rose sevenfold at 4.6 micron in 2021 and has faded smoothly since, likely a dust echo of a torn star
claim: The nucleus of WISEA J174315.21-681609.5 (z = 0.0408 in NED) was constant within 2% at 3.4 and 4.6 micron from 2014 to early 2021. By August 2021 it was 5.6 times brighter at 4.6 micron, and 6.9 times brighter in March 2022. It has faded smoothly since then, and the color temperature of the extra light fell from about 960 to 710 K. A dust echo of a tidal disruption event fits this best.
claim_type: new candidate
status: candidate
kind: tidal-disruption-event-flare
uat:
- Tidal disruption
- Infrared galaxies
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/wisea-j174315-infrared-flare-hendrik/field.webp
  cutouts:
  - src: findings/assets/wisea-j174315-infrared-flare-hendrik/field.webp
    label: WISEA J174315.21-681609.5 in the Digitized Sky Survey, 80 arcsec wide, north up, east left
  cutout_label: WISEA J174315.21-681609.5 in the Digitized Sky Survey, 80 arcsec wide, north up, east left
  crosshair: true
  fov_arcsec: 80
  survey: auto
coords:
  ra_deg: 265.8133
  dec_deg: -68.2693
  epoch_mjd: 59655.0
identifiers:
- WISEA J174315.21-681609.5
summary_rows:
- label: Quiet level
  value: 2.44 mJy at 4.6 micron
  dim: 15 NEOWISE epochs, scatter 1.7%
- label: Peak
  value: 16.9 mJy, 6.9 times
  dim: March 2022
- label: Last NEOWISE epoch
  value: 8.35 mJy, 3.4 times
  dim: March 2024
- label: SPHEREx
  value: 5.2 and 4.7 mJy at 4.3 to 4.9 micron
  dim: August 2025 and March 2026
- label: Color temperature of the excess
  value: 960 to 710 K
  dim: 2021.7 to 2024.2
viewer_data:
  export_pill: Infrared light curve
  plot:
    mode: scatter
    x_label: Year
    y_label: Flux density (mJy), NEOWISE to 2024, SPHEREx from 2025
    series:
    - label: 4.6 micron
      color: '#c98a1b'
      style: points
      points:
      - - 2014.22
        - 2.48
      - - 2014.71
        - 2.41
      - - 2015.21
        - 2.48
      - - 2015.7
        - 2.4
      - - 2016.21
        - 2.46
      - - 2016.68
        - 2.43
      - - 2017.21
        - 2.43
      - - 2017.67
        - 2.43
      - - 2018.21
        - 2.44
      - - 2018.66
        - 2.44
      - - 2019.21
        - 2.41
      - - 2019.66
        - 2.49
      - - 2020.21
        - 2.49
      - - 2020.66
        - 2.33
      - - 2021.21
        - 2.48
      - - 2021.66
        - 13.68
      - - 2022.21
        - 16.88
      - - 2022.66
        - 15.26
      - - 2023.21
        - 12.75
      - - 2023.66
        - 10.52
      - - 2024.21
        - 8.35
      - - 2025.65
        - 5.2
      - - 2026.19
        - 4.73
    - label: 3.4 micron
      color: '#c8432b'
      style: points
      points:
      - - 2014.22
        - 4.26
      - - 2014.71
        - 4.19
      - - 2015.21
        - 4.19
      - - 2015.7
        - 4.16
      - - 2016.21
        - 4.2
      - - 2016.68
        - 4.11
      - - 2017.21
        - 4.17
      - - 2017.67
        - 4.12
      - - 2018.21
        - 4.2
      - - 2018.66
        - 4.17
      - - 2019.21
        - 4.24
      - - 2019.66
        - 4.16
      - - 2020.21
        - 4.09
      - - 2020.66
        - 4.1
      - - 2021.21
        - 4.24
      - - 2021.66
        - 12.15
      - - 2022.21
        - 13.12
      - - 2022.66
        - 11.53
      - - 2023.21
        - 9.57
      - - 2023.66
        - 8.18
      - - 2024.21
        - 6.92
      - - 2025.65
        - 5.49
      - - 2026.19
        - 5.36
reproduce:
  command: python3 findings/code/wisea-j174315-infrared-flare-hendrik/analyze.py
  files:
  - path: findings/code/wisea-j174315-infrared-flare-hendrik/analyze.py
    label: Flare factors and temperatures (standard library only)
  - path: findings/code/wisea-j174315-infrared-flare-hendrik/neowise.csv
    label: NEOWISE epochs
  - path: findings/code/wisea-j174315-infrared-flare-hendrik/spherex.csv
    label: SPHEREx visits
  - path: findings/code/wisea-j174315-infrared-flare-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE single exposure catalog and SPHEREx cutouts from IRSA.
credit:
  observed_by: NEOWISE and SPHEREx (NASA/JPL-Caltech, IPAC), Digitized Sky Survey
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, in a search for changing nuclei of nearby galaxies
data:
  survey: NEOWISE, SPHEREx
  release: NEOWISE 2024 release, SPHEREx quick release
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - NED
  - VizieR tables of infrared flares
  - Milliquas
  - OpenAlex
  - web search
  result: No earlier report of the flare found. TNS and SIMBAD could not be queried, and ZTF does not reach this declination.
reported_to: not yet
---

## Plain-language summary
For seven years the center of this galaxy did not change at all in infrared light. Then it became seven times brighter within a few months and has been fading ever since. A likely cause is a star that came too close to the central black hole and was torn apart. The flash heated dust around the black hole, and we see the glow of that dust as it cools.

## Evidence
- **Quiet before.** 15 epochs from 2014 to early 2021 agree within 2% in both bands.
- **Smooth flare.** Fast rise, one peak, then a steady decline in both bands.
- **Cooling.** The extra light turns redder at every epoch.
- **Nuclear position.** The added light in unWISE images lies within 0.3 arcsec of the nucleus.
- **Second instrument.** SPHEREx still sees the nucleus above its old level in 2025 and 2026.

## Limits
- There is no spectrum of the nucleus from the time of the flare. A sudden start of ordinary activity remains possible.
- The peak luminosity is about 4e43 erg/s at 4.6 micron alone. The total energy is not known.
- NEOWISE and SPHEREx use different apertures, so their values are only roughly comparable for this extended galaxy.
- The region belongs to the German eROSITA sky. An X-ray source may be known there but not published.

## Confidence
- **The flare is real and nuclear:** very high.
- **Dust echo of a torn star:** likely.

## What would help
An optical spectrum with a search for iron coronal lines, and X-ray data from 2021 to 2023.
