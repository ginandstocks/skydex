---
id: four-galaxy-nuclei-almost-switched-off-hendrik
name: Four galaxy nuclei that have almost switched off
short_description: Broad emission lines down to about a quarter and falling infrared light in four active galaxies
batch_count: 4
claim: In four active galaxies the light from fast gas near the black hole dropped to between a fifth and a third within 7 to 18 years, while the narrow [O III] line stayed the same. Dust emission at 4.6 micron dropped as well, in J1621+0929 (redshift 0.109) since 2019. These nuclei look like changing-look active galaxies that are turning off. We found no earlier report of these changes.
claim_type: archival candidate
status: candidate
kind: agn-behavior
uat:
- Active galactic nuclei
- Quasars
- Emission line galaxies
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/four-galaxy-nuclei-almost-switched-off-hendrik/fading.webp
  cutouts:
  - src: findings/assets/four-galaxy-nuclei-almost-switched-off-hendrik/fading.webp
    label: Infrared light and broad lines, before and after
  - src: findings/assets/four-galaxy-nuclei-almost-switched-off-hendrik/galaxies.webp
    label: The four galaxies in the Legacy Surveys, 24 arcsec wide each
  cutout_label: WISE, SDSS and DESI
  crosshair: false
  survey: auto
coords:
  ra_deg: 245.2782
  dec_deg: 9.4914
  epoch_mjd: 59740.0
identifiers:
- J1621+0929
- J1234+6015
- J0826+0826
- J0059+1410
summary_rows:
- label: J1621+0929
  value: broad H alpha 1247 to 436 and 308, 2008 to 2022
  dim: 245.2782 +9.4914, redshift 0.1092, fading in the infrared since 2019
- label: J1234+6015
  value: broad Mg II 208 to about 50, 2014 to 2021/22
  dim: 188.5906 +60.2530, redshift 0.5273, fading since 2020
- label: J0826+0826
  value: broad H alpha 396 to 84, H beta gone, 2004 to 2022
  dim: 126.5392 +8.4483, redshift 0.2055, fading since 2014
- label: J0059+1410
  value: broad Mg II 232 to 65, 2012 to 2021
  dim: 14.7804 +14.1689, redshift 0.4642, fading since 2018
viewer_data:
  export_pill: NEOWISE
  plot:
    mode: scatter
    x_label: Year
    y_label: Light at 4.6 micron, 2014/15 = 1
    series:
    - label: J1621+0929
      color: '#e08a3c'
      points:
      - - 2014.14
        - 0.966
      - - 2014.64
        - 0.985
      - - 2015.14
        - 1.015
      - - 2015.62
        - 1.126
      - - 2016.14
        - 1.268
      - - 2016.6
        - 1.242
      - - 2017.14
        - 1.144
      - - 2017.6
        - 1.245
      - - 2018.14
        - 1.235
      - - 2018.58
        - 1.105
      - - 2019.14
        - 1.229
      - - 2019.58
        - 1.079
      - - 2020.14
        - 0.947
      - - 2020.59
        - 0.719
      - - 2021.14
        - 0.612
      - - 2021.58
        - 0.64
      - - 2022.13
        - 0.5
      - - 2022.58
        - 0.479
      - - 2023.14
        - 0.404
      - - 2023.59
        - 0.365
      - - 2024.14
        - 0.36
      - - 2024.58
        - 0.359
    - label: J1234+6015
      color: '#f2d48a'
      points:
      - - 2014.38
        - 1.006
      - - 2014.9
        - 0.935
      - - 2015.36
        - 0.994
      - - 2015.89
        - 1.008
      - - 2016.35
        - 1.029
      - - 2017.09
        - 1.139
      - - 2017.34
        - 1.128
      - - 2018.14
        - 1.08
      - - 2019.11
        - 0.971
      - - 2020.12
        - 1.0
      - - 2021.12
        - 0.712
      - - 2022.13
        - 0.533
      - - 2023.2
        - 0.48
      - - 2024.13
        - 0.556
    - label: J0826+0826
      color: '#b5564e'
      points:
      - - 2014.31
        - 1.252
      - - 2014.83
        - 1.087
      - - 2015.29
        - 0.913
      - - 2015.83
        - 0.685
      - - 2016.28
        - 0.68
      - - 2016.83
        - 0.7
      - - 2017.27
        - 0.509
      - - 2017.83
        - 0.561
      - - 2018.26
        - 0.687
      - - 2018.83
        - 0.708
      - - 2019.26
        - 0.524
      - - 2019.83
        - 0.508
      - - 2020.26
        - 0.737
      - - 2020.83
        - 0.491
      - - 2021.26
        - 0.466
      - - 2021.83
        - 0.584
      - - 2022.26
        - 0.54
      - - 2022.83
        - 0.586
      - - 2023.26
        - 0.45
      - - 2023.83
        - 0.539
      - - 2024.23
        - 0.48
    - label: J0059+1410
      color: '#8fae6b'
      points:
      - - 2014.02
        - 0.915
      - - 2014.53
        - 1.013
      - - 2015.02
        - 0.987
      - - 2015.53
        - 1.023
      - - 2016.0
        - 1.077
      - - 2016.52
        - 1.033
      - - 2016.99
        - 0.874
      - - 2017.52
        - 1.03
      - - 2017.97
        - 1.109
      - - 2018.53
        - 0.978
      - - 2018.97
        - 0.839
      - - 2019.52
        - 0.876
      - - 2019.96
        - 0.773
      - - 2020.52
        - 0.8
      - - 2020.96
        - 0.522
      - - 2021.53
        - 0.537
      - - 2021.97
        - 0.471
      - - 2022.52
        - 0.651
      - - 2022.96
        - 0.462
      - - 2023.53
        - 0.594
      - - 2023.96
        - 0.474
      - - 2024.53
        - 0.72
reproduce:
  command: python3 findings/code/four-galaxy-nuclei-almost-switched-off-hendrik/measure.py
  files:
  - path: findings/code/four-galaxy-nuclei-almost-switched-off-hendrik/measure.py
    label: Line strengths and infrared brightness
  - path: findings/code/four-galaxy-nuclei-almost-switched-off-hendrik/spectra.csv
    label: Spectra around the broad lines, 200 km/s steps
  - path: findings/code/four-galaxy-nuclei-almost-switched-off-hendrik/infrared.csv
    label: Infrared light curves
  repo: null
  data_inputs: Public spectra of SDSS DR17 and DESI DR1, NEOWISE and SPHEREx single exposures.
credit:
  observed_by: SDSS, DESI, NASA NEOWISE, NASA SPHEREx
  measured_by: Hendrik (@Ginandstocks) with Claude, from public spectra and images
  found_by: Hendrik (@Ginandstocks) with Claude, by searching 899,573 active nuclei for fading infrared light
data:
  survey: SDSS, DESI, NEOWISE, SPHEREx
  release: DR17, DR1, public archives
  usage_rules: public data; small extracts only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position
  - Published lists of changing-look active galaxies
  - NED
  - VSX
  - OpenAlex full text, by names
  - arXiv
  result: All four are catalogued as active nuclei. No report of their fading found. ZTF lists J1621+0929 as a variable source (ZTF18abjylva) without a description. Four more nuclei from the same search were left out because their fading is already published. SIMBAD and some recent lists could not be checked.
reported_to: not yet
---

## Plain-language summary
Black holes in the centers of these galaxies used to swallow gas and shine brightly. Then the supply dwindled. The light of the fast gas near them dropped to about a quarter, and the warm dust around them faded. What remains looks almost like four ordinary galaxies.

## Evidence
- **Broad lines.** Measured again from the public spectra, see the output below. Fluxes in 1e-17 erg/s/cm2.
- **Not a calibration error.** The narrow [O III] line comes from gas far away from the black hole. It stayed the same within about 30 percent, while the broad lines dropped by 65 percent or more except for H beta in J0059+1410.
- **Infrared.** WISE light curves and SPHEREx exposures of 2025/26 both show fainter dust emission. The rest includes starlight of the galaxies.

Output of measure.py:
- J1621+0929 Ha 2008.3 SDSS: broad line 1246 +- 14
- J1621+0929 Ha 2022.3 DESI: broad line 435 +- 14
- J1621+0929 Ha 2022.4 DESI: broad line 316 +- 5
- J1621+0929 Hb 2008.3 SDSS: broad line 320 +- 17, narrow [O III] 490
- J1621+0929 Hb 2022.3 DESI: broad line 121 +- 18, narrow [O III] 444
- J1621+0929 Hb 2022.4 DESI: broad line 89 +- 9, narrow [O III] 401
- J1234+6015 Hb 2014.1 SDSS: broad line 40 +- 4, narrow [O III] 22
- J1234+6015 Hb 2021.3 DESI: broad line 13 +- 3, narrow [O III] 22
- J1234+6015 Hb 2021.3 DESI: broad line 3 +- 4, narrow [O III] 23
- J1234+6015 Hb 2022.1 DESI: broad line 13 +- 5, narrow [O III] 16
- J1234+6015 MgII 2014.1 SDSS: broad line 205 +- 7
- J1234+6015 MgII 2021.3 DESI: broad line 52 +- 9
- J1234+6015 MgII 2021.3 DESI: broad line 64 +- 18
- J1234+6015 MgII 2022.1 DESI: broad line -3 +- 14
- J0826+0826 Ha 2004.2 SDSS: broad line 395 +- 13
- J0826+0826 Ha 2022.2 DESI: broad line 80 +- 7
- J0826+0826 Hb 2004.2 SDSS: broad line 142 +- 13, narrow [O III] 38
- J0826+0826 Hb 2022.2 DESI: broad line -1 +- 9, narrow [O III] 34
- J0059+1410 Hb 2012.7 SDSS: broad line 30 +- 4, narrow [O III] 13
- J0059+1410 Hb 2021.9 DESI: broad line 16 +- 2, narrow [O III] 13
- J0059+1410 MgII 2012.7 SDSS: broad line 229 +- 6
- J0059+1410 MgII 2021.9 DESI: broad line 65 +- 6
- J1621+0929 at 4.6 um: 2014 to 2018 1.13, 2023/24 0.39, SPHEREx 2025/26 0.47 (1 = 2014/15)
- J1234+6015 at 4.6 um: 2014 to 2018 1.04, 2023/24 0.52, SPHEREx 2025/26 0.50 (1 = 2014/15)
- J0826+0826 at 4.6 um: 2014 to 2018 0.78, 2023/24 0.51, SPHEREx 2025/26 0.38 (1 = 2014/15)
- J0059+1410 at 4.6 um: 2014 to 2018 0.99, 2023/24 0.58, SPHEREx 2025/26 0.27 (1 = 2014/15)

## Limits
- None of the four is completely off. Weak broad lines remain in most of them.
- The latest spectra are from 2021 and 2022. Some of these nuclei may have changed since then.
- J0826+0826 and J0059+1410 have only one spectrum of the faint state each.
- The infrared points of J0059+1410 scatter more than their errors.

## Confidence
- **The nuclei faded strongly:** very high for J1621+0929, J1234+6015 and J0826+0826, high for J0059+1410.
- **The cause is a lack of gas, not dust in front:** likely, because the infrared light faded too.

## What would help now
New spectra, above all of J1621+0929, which is bright and nearby and was still fading in 2024.
