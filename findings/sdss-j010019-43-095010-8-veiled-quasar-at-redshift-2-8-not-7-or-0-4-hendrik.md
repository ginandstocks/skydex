---
id: sdss-j010019-43-095010-8-veiled-quasar-at-redshift-2-8-not-7-or-0-4-hendrik
name: 'SDSS J010019.43+095010.8: luminous veiled quasar at redshift 2.8, cataloged as a star and at redshifts 7.0 and 0.4'
short_description: 'Infrared hydrogen lines in SPHEREx data fix the redshift at 2.8; iron-rich gas hides much of the visible light'
claim: 'Three catalogs contradict each other about SDSS J010019.43+095010.8: M star in DESI DR1, quasar at redshift 7.01 in SDSS DR16Q, quasar at 0.44 in Milliquas. SPHEREx shows strong H-alpha at 2.48 to 2.50 micrometers and Paschen lines at the same redshift, 2.78 +- 0.02. The visible spectrum has very broad absorption troughs and probably belongs to the rare iron low-ionization type (FeLoBAL). The bolometric luminosity is about 10^47.6 to 10^47.9 erg/s without dust correction. As a quasar the object was known, and an automatic Gaia estimate already gave redshift 2.74.'
claim_type: discovery
status: candidate
kind: 'quasar with corrected redshift and type'
uat:
- Quasars
- Broad-absorption line quasar
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/sdss-j010019-43-095010-8-veiled-quasar-at-redshift-2-8-not-7-or-0-4-hendrik/context.jpg
  figure: findings/assets/sdss-j010019-43-095010-8-veiled-quasar-at-redshift-2-8-not-7-or-0-4-hendrik/spectra.webp
  cutout_label: 'The quasar in the box, Pan-STARRS, north up'
  fov_arcsec: 60
coords:
  ra_deg: 15.081
  dec_deg: 9.8364
  epoch_mjd: 61000
identifiers:
- 'SDSS J010019.43+095010.8'
- 'Gaia DR3 2581476727323200256'
summary_rows:
- label: 'redshift'
  value: '2.78 +- 0.02'
  dim: 'H-alpha, H-beta, Paschen beta and gamma in SPHEREx, fit of the search'
- label: 'own second measurement'
  value: 'H-alpha at 2.496 um, redshift 2.80'
  dim: 'separate code, blended with [N II], coarse resolution'
- label: 'H-alpha'
  value: '2.4 times the continuum'
  dim: 'no line in the star 10 arcsec away'
- label: 'chance level'
  value: 'at most 5.9 sigma in 200 scrambled spectra'
  dim: 'H-alpha: 17 sigma'
- label: 'bolometric luminosity'
  value: 'about 10^47.6 to 10^47.9 erg/s'
  dim: 'from the continuum near 5100 Angstrom, no dust correction'
- label: 'catalog entries'
  value: 'M star; z = 7.01; z = 0.436; z = 2.74'
  dim: 'DESI DR1; SDSS DR16Q; Milliquas; Gaia DR3 (automatic)'
reproduce:
  command: uv run --with numpy python findings/code/sdss-j010019-43-095010-8-veiled-quasar-at-redshift-2-8-not-7-or-0-4-hendrik/reproduce.py
  files:
  - path: findings/code/sdss-j010019-43-095010-8-veiled-quasar-at-redshift-2-8-not-7-or-0-4-hendrik/reproduce.py
    label: 'Fits the H-alpha line in the quasar and in the star next to it'
  - path: findings/code/sdss-j010019-43-095010-8-veiled-quasar-at-redshift-2-8-not-7-or-0-4-hendrik/spherex.csv
    label: 'Our photometry of both objects from 158 SPHEREx images'
  repo: null
  data_inputs: 'SPHEREx DR1 images (IRSA); DESI DR1 spectrum; Pan-STARRS'
credit:
  observed_by: 'SPHEREx, DESI'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), cross-match of catalogs with contradictory classifications'
data:
  survey: 'SPHEREx'
  release: 'Data Release 1, July 2025 to January 2026'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'VizieR mirror'
  - 'OpenAlex and arXiv'
  result: 'The object is listed as a quasar in SDSS DR16Q (z = 7.01) and Milliquas (z = 0.436). Gaia DR3 gives an automatic redshift of 2.74, which matches ours and was not adopted by those catalogs. No paper on the object was found. The full table of 203 quasars at z < 4 in arXiv 2603.10135 (SPHEREx) could not be read.'
reported_to: not yet
---

## Plain-language summary

A quasar is a galaxy center in which a giant black hole devours gas. Here a gas flow in front of it swallows broad pieces of the visible spectrum. Automatic programs took it once for a red star, once for one of the most distant quasars and once for a nearby one. Infrared light passes the gas and shows the true distance.

## Results

- **Hydrogen lines.** H-alpha is more than twice as bright as the light around it. Paschen beta, Paschen gamma and, weaker, H-beta stand at the same redshift.
- **Two measurements.** Two separately written programs find H-alpha, also in both halves of the observing time.
- **Brightness.** It is among the most luminous quasars of this rare type, comparable to J0355-1330. It is not a proven record.

## Discussion

- **Known object.** Only distance, type and luminosity are corrected here.
- **Magnification.** A gravitational lens in front of the quasar is not excluded and would lower the true luminosity.
- **Resolution.** SPHEREx resolves lines coarsely. A near-infrared spectrum would give the exact redshift.
