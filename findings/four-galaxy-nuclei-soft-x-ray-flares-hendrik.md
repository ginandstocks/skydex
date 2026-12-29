---
id: four-galaxy-nuclei-soft-x-ray-flares-hendrik
name: Four galaxy nuclei that were bright in soft X-rays only once
short_description: Very soft XMM-Newton sources in galaxy centres, gone in other years
claim: Four unremarkable galaxies had a bright, very soft X-ray source in their nucleus at one time between 2000 and 2018. XMM-Newton observations from other years show almost nothing there. Stars torn apart by black holes could explain this, but strongly variable active nuclei are not ruled out. The sources are listed in the XMM-Newton catalogue. We found no report of their disappearance.
claim_type: archival candidate
status: candidate
kind: other-candidate
batch_count: 4
uat:
- X-ray transient sources
- Tidal disruption
- Supermassive black holes
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/four-galaxy-nuclei-soft-x-ray-flares-hendrik/xray.webp
  cutouts:
  - src: findings/assets/four-galaxy-nuclei-soft-x-ray-flares-hendrik/xray.webp
    label: Soft X-rays, bright observation above and other year below, 2 arcmin wide
  - src: findings/assets/four-galaxy-nuclei-soft-x-ray-flares-hendrik/galaxies.webp
    label: J2202-0958, J1210+3931, J1510+0600, J0922+5046 in visible light, 40 arcsec wide
  cutout_label: XMM-Newton
  crosshair: false
  survey: auto
coords:
  ra_deg: 330.6561
  dec_deg: -9.9679
  epoch_mjd: 56057.0
identifiers:
- J2202-0958
- J1210+3931
- J1510+0600
- J0922+5046
summary_rows:
- label: J2202-0958
  value: '2012-05-10: 835 photons, 2013-11-15: 12'
  dim: 330.6561 -9.9679, 0.2 to 1 keV
- label: J1210+3931
  value: '2000-12-22: 534 photons, 2022-06-22: 10'
  dim: 182.6457 +39.5233, 0.2 to 1 keV
- label: J1510+0600
  value: '2015-02-08: 108 photons, 2025-02-09: 10'
  dim: 227.6106 +6.0065, 0.2 to 1 keV
- label: J0922+5046
  value: '2018-11-15: 330 photons, 2004-11-09: -10'
  dim: 140.5501 +50.7794, 0.2 to 1 keV
viewer_data:
  export_pill: XMM-Newton
  plot:
    mode: scatter
    x_label: Year
    y_label: Soft photons per 1000 s
    series:
    - label: J2202-0958
      color: '#d98a3d'
      points:
      - - 2012.33
        - 66.25
      - - 2013.83
        - 0.76
    - label: J1210+3931
      color: '#e8d5a8'
      points:
      - - 2000.92
        - 9.37
      - - 2022.42
        - 0.32
    - label: J1510+0600
      color: '#c95f4a'
      points:
      - - 2015.08
        - 3.63
      - - 2025.08
        - 0.08
    - label: J0922+5046
      color: '#8fae7c'
      points:
      - - 2018.83
        - 9.08
      - - 2004.83
        - -0.23
reproduce:
  command: python3 findings/code/four-galaxy-nuclei-soft-x-ray-flares-hendrik/analyze.py
  files:
  - path: findings/code/four-galaxy-nuclei-soft-x-ray-flares-hendrik/analyze.py
    label: Comparison of both observations
  - path: findings/code/four-galaxy-nuclei-soft-x-ray-flares-hendrik/counts.csv
    label: Photon counts per camera
  - path: findings/code/four-galaxy-nuclei-soft-x-ray-flares-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: 'Public XMM-Newton event lists: 0677182101 and 0720252101, 0112830201 and 0911791601, 0744410901 and 0940510101, 0821400201 and 0201440101.'
credit:
  observed_by: XMM-Newton (ESA)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: XMM-Newton
  release: pipeline event lists from the XMM-Newton Science Archive
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main and pull requests, by position and name
  - OpenAlex full text, by catalogue names
  - 4XMM-DR13 (sources listed)
  - Target lists of Swift, XMM-Newton, Chandra and NuSTAR
  result: The X-ray sources are catalogued. No report of the fading found. SIMBAD and the Transient Name Server could not be checked.
reported_to: not yet
---

## Plain-language summary
When a black hole tears a star apart, the hot gas shines in soft X-rays for months. We looked through old XMM-Newton images for such events. In four ordinary galaxies the centre was bright at one time and almost dark in another year. We found no earlier report of this.

## Evidence
- **Large change.** The soft X-ray rate differs by a large factor in all four galaxies.
- **Very soft.** Nearly all photons have less than 1 keV, as expected for hot gas falling into a black hole.
- **In the centre.** Each source lies within one arcsecond of the nucleus.
- **Fair comparison.** We used only cameras that covered the source in both observations.

Output of the script:
- J2202-0958: 835 soft and -1 hard photons when bright; later or earlier 12 +- 7, 984 expected, at least 29 times fainter
- J1210+3931: 534 soft and -31 hard photons when bright; later or earlier 10 +- 10, 305 expected, at least 8 times fainter
- J1510+0600: 108 soft and 3 hard photons when bright; later or earlier 10 +- 14, 435 expected, at least 8 times fainter
- J0922+5046: 330 soft and 9 hard photons when bright; later or earlier -10 +- 11, 403 expected, at least 13 times fainter

## Limits
- There is no spectrum in visible light from the bright time.
- The bright phase was seen at only one time each. When it began and how long it lasted is unknown.
- The numbers are raw photon counts. The position on the detector differs between observations and is not corrected.
- J0922+5046 has only a comparison from before the bright observation, so its fading was not seen.
- J1510+0600 hosted the type Ia supernova SN 2022isb. That was seven years after the X-ray observation, so it is unrelated.

## Confidence
- **The brightness change is real:** very high for all four.
- **Stars torn apart by black holes:** possible.
- **Not reported before:** likely, with the gaps named above.

## What would help now
Spectra of the four nuclei would show whether any of them is an ordinary active black hole. Old images in visible light could narrow down when each flare began.
