---
id: ogle-smc-ecl-02912-eclipses-vanish-and-return-every-2.76-years-hendrik
name: 'OGLE-SMC-ECL-02912: eclipses almost vanish and return every 2.76 years, probably rocked by a close third body'
short_description: 'Eclipsing pair in the SMC (2.30 days) whose eclipse depth cycles between 0.03 and 0.18 mag every 1006 days'
claim: 'The eclipses of OGLE-SMC-ECL-02912, an eclipsing binary with a period of 2.29678 days, fade almost to nothing and return with a cycle of about 1006 days, about eight times since 2001. The depth in the I band swings between about 0.03 and 0.18 mag. Gaia DR4 values from 2014 to 2020, not used in the fit, follow the same course. The likely cause is a close third body that turns the orbital plane. Its mass and period are not known, and the full nodal period could be twice as long.'
claim_type: discovery
status: candidate
kind: 'eclipsing binary with fast periodic inclination changes'
uat:
- Eclipsing binary stars
- Multiple stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/ogle-smc-ecl-02912-eclipses-vanish-and-return-every-2.76-years-hendrik/context.jpg
  figure: findings/assets/ogle-smc-ecl-02912-eclipses-vanish-and-return-every-2.76-years-hendrik/eclipses.webp
  cutout_label: 'The star in the box, Digitized Sky Survey, north up'
  fov_arcsec: 120
coords:
  ra_deg: 13.52643
  dec_deg: -73.75418
  epoch_mjd: 60310
identifiers:
- 'OGLE-SMC-ECL-02912'
- 'OGLE-SMC-ECL-2912'
- 'Gaia DR4 4685671640471034112'
summary_rows:
- label: 'orbital period'
  value: '2.29678 days'
  dim: ''
- label: 'cycle of the eclipse depth'
  value: '1006 +- 10 days'
  dim: 'error from two separate analyses; nodal period possibly 2 times longer'
- label: 'depth, high seasons'
  value: '0.17 to 0.18 mag in 2002, 2005 and 2008'
  dim: 'OGLE, I band'
- label: 'depth, low seasons'
  value: '0.03 to 0.05 mag in 2001, 2006 and 2023'
  dim: 'OGLE, I band'
- label: 'alias near 575 days'
  value: 'rejected, chi2 2889 against 2229'
  dim: 'single OGLE values'
- label: 'Gaia check'
  value: 'rms 0.043 mag with the cycle, 0.074 mag with constant depth'
  dim: '14 values inside eclipses'
reproduce:
  command: uv run --with numpy python findings/code/ogle-smc-ecl-02912-eclipses-vanish-and-return-every-2.76-years-hendrik/reproduce.py
  files:
  - path: findings/code/ogle-smc-ecl-02912-eclipses-vanish-and-return-every-2.76-years-hendrik/reproduce.py
    label: 'Finds the cycle in OGLE, tests aliases, predicts the Gaia values and lists the depth per season'
  - path: findings/code/ogle-smc-ecl-02912-eclipses-vanish-and-return-every-2.76-years-hendrik/lightcurve.csv
    label: 'OGLE and Gaia DR4 brightness values, baseline subtracted'
  repo: null
  data_inputs: 'OGLE-III and OGLE-IV catalogs of variable stars; Gaia DR4 epoch photometry'
credit:
  observed_by: 'OGLE; Gaia'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), search for changing eclipse depths in the Magellanic Clouds'
data:
  survey: 'OGLE, Gaia'
  release: 'public light curves, 2001 to 2024'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror'
  - 'VizieR mirror'
  - 'OGLE catalogs and remarks'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'Cataloged as an ordinary eclipsing binary in OGLE-III (2013) and OGLE-IV. No report of changing eclipses was found (31 Dec 2026) in the OGLE catalogs with their remarks, Jurysek et al. (2018, A&A 609, A46), SIMBAD (mirror), arXiv, OpenAlex, Zenodo or Skydex. Glowacki et al. (2024) note that eclipses may occur in cycles, without naming this star. Fastest cases in the Milky Way: KOI-126 (996 days, Yenawine et al. 2022) and TIC 290061484 (2.4 years, model value, Kostov et al. 2024). Outside the Milky Way the shortest nodal period found was 23 years for OGLE-LMC-ECL-01350 (Jurysek et al. 2018), estimated from part of a cycle.'
reported_to: not yet
---

## Plain-language summary

Two stars cover each other every 2.3 days, but only while their orbit lies edge-on to us. Here the orbit rocks in and out of that position every few years. A third body close to the pair is the likely reason.

## Results

- **Repeated many times.** High and low seasons alternate from 2001 to 2024 without losing step.
- **Yearly gaps are not the cause.** Observing seasons can fake a cycle of 575 days. The single values reject it.
- **Gaia agrees.** The course predicted from OGLE fits the Gaia values clearly better than a constant depth.

## Discussion

- **Third body.** It has not been seen directly. A rough scaling suggests an outer orbit of 20 to 70 days.
- **Double cycle.** If the orbit swings past edge-on, there are two peaks per turn, and the nodal period is about 2012 days.
- **Neighbor.** A star of magnitude 19.8 lies 0.9 arcsec away. It carries about 12 percent of the light and cannot cause changes of this size.
- **Outliers.** A few Gaia values do not follow the cycle.

Precise eclipse times should show the third body directly.
