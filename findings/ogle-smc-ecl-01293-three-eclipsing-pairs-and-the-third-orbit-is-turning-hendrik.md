---
id: ogle-smc-ecl-01293-three-eclipsing-pairs-and-the-third-orbit-is-turning-hendrik
name: 'OGLE-SMC-ECL-01293: three eclipsing star pairs in one point of light, and the orbit of the third is turning'
short_description: 'Three eclipsing pairs in the SMC (0.67, 1.06, 2.28 days); pair 3 swapped one eclipse for another since the 1990s'
claim: 'OGLE-SMC-ECL-01293 is cataloged as a simple eclipsing binary with a period of 0.6704 days. After subtracting it, two more eclipsing pairs appear, with 1.0598 days (or half of that) and 2.2795 days. Pairs 1 and 2 are seen in MACHO, OGLE-III and OGLE-IV data. For pair 3 a blind search finds the same period in MACHO (1993 to 2000) and OGLE-IV (2010 to 2024), but at a different orbital phase: one eclipse per orbit faded away after the 1990s and another one, 0.3 orbits later, took its place. The likely cause is an eccentric orbit turned by another body. That the three pairs orbit each other has not been measured.'
claim_type: discovery
status: candidate
kind: 'candidate sextuple star with three eclipsing pairs'
uat:
- Eclipsing binary stars
- Multiple stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/ogle-smc-ecl-01293-three-eclipsing-pairs-and-the-third-orbit-is-turning-hendrik/context.jpg
  figure: findings/assets/ogle-smc-ecl-01293-three-eclipsing-pairs-and-the-third-orbit-is-turning-hendrik/eclipses.webp
  cutout_label: 'The star in the box, Digitized Sky Survey, north up'
  fov_arcsec: 120
coords:
  ra_deg: 11.96446
  dec_deg: -73.11998
  epoch_mjd: 60310
identifiers:
- 'OGLE-SMC-ECL-01293'
- 'Gaia DR4 4685948309445516544'
- 'OGLE-SMC-ECL-1293'
summary_rows:
- label: 'pair 1'
  value: '0.670385 days, depth 0.09 mag (I)'
  dim: 'the cataloged pair'
- label: 'pair 2'
  value: '1.059834 days, depth 0.04 mag (I)'
  dim: '0.529917 days if both eclipses are the same one'
- label: 'pair 3'
  value: '2.279511 days'
  dim: 'one eclipse per orbit in most years'
- label: 'pair 3, eclipse A'
  value: '0.022 to 0.033 mag in 1994 to 1998, 0.001 +- 0.002 in 2023'
  dim: 'phase 0.385'
- label: 'pair 3, eclipse B'
  value: 'below 0.005 mag in 1994 to 1998, 0.027 +- 0.002 in 2023'
  dim: 'phase 0.685'
- label: 'blind search, pair 3'
  value: '12 sigma in MACHO, 23 sigma in OGLE-IV'
  dim: 'independent telescopes, same period'
reproduce:
  command: uv run --with numpy python findings/code/ogle-smc-ecl-01293-three-eclipsing-pairs-and-the-third-orbit-is-turning-hendrik/reproduce.py
  files:
  - path: findings/code/ogle-smc-ecl-01293-three-eclipsing-pairs-and-the-third-orbit-is-turning-hendrik/reproduce.py
    label: 'Separates the three pairs, repeats the blind search for pair 3 and measures its eclipse depth per year'
  - path: findings/code/ogle-smc-ecl-01293-three-eclipsing-pairs-and-the-third-orbit-is-turning-hendrik/lightcurve.csv
    label: 'MACHO and OGLE brightness values, median of each data set subtracted'
  repo: null
  data_inputs: 'MACHO light curves (HATS copy at data.lsdb.io); OGLE-II, OGLE-III and OGLE-IV catalogs of variable stars; Gaia DR4'
credit:
  observed_by: 'MACHO; OGLE'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), search for second and third periods in known eclipsing stars'
data:
  survey: 'MACHO, OGLE'
  release: 'public light curves, 1993 to 2024'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror'
  - 'VizieR mirror'
  - 'OGLE catalogs and remarks'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'The star has been cataloged as a single eclipsing binary since 2004 (OGLE-II, III, IV; Gaia DR3; VSX), always with 0.6704 days. No report of the other two pairs was found (31 Dec 2026) in the OGLE catalogs with their remarks, Zasche et al. 2019 and 2024, Gaia DR4, VSX, SIMBAD (mirror), arXiv, OpenAlex, Zenodo or Skydex. A list of 980 doubly eclipsing candidates cited in a 2025 review was not available. Well-established systems with three eclipsing pairs: TIC 168789840 (Powell et al. 2021, AJ 161, 162) and V994 Her (Zasche et al. 2023, MNRAS 520, 3127). Candidates: TIC 141733685 and TIC 1337279468 (Kostov et al. 2022), TIC 452991707 with 452991693 (Zasche and Henzl 2022). No case outside the Milky Way was found.'
reported_to: not yet
---

## Plain-language summary

Three pairs of stars dim in regular rhythms, and all three rhythms come from one point of light in a neighboring galaxy. The third pair is changing. The eclipse seen in the 1990s is gone and another one, at a different place in the orbit, has appeared.

## Results

- **Pair 2 is in every data set.** MACHO red and blue, OGLE-III and OGLE-IV show it at the same phase.
- **Pair 3 was found twice, blind.** MACHO alone and OGLE-IV alone give 2.2795 days.
- **The change is gradual.** Around 2002 both eclipses are visible at about half depth.
- **Neighbors are too faint.** The brightest Gaia DR4 source within one arcsecond carries about 4 percent of the light. It would have to vanish almost completely to cause pair 2 or pair 3.

## Discussion

- **Bound or not.** The mutual orbits have not been measured. The change in pair 3 calls for a massive companion, but does not show that it is pair 1 or pair 2. The eclipse times of pair 1 wander by about 15 minutes; pair 2 shows no clear opposite motion.
- **Crowded field.** The star is projected on a young association. A very compact group of unrelated pairs is not excluded.
- **Shape of the orbit.** Two eclipses 0.3 orbits apart mean that the orbit of pair 3 is eccentric, by at least about 0.3. Whether its tilt or its long axis turns is open.

Spectra would show how many stars there are and whether they move together.
