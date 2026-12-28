---
id: ninety-second-xray-flash-november-2013-hendrik
name: X-ray flash of 90 seconds next to NGC 266 on 18 November 2013
short_description: Nine photons within 94 seconds in a 24-hour Chandra observation, none before or after
claim: In Chandra observation 16013 nine X-ray photons arrived from 12.5530 +32.2827 within 94 seconds on 18 November 2013 around 12:00 UTC. In the rest of the 85,000 second observation, and in 42,000 seconds two days earlier, there is no photon within 3 arcsec of the position. A very faint object with the colors of a galaxy lies about 0.9 arcsec away. The event looks like a fast X-ray transient from outside the Milky Way, as expected from a neutron star merger or a collapsing massive star. The origin is not proven.
claim_type: archival candidate
status: candidate
kind: transient-candidate
uat:
- X-ray transient sources
- High energy astrophysics
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/ninety-second-xray-flash-november-2013-hendrik/flash.webp
  cutouts:
  - src: findings/assets/ninety-second-xray-flash-november-2013-hendrik/flash.webp
    label: X-rays during the flash, Chandra, 40 arcsec wide
  - src: findings/assets/ninety-second-xray-flash-november-2013-hendrik/optical.webp
    label: Visible light, Pan-STARRS, smoothed, 25 arcsec wide
  - src: findings/assets/ninety-second-xray-flash-november-2013-hendrik/field.webp
    label: Pan-STARRS, smoothed, 2 arcmin wide, north up
  cutout_label: X-rays during the flash, Chandra
  crosshair: false
  survey: auto
coords:
  ra_deg: 12.553
  dec_deg: 32.2827
  epoch_mjd: 56614.5
identifiers:
- 2CXO J005012.6+321658
- Chandra ObsID 16013
summary_rows:
- label: Position
  value: 12.5530 +32.2827
  dim: about 0.5 arcsec
- label: Start
  value: 18 November 2013, about 12:00 UTC
  dim: ''
- label: Photons
  value: 9 within 94 s, 0.3 to 8 keV
  dim: no other photon in 85,000 s
- label: Two days earlier
  value: 0 photons in 42,000 s
  dim: ObsID 16301
- label: Median energy
  value: about 1.5 keV
  dim: ''
- label: Visible light
  value: faint object 0.9 arcsec away
  dim: r about 22.6, colors of a galaxy
viewer_data:
  export_pill: Chandra
  plot:
    mode: scatter
    x_label: Seconds since the first photon
    y_label: Photons counted
    series:
    - label: Photons within 3 arcsec
      color: '#d9a441'
      style: line
      points:
      - - 0
        - 0
      - - 0.0
        - 1
      - - 3.1
        - 2
      - - 6.3
        - 3
      - - 25.1
        - 4
      - - 31.4
        - 5
      - - 62.8
        - 6
      - - 72.2
        - 7
      - - 87.9
        - 8
      - - 94.2
        - 9
reproduce:
  command: python3 findings/code/ninety-second-xray-flash-november-2013-hendrik/analyze.py
  files:
  - path: findings/code/ninety-second-xray-flash-november-2013-hendrik/analyze.py
    label: Numbers used in the entry
  - path: findings/code/ninety-second-xray-flash-november-2013-hendrik/events.csv
    label: Photon list within 30 arcsec
  - path: findings/code/ninety-second-xray-flash-november-2013-hendrik/observations.csv
    label: Start and exposure of both observations
  - path: findings/code/ninety-second-xray-flash-november-2013-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Chandra level 2 event lists of ObsID 16013 and 16301, Pan-STARRS images.
credit:
  observed_by: NASA Chandra X-ray Observatory, Pan-STARRS
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching Chandra event lists for photons that arrive close together in time
data:
  survey: Chandra
  release: ObsID 16013, public level 2 events
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position
  - Chandra fast transient lists arXiv 2201.07773 and 2304.13795
  - STATiX variable source catalogue, Zenodo 23879451
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex
  result: The source is listed in the Chandra Source Catalog as 2CXO J005012.6+321658. We found no description of the flash. No matching Fermi gamma-ray burst. SIMBAD and the Transient Name Server could not be queried.
reported_to: not yet
---

## Plain-language summary
The Chandra X-ray telescope looked at the galaxy NGC 266 for a whole day in 2013. After 15 hours, a dark spot next to that galaxy sent X-rays for a minute and a half and then went dark again. Short flashes like this are probably made when two neutron stars merge or when a massive star collapses.

## Evidence
- **All photons at once.** Every photon seen at this spot in 24 hours falls into the same 94 seconds.
- **Not a detector fault.** The photons hit different pixels and follow the slow swaying motion of the telescope.
- **Dark two days earlier.** Another observation of 42,000 seconds shows nothing there.
- **No bright star.** The nearest objects in visible light are very faint. The one at 0.9 arcsec has g 23.8, r 22.6 and z 22.2, which fits a galaxy and not a red dwarf.

Output of the script:
- Observation 16013 from 2013-11-17T21:11:11, 84947 s: 9 photons within 3 arcsec, 2.1 expected from the background
- All 9 photons arrive within 94 s, starting 53391 s after the start of the observation; expected background in that time 0.0023
- Chance probability for one such window at this position: 10^-29
- Median photon energy 1457 eV, range 824 to 3829 eV, 9 different detector pixels
- Observation 16301 from 2013-11-15T13:03:02, 41535 s: 0 photons within 3 arcsec, 1.0 expected from the background

## Limits
- Nine photons are too few for a spectrum or a detailed light curve.
- The link to the faint galaxy is not certain. NED gives z = 0.54 +- 0.12 for the source, probably a photometric estimate. A second faint object lies 2.2 arcsec away.
- The chance probability is for this position only. The search covered about 18,000 observations with many positions and time windows each. The flash stays significant after allowing for that.
- A flare from a very faint and distant star in the Milky Way is unlikely but not excluded.

## Confidence
- **The flash is real:** very high.
- **Origin outside the Milky Way:** likely.
- **Link to the galaxy next to it:** possible.

## What would help now
A deep image and a spectrum of the two faint objects would show whether one of them is the host galaxy and how far away it is.
