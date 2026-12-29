---
id: new-soft-x-ray-source-beside-galaxy-2024-hendrik
name: New soft X-ray source beside a galaxy in May 2024
short_description: Bright in XMM-Newton in 2024, absent in 2022, 3 arcsec from a galaxy
claim: A bright, very soft X-ray source was present at RA 168.5903, Dec +48.1390 on 31 May 2024. XMM-Newton had seen nothing there in April 2022. The source lies about 3 arcseconds from the centre of a galaxy, where the Legacy Survey shows no object. A black hole outside a galaxy centre is possible. A faint background galaxy or active nucleus is not ruled out. We found no earlier report.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- X-ray transient sources
- Tidal disruption
- Intermediate-mass black holes
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: findings/assets/new-soft-x-ray-source-beside-galaxy-2024-hendrik/xray.webp
  cutouts:
  - src: findings/assets/new-soft-x-ray-source-beside-galaxy-2024-hendrik/xray.webp
    label: Soft X-rays in April 2022 and May 2024, 140 arcsec wide
  - src: findings/assets/new-soft-x-ray-source-beside-galaxy-2024-hendrik/optical.webp
    label: Position in the Legacy Survey, 30 arcsec wide
  cutout_label: XMM-Newton
  crosshair: false
  survey: auto
coords:
  ra_deg: 168.5903
  dec_deg: 48.139
  epoch_mjd: 60461.0
identifiers:
- XMM-Newton 0931440101
summary_rows:
- label: April 2022
  value: -2 photons
  dim: PN camera, 0.2 to 1 keV, background removed
- label: May 2024
  value: 752 photons
  dim: PN camera, 0.2 to 1 keV, background removed
- label: Nearest galaxy
  value: WISEA J111421.38+480821.2
  dim: 3.2 arcsec away
- label: Estimated redshift
  value: 0.39 +- 0.03
  dim: of that galaxy, from its colours
viewer_data:
  export_pill: XMM-Newton
  plot:
    mode: scatter
    x_label: Year
    y_label: Soft photons per 1000 s
    series:
    - label: PN camera
      color: '#d98a3d'
      points:
      - - 2022.31
        - -0.07
      - - 2024.41
        - 10.65
reproduce:
  command: python3 findings/code/new-soft-x-ray-source-beside-galaxy-2024-hendrik/analyze.py
  files:
  - path: findings/code/new-soft-x-ray-source-beside-galaxy-2024-hendrik/analyze.py
    label: Comparison of 2022 and 2024
  - path: findings/code/new-soft-x-ray-source-beside-galaxy-2024-hendrik/counts.csv
    label: Photon counts per camera
  - path: findings/code/new-soft-x-ray-source-beside-galaxy-2024-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: Public XMM-Newton event lists 0884070201 and 0931440101.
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
  - Skydex main and pull requests, by position
  - OpenAlex full text, by names
  - Target lists of Swift, XMM-Newton, Chandra and NuSTAR
  result: No report found. SIMBAD and the Transient Name Server could not be checked.
reported_to: not yet
---

## Plain-language summary
In May 2024 the X-ray telescope XMM-Newton saw a bright source at a place that had been empty two years earlier. Its X-rays are as soft as those of hot gas falling into a black hole. The source does not sit in the centre of the neighbouring galaxy but clearly beside it. If it belongs to that galaxy, it could be a black hole far from the centre. Such cases are very rare.

## Evidence
- **New source.** Two cameras saw it in 2024. Neither saw it in 2022, although both covered the place.
- **Very soft.** Most of its photons have less than 1 keV.
- **Beside the galaxy.** The position was checked against twelve Gaia objects in the same image and is good to about 0.5 arcsec.
- **No visible counterpart.** The Legacy Survey shows nothing at the position.

Output of the script:
- PN: 752 soft photons in 2024; 2022 -2 +- 6, 339 expected, at least 20 times fainter
- M2: 147 soft photons in 2024; 2022 2 +- 3, 71 expected, at least 7 times fainter

## Limits
- The source is far from the centre of the X-ray image, where position errors of up to 1 arcsec are possible.
- There is no proof that the source belongs to the galaxy.
- A background galaxy too faint for the Legacy Survey could be the true origin.
- Only one observation shows the source. The survey images were taken before it appeared.

## Confidence
- **The source is real and new since 2022:** very high.
- **It is not in the centre of the galaxy:** high.
- **It is a black hole outside a galaxy centre:** possible.

## What would help now
A Chandra observation would give an exact position. Deep images could reveal a faint object at the place.
