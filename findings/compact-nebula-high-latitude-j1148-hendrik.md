---
id: compact-nebula-high-latitude-j1148-hendrik
name: 'WISEA J114826.67-183022.7: faint blue dot with a strong helium line and warm dust, 42 degrees above the Milky Way plane'
short_description: Probably a young, compact planetary nebula far from the Galactic plane, not in the nebula catalogs we could check
claim: WISEA J114826.67-183022.7 shows a strong helium line at 1.083 microns, Paschen hydrogen lines, a 3.3 micron dust band and warm dust in SPHEREx spectra. All lines sit at zero redshift, so it belongs to the Milky Way. A young compact planetary nebula at 42 degrees Galactic latitude fits best. A helium-rich star with a dust shell is also possible.
claim_type: new analysis of a known object
status: candidate
kind: planetary-nebula
uat:
- Planetary nebulae
- Circumstellar dust
- Infrared sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/compact-nebula-high-latitude-j1148-hendrik/a2.webp
  cutouts:
  - src: findings/assets/compact-nebula-high-latitude-j1148-hendrik/a2.webp
    label: SPHEREx at 1.08 microns, helium line
  - src: findings/assets/compact-nebula-high-latitude-j1148-hendrik/a1.webp
    label: SPHEREx at 1.03 microns, 2 arcmin wide
  - src: findings/assets/compact-nebula-high-latitude-j1148-hendrik/a3.webp
    label: SPHEREx at 1.14 microns
  - src: findings/assets/compact-nebula-high-latitude-j1148-hendrik/field.webp
    label: Legacy Surveys color image, 79 arcsec wide
  cutout_label: SPHEREx at 1.08 microns, helium line
  crosshair: true
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 177.1112
  dec_deg: -18.5063
  epoch_mjd: 61030.0
identifiers:
- WISEA J114826.67-183022.7
summary_rows:
- label: Helium line at 1.083 microns
  value: about 20 times brighter than the light beside it
  dim: present in both SPHEREx passes, 17 sigma
- label: Other features
  value: Paschen lines, 3.3 micron dust band, all at zero redshift
  dim: SPHEREx, 0.75 to 5 microns
- label: Dust
  value: 28 mJy at 12 microns, 26 mJy at 22 microns
  dim: WISE, against less than 0.2 mJy near 1 micron
viewer_data:
  export_pill: SPHEREx spectrum
  plot:
    mode: scatter
    x_label: Wavelength (microns)
    y_label: Flux (mJy)
    series:
    - label: SPHEREx, both passes
      color: '#c98a1b'
      style: line
      points:
      - - 0.7517
        - 0.016
      - - 0.7743
        - 0.059
      - - 0.7928
        - -0.016
      - - 0.8116
        - 0.027
      - - 0.8309
        - 0.036
      - - 0.8504
        - 0.02
      - - 0.8734
        - -0.011
      - - 0.8945
        - -0.012
      - - 0.9157
        - 0.021
      - - 0.9322
        - 0.018
      - - 0.9435
        - -0.006
      - - 0.966
        - 0.015
      - - 0.9891
        - 0.029
      - - 1.0125
        - 0.077
      - - 1.0334
        - 0.03
      - - 1.0489
        - 0.032
      - - 1.0647
        - 0.24
      - - 1.0868
        - 1.208
      - - 1.1115
        - 0.057
      - - 1.1363
        - 0.102
      - - 1.1635
        - 0.024
      - - 1.1913
        - 0.068
      - - 1.2186
        - 0.037
      - - 1.2211
        - 0.086
      - - 1.2474
        - 0.105
      - - 1.2785
        - 0.208
      - - 1.3063
        - 0.09
      - - 1.3322
        - 0.061
      - - 1.3415
        - 0.076
      - - 1.3688
        - 0.137
      - - 1.3958
        - 0.125
      - - 1.4058
        - 0.09
      - - 1.4328
        - 0.169
      - - 1.467
        - 0.132
      - - 1.4985
        - 0.166
      - - 1.505
        - 0.152
      - - 1.5355
        - 0.176
      - - 1.5462
        - 0.213
      - - 1.5728
        - 0.187
      - - 1.5834
        - 0.179
      - - 1.6107
        - 0.183
      - - 1.621
        - 0.196
      - - 1.6516
        - 0.223
      - - 1.6875
        - 0.231
      - - 1.7266
        - 0.277
      - - 1.7598
        - 0.248
      - - 1.7723
        - 0.263
      - - 1.8074
        - 0.34
      - - 1.8497
        - 0.543
      - - 1.8928
        - 0.624
      - - 1.93
        - 0.564
      - - 1.946
        - 0.539
      - - 1.9745
        - 0.492
      - - 1.9941
        - 0.655
      - - 2.0301
        - 0.623
      - - 2.067
        - 0.67
      - - 2.0875
        - 0.71
      - - 2.116
        - 0.91
      - - 2.1357
        - 0.802
      - - 2.1648
        - 0.862
      - - 2.1856
        - 0.893
      - - 2.2151
        - 0.867
      - - 2.2363
        - 0.92
      - - 2.2655
        - 0.969
      - - 2.288
        - 1.017
      - - 2.3177
        - 1.176
      - - 2.3401
        - 1.198
      - - 2.3702
        - 1.121
      - - 2.3928
        - 1.406
      - - 2.4554
        - 1.352
      - - 2.4665
        - 1.514
      - - 2.5255
        - 1.614
      - - 2.594
        - 1.716
      - - 2.6579
        - 2.045
      - - 2.6711
        - 2.091
      - - 2.7301
        - 2.001
      - - 2.7434
        - 2.03
      - - 2.818
        - 2.287
      - - 2.8878
        - 2.349
      - - 2.9091
        - 2.399
      - - 2.9594
        - 2.557
      - - 2.9892
        - 2.689
      - - 3.0406
        - 2.909
      - - 3.0713
        - 2.735
      - - 3.1241
        - 2.884
      - - 3.1563
        - 2.891
      - - 3.1823
        - 3.391
      - - 3.2429
        - 4.536
      - - 3.269
        - 5.674
      - - 3.3577
        - 3.99
      - - 3.4349
        - 3.766
      - - 3.514
        - 4.233
      - - 3.5419
        - 4.205
      - - 3.6084
        - 4.537
      - - 3.6377
        - 4.298
      - - 3.7205
        - 4.311
      - - 3.8206
        - 4.532
      - - 3.882
        - 4.846
      - - 3.9466
        - 5.007
      - - 4.0199
        - 5.103
      - - 4.0769
        - 5.642
      - - 4.1301
        - 5.407
      - - 4.1918
        - 5.469
      - - 4.256
        - 5.348
      - - 4.3111
        - 5.881
      - - 4.3734
        - 5.584
      - - 4.441
        - 5.409
      - - 4.4879
        - 5.345
      - - 4.5457
        - 5.839
      - - 4.6123
        - 5.659
      - - 4.6724
        - 5.718
      - - 4.7246
        - 6.015
      - - 4.7854
        - 5.781
      - - 4.8546
        - 5.947
      - - 4.9172
        - 5.834
      - - 4.9702
        - 5.991
reproduce:
  command: python3 findings/code/compact-nebula-high-latitude-j1148-hendrik/analyze.py
  files:
  - path: findings/code/compact-nebula-high-latitude-j1148-hendrik/analyze.py
    label: Helium line against its surroundings (standard library only)
  - path: findings/code/compact-nebula-high-latitude-j1148-hendrik/spherex.csv
    label: SPHEREx photometry of the object and two comparison stars
  - path: findings/code/compact-nebula-high-latitude-j1148-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Single SPHEREx exposures from IRSA, AllWISE magnitudes, Legacy Surveys images.
credit:
  observed_by: SPHEREx, WISE, IRSA, Legacy Surveys
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching first-year SPHEREx spectra for lines that fit no ordinary star
data:
  survey: SPHEREx
  release: quick release exposures
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - NED
  - Chornay and Walton Gaia lists of planetary nebulae
  - OpenAlex full text
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: NED only knows the WISE source. No report of the lines found. SIMBAD and the HASH nebula database could not be queried, so an existing entry there is possible.
reported_to: not yet
---

## Plain-language summary
In visible light this is only a faint blue dot. In the infrared it glows strongly in the light of helium, and it is wrapped in warm dust. The lines have the wavelengths they have at rest, so this is not a distant galaxy but something in our own Milky Way. It looks like a star similar to the Sun at the end of its life that has just thrown off its shell. Only few such nebulae are known this far from the disk of the Milky Way.

## Evidence
- **Two passes.** The helium line has the same strength in both SPHEREx passes.
- **Comparison stars.** Two stars in the same exposures show nothing at this wavelength.
- **Not from Earth's air.** An empty spot in the same exposures stays dark, which rules out glow from the upper atmosphere.
- **Dust.** The brightness rises more than a hundredfold from 1 to 12 microns.

Output of the script:
- target, first pass: strongest point at helium 1.28 ± 0.06 mJy, median beside it 0.04 mJy (1 and 6 points)
- target, second pass: strongest point at helium 1.14 ± 0.09 mJy, median beside it 0.05 mJy (1 and 6 points)
- comparison1, first pass: strongest point at helium 124.11 ± 2.30 mJy, median beside it 127.99 mJy (1 and 5 points)
- comparison2, first pass: strongest point at helium 7.28 ± 0.21 mJy, median beside it 7.48 mJy (1 and 4 points)
- comparison2, second pass: strongest point at helium 6.61 ± 0.18 mJy, median beside it 6.83 mJy (1 and 6 points)
- target continuum: 0.04 mJy at 1.0, 1.07 at 2.3, 4.58 at 3.8, 5.82 at 4.8 microns; dust band at 3.3 microns 5.67 mJy

## Limits
- The distance is unknown.
- There is no optical spectrum yet. A helium-rich star with a dust shell would look similar at this resolution.
- SIMBAD and HASH could not be queried.

## Confidence
- **The lines are real and at zero redshift:** very high.
- **Young planetary nebula:** possible to likely.

## What would help
One optical spectrum. Lines of oxygen and nitrogen would confirm a nebula.
