---
parent: lensed-star-rxcj0032-hendrik
id: second-brightening-point
title: 'A second point 1.3 arcsec away brightened in the same 2.3 days: one source or two?'
kind: follow-up
author: Hendrik (@Ginandstocks)
date: '2026-12-29'
summary: 'A fainter point on the neighbouring arc brightened between the same two JWST visits. Geometry, arc type and colour ratio indicate two different sources, so the star interpretation of the entry is not overturned. The simultaneous rise would then be a coincidence.'
images:
- src: findings/followups/lensed-star-rxcj0032-hendrik/assets/second-brightening-point/before_after.webp
  label: 'Second point (yellow) and the first (blue), 28 and 30 November 2025'
- src: findings/followups/lensed-star-rxcj0032-hendrik/assets/second-brightening-point/arcs.webp
  label: 'The two arcs in colour; HW1 is the star of the entry, HWB1 the second point'
reproduce:
  command: python3 findings/followups/lensed-star-rxcj0032-hendrik/code/second-brightening-point/check.py
  files:
    - path: findings/followups/lensed-star-rxcj0032-hendrik/code/second-brightening-point/check.py
      label: Direction of the mirrored knots and common-ratio test
    - path: findings/followups/lensed-star-rxcj0032-hendrik/code/second-brightening-point/rise.csv
      label: Brightness change of both points in each filter
  data_inputs: 'Public JWST NIRCam exposures of RXC J0032.1+1808 (MAST)'
evidence:
  - label: Position
    value: 'RA 8.050527, Dec +18.131541 (ICRS), 1.3 arcsec from the entry'
  - label: Geometry
    value: 'Line between the two points at +11 deg, mirrored knots of both arcs at -12 deg'
  - label: Colour of the rise
    value: 'Common ratio 0.43 gives chi2 26.4 for 9 degrees of freedom (p = 0.002; p = 0.016 with 10% extra error)'
---

## What was found

A fainter point at RA 8.050527, Dec +18.131541 lies on the upper, thin arc. It brightened in all ten NIRCam filters between 2025-11-28 and 2025-11-30, for example from 7.7 ± 2.4 to 38.0 ± 2.0 nJy in F115W. The combined significance of the change is 10 sigma. In 84 square arcseconds without bright sources, the next strongest brightening reaches 4.4 sigma, and the strongest fading 7.1 sigma, at the image edge.

Because both points rose between the same two visits, they could be two lensed images of one source that itself brightened. That would overturn the star interpretation, so it was tested.

## Tests

| Test | Result | Points to |
|---|---|---|
| Geometry, no lens model | The mirrored knots of both arcs run in the same direction (-12 deg). The line between the two points runs at +11 deg, 23 deg off, or 0.53 arcsec across the arcs. | two sources, strong |
| Arcs | Different galaxies: the upper arc shows emission lines (excess in F150W and F200W, not in F210M), the lower one is smooth and redder. | two sources |
| Colour of the rise alone | A common ratio of 0.43 gives chi2 26.4 for 9 degrees of freedom (p = 0.002), or p = 0.016 with 10% extra error. | two sources, moderate |
| December 2024 | Second point not detected (0.3 ± 2.2 nJy above the arc), first point 10.4 nJy. | two sources, weak |
| Lens models | Source separation 0.19 to 0.56 arcsec, but the same five models miss the known knot pairs by 0.21 to 1.35 arcsec. | no conclusion |
| Common measurement error | Same roll angle within 0.002 deg, four dither positions, two detectors. Four knots nearby changed by at most 15%, the first point roughly doubled. | none found |

## What speaks against this conclusion

- With two sources, the simultaneous rise is a coincidence.
- The midpoint between the two points lies within 0.02 arcsec of the line joining the midpoints of the two arcs, as expected for an image pair. It also follows if both points are simply close to the critical line.
- A third source behind both arcs is not strictly excluded, though the 23 deg offset makes it unlikely.

## What remains open

- Two sources are supported; that both are stars is an interpretation. There is no spectrum of either.
- The redshift of the upper arc, about 1.7 to 2.0, assumes that the excess comes from [O III]/H-beta and H-alpha. The lower arc is at about 1.65 (photometric), so both galaxies could be equally far away.
- Three of five public RELICS lens models place the critical line within 0.8 arcsec of the second point at redshift 1.65 to 2. Both Lenstool models do so only at lower redshift or not at all.
- There is no third imaging date at this position after November 2025.
- Not checked: SIMBAD. Nothing was found in NED (4 arcsec), a TNS copy of 2026-12-27, the VENUS lensing census or an arXiv search.
