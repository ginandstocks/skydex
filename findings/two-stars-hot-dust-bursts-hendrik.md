---
id: two-stars-hot-dust-bursts-hendrik
name: Two sun-like stars where hot dust appeared and vanished again within three years
short_description: Hot dust close to two ordinary stars, peaks in 2018 and 2020, both back to normal within three years
claim: J064211-002316 (CoRoT 102631100) and J031739+560928 had no warm dust in NEOWISE for years, then brightened by about 51 and 37 percent at 4.6 microns and returned to normal within two to three years. The extra light fits dust at roughly 1000 K within about 0.1 au. J064211-002316 also has a known cold dust excess, faded slightly in Gaia at the same time and lost a quarter of its green light on 20 December 2018, seen by ZTF and TESS. J031739+560928 already showed the same excess in 2010. Collisions of large bodies near the stars could explain this.
claim_type: new discovery
status: candidate
kind: debris-disk-variability
uat:
- Debris disks
- Circumstellar dust
- Infrared excess
- Planetary system evolution
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
batch_count: 2
viewer: data-plot
images:
  cutout: findings/assets/two-stars-hot-dust-bursts-hendrik/a2.webp
  cutouts:
  - src: findings/assets/two-stars-hot-dust-bursts-hendrik/a1.webp
    label: 2016, W2 light above the quiet level of J064211-002316, unWISE
  - src: findings/assets/two-stars-hot-dust-bursts-hendrik/a2.webp
    label: 2018, W2 light above the quiet level
  - src: findings/assets/two-stars-hot-dust-bursts-hendrik/a3.webp
    label: 2020, W2 light above the quiet level
  - src: findings/assets/two-stars-hot-dust-bursts-hendrik/field.webp
    label: J064211-002316, Pan-STARRS, 60 arcsec wide, north up
  cutout_label: 2018, W2 light above the quiet level
  crosshair: false
  survey: auto
coords:
  ra_deg: 100.54558
  dec_deg: -0.38774
  epoch_mjd: 58188.0
identifiers:
- WISEA J064210.93-002315.8
- CoRoT 102631100
- Gaia DR3 3119453546162569984
- J031739+560928
- Gaia DR3 447790580162101248
summary_rows:
- label: J064211-002316
  value: 100.54558 -0.38774, G 14.1, G8V, about 530 pc
  dim: excess from 2017.8 to 2018.8
- label: J031739+560928
  value: 49.41305 +56.15774, G 15.4, about 1000 pc
  dim: excess from 2019.7 to 2022.1, and in 2010
- label: Peak W1-W2
  value: 0.20 and 0.18 mag
  dim: near 0 before and after
- label: Dip of J064211-002316
  value: 75 percent of the normal light in ZTF g
  dim: 20 December 2018, also in TESS
viewer_data:
  export_pill: NEOWISE
  plot:
    mode: scatter
    x_label: Year
    y_label: Magnitude
    invert_y: true
    series:
    - label: J064211-002316 W1
      color: '#d9a441'
      style: points
      points:
      - - 2010.24
        - 12.287
      - - 2014.24
        - 12.258
      - - 2014.76
        - 12.253
      - - 2015.22
        - 12.271
      - - 2015.76
        - 12.271
      - - 2016.21
        - 12.285
      - - 2016.76
        - 12.284
      - - 2017.2
        - 12.281
      - - 2017.76
        - 12.134
      - - 2018.19
        - 12.026
      - - 2018.76
        - 12.181
      - - 2019.19
        - 12.225
      - - 2019.76
        - 12.267
      - - 2020.19
        - 12.255
      - - 2020.76
        - 12.282
      - - 2021.19
        - 12.285
      - - 2021.76
        - 12.27
      - - 2022.18
        - 12.27
      - - 2022.76
        - 12.278
      - - 2023.19
        - 12.269
      - - 2023.76
        - 12.29
      - - 2024.19
        - 12.279
    - label: J064211-002316 W2
      color: '#c2513f'
      style: points
      points:
      - - 2010.24
        - 12.261
      - - 2014.24
        - 12.289
      - - 2014.76
        - 12.259
      - - 2015.22
        - 12.24
      - - 2015.76
        - 12.298
      - - 2016.21
        - 12.294
      - - 2016.76
        - 12.269
      - - 2017.2
        - 12.24
      - - 2017.76
        - 12.015
      - - 2018.19
        - 11.823
      - - 2018.76
        - 12.112
      - - 2019.19
        - 12.209
      - - 2019.76
        - 12.268
      - - 2020.19
        - 12.251
      - - 2020.76
        - 12.296
      - - 2021.19
        - 12.273
      - - 2021.76
        - 12.26
      - - 2022.18
        - 12.258
      - - 2022.76
        - 12.268
      - - 2023.19
        - 12.293
      - - 2023.76
        - 12.292
      - - 2024.19
        - 12.279
    - label: J031739+560928 W1
      color: '#7fae8e'
      style: points
      points:
      - - 2010.24
        - 12.66
      - - 2014.14
        - 12.849
      - - 2014.66
        - 12.846
      - - 2015.12
        - 12.86
      - - 2015.65
        - 12.867
      - - 2016.1
        - 12.87
      - - 2016.65
        - 12.85
      - - 2017.11
        - 12.84
      - - 2017.65
        - 12.869
      - - 2018.09
        - 12.854
      - - 2018.65
        - 12.872
      - - 2019.08
        - 12.867
      - - 2019.65
        - 12.838
      - - 2020.08
        - 12.782
      - - 2020.65
        - 12.709
      - - 2021.09
        - 12.7
      - - 2021.65
        - 12.734
      - - 2022.08
        - 12.766
      - - 2022.65
        - 12.867
      - - 2023.08
        - 12.883
      - - 2023.65
        - 12.878
      - - 2024.08
        - 12.874
    - label: J031739+560928 W2
      color: '#4f7f5f'
      style: points
      points:
      - - 2010.24
        - 12.457
      - - 2014.14
        - 12.837
      - - 2014.66
        - 12.841
      - - 2015.12
        - 12.843
      - - 2015.65
        - 12.844
      - - 2016.1
        - 12.836
      - - 2016.65
        - 12.881
      - - 2017.11
        - 12.834
      - - 2017.65
        - 12.896
      - - 2018.09
        - 12.866
      - - 2018.65
        - 12.869
      - - 2019.08
        - 12.899
      - - 2019.65
        - 12.751
      - - 2020.08
        - 12.684
      - - 2020.65
        - 12.526
      - - 2021.09
        - 12.527
      - - 2021.65
        - 12.641
      - - 2022.08
        - 12.707
      - - 2022.65
        - 12.856
      - - 2023.08
        - 12.878
      - - 2023.65
        - 12.884
      - - 2024.08
        - 12.888
reproduce:
  command: python3 findings/code/two-stars-hot-dust-bursts-hendrik/analyze.py
  files:
  - path: findings/code/two-stars-hot-dust-bursts-hendrik/analyze.py
    label: Numbers used in the entry
  - path: findings/code/two-stars-hot-dust-bursts-hendrik/neowise.csv
    label: NEOWISE, median per visit
  - path: findings/code/two-stars-hot-dust-bursts-hendrik/unwise_own.csv
    label: Own photometry on unWISE yearly images
  - path: findings/code/two-stars-hot-dust-bursts-hendrik/gaia.csv
    label: Gaia DR4 epoch photometry
  - path: findings/code/two-stars-hot-dust-bursts-hendrik/ztf_dec2018.csv
    label: ZTF around the dip
  - path: findings/code/two-stars-hot-dust-bursts-hendrik/tess_dec2018.csv
    label: TESS around the dip
  - path: findings/code/two-stars-hot-dust-bursts-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE single exposures and AllWISE from the public IRSA bucket, unWISE images, Gaia DR4 epoch photometry from the public LSDB mirror, ZTF data release, TESS sector 6 from TESScut.
credit:
  observed_by: NASA WISE and NEOWISE, unWISE, ESA Gaia, DPAC, LSDB, ZTF, NASA TESS
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching NEOWISE for ordinary stars whose infrared color suddenly changes
data:
  survey: NEOWISE, Gaia, ZTF, TESS
  release: NEOWISE 2014 to 2024, Gaia DR4 epoch photometry
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main and pull requests, by position
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex
  - Zenodo
  - VizieR (IDIA mirror)
  result: The cold 12 and 22 micron excess of J064211-002316 is already on Skydex (corot-102631100-infrared-excess, Sahin Torlakcik). No report of the hot dust or the dip found. Nothing found for J031739+560928. SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
Both stars are ordinary stars similar to the Sun, and for years their infrared light showed no warm dust. Then dust as hot as glowing coals appeared close to them, and two to three years later it was gone again. For the first star something else fits the picture: on one day in December 2018 a quarter of its green light was missing, probably because a cloud of dust passed in front of it. Such dust could be made when large bodies collide close to a star and are ground to powder.

## Evidence
- **Several visits.** Each burst rises and falls over several NEOWISE visits, in both bands.
- **Checked on the images.** Our own photometry on unWISE yearly images shows the same bursts, while neighbor stars stay constant.
- **At the star.** The extra light lies within about 0.2 arcsec of each star.
- **Two telescopes for the dip.** ZTF and TESS both see J064211-002316 fainter on 20 December 2018. The dip is shallower in TESS because other stars share the pixels.

Output of the script:
- J064211-002316: quiet level W1 12.27, W2 12.27, color scatter 0.016 on 18 visits; peak 2018.2 with W1 12.03, W2 11.82, W1-W2 0.20; excess visits 2017.8 to 2018.8 (3)
- J064211-002316: extra flux at the peak 25 percent in W1 and 51 percent in W2; WISE 2010 W1-W2 0.03 ± 0.04
- J064211-002316: Gaia G median 2015: 14.074, 2016: 14.060, 2017: 14.089, 2018: 14.091, 2019: 14.095
- J031739+560928: quiet level W1 12.87, W2 12.87, color scatter 0.018 on 15 visits; peak 2020.7 with W1 12.71, W2 12.53, W1-W2 0.18; excess visits 2019.7 to 2022.1 (6)
- J031739+560928: extra flux at the peak 16 percent in W1 and 37 percent in W2; WISE 2010 W1-W2 0.20 ± 0.03
- J031739+560928: Gaia G median 2015: 15.467, 2016: 15.467, 2017: 15.471, 2018: 15.467, 2019: 15.457
- ZTF g, December 2018: MJD 58464.3 0.82, MJD 58472.2 0.75, MJD 58476.3 0.96, MJD 58480.3 0.99, MJD 58481.3 0.98
- TESS, light of the aperture divided by neighboring apertures: minimum 0.956 on MJD 58472.5, median 0.994

## Limits
- The ages are unknown. J064211-002316 may be young, and dust is more common around young stars.
- The spectral type of J064211-002316 is from AAOmega. There is no spectrum of J031739+560928.
- J031739+560928 lies close to the plane of the Milky Way, so part of its 12 micron light could come from the surroundings.
- The link between the dip and the hot dust of J064211-002316 is likely, not proven.

## Confidence
- **The infrared bursts are real:** very high.
- **Hot dust near the stars:** high.
- **Collisions as the cause:** possible.

## What would help now
Spectra to estimate the ages, and new infrared measurements to see whether the dust returns.
