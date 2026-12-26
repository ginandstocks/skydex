---
id: pavo-nebula-dusty-star-hendrik
name: Nebula around a fast, dusty star in Pavo, probably uncatalogued
short_description: A 60 arcsec gas shell, bright in the ultraviolet, around a dusty star that moves at about 310 km/s
claim: A filamentary shell about 60 arcsec across surrounds Gaia DR3 6419661095912434944 (G = 12.7) in Pavo. It is bright in g and r, faint in i and z, and clearly detected in both GALEX ultraviolet bands, as expected for ionized gas. The star is a cool star with warm dust at 4.6 kpc, 1.9 kpc below the Galactic plane, and moves at about 310 km/s across the sky. It is too cool to ionize the gas, so a hot companion is likely. The object may be a planetary nebula around an old halo or thick disk binary.
claim_type: new analysis of a known object
status: candidate
kind: planetary-nebula
uat:
- Planetary nebulae
- Symbiotic binary stars
- High-velocity stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/pavo-nebula-dusty-star-hendrik/field.webp
  cutouts:
  - src: findings/assets/pavo-nebula-dusty-star-hendrik/field.webp
    label: Legacy Surveys image in g, r and z, 92 arcsec wide, north up, east left. The dusty star is the bright one inside the shell. The saturated cores of the two bright stars are filled in
  - src: findings/assets/pavo-nebula-dusty-star-hendrik/visible.webp
    label: Visible light, 131 arcsec wide, north up
  - src: findings/assets/pavo-nebula-dusty-star-hendrik/nuv.webp
    label: GALEX near ultraviolet, same field
  - src: findings/assets/pavo-nebula-dusty-star-hendrik/fuv.webp
    label: GALEX far ultraviolet, same field, smoothed
  cutout_label: Legacy Surveys image in g, r and z, 92 arcsec wide, north up, east left. The dusty star is the bright one inside the shell. The saturated cores of the two bright stars are filled in
  crosshair: false
  fov_arcsec: 92
  survey: auto
coords:
  ra_deg: 279.28539
  dec_deg: -70.77148
  epoch_mjd: 57388.0
identifiers:
- Gaia DR3 6419661095912434944
- WISE J183708.52-704617.2
summary_rows:
- label: Nebula size
  value: about 60 arcsec
  dim: 1.3 pc at the distance of the star
- label: Nebula brightness
  value: g 18.6, r 17.7
  dim: AB, areas under stars filled with the mean
- label: Distance of the star
  value: 4.6 kpc
  dim: Gaia parallax 0.216 +- 0.011 mas
- label: Speed across the sky
  value: about 310 km/s
  dim: proper motion 14.2 mas per year
- label: Dust
  value: W1-W2 = 0.89
  dim: flux still rising at 5 micron
viewer_data:
  export_pill: SPHEREx spectrum of the star
  plot:
    mode: scatter
    x_label: Wavelength (micron)
    y_label: Flux (mJy)
    series:
    - label: Star, binned
      color: '#c98a1b'
      style: points
      points:
      - - 0.754
        - 39.2
      - - 0.764
        - 44.6
      - - 0.774
        - 41.4
      - - 0.784
        - 40.8
      - - 0.794
        - 44.6
      - - 0.804
        - 44.6
      - - 0.815
        - 45.2
      - - 0.825
        - 46.9
      - - 0.836
        - 48.2
      - - 0.847
        - 46.7
      - - 0.869
        - 47.0
      - - 0.891
        - 49.0
      - - 0.914
        - 50.3
      - - 0.926
        - 52.2
      - - 0.938
        - 51.2
      - - 0.95
        - 49.5
      - - 0.962
        - 49.5
      - - 0.975
        - 51.1
      - - 1.0
        - 51.0
      - - 1.013
        - 51.8
      - - 1.026
        - 55.1
      - - 1.039
        - 58.0
      - - 1.053
        - 56.2
      - - 1.066
        - 55.1
      - - 1.08
        - 54.3
      - - 1.094
        - 56.8
      - - 1.108
        - 57.1
      - - 1.123
        - 62.0
      - - 1.137
        - 55.1
      - - 1.152
        - 55.0
      - - 1.167
        - 54.0
      - - 1.182
        - 56.6
      - - 1.197
        - 53.1
      - - 1.212
        - 62.2
      - - 1.228
        - 65.1
      - - 1.244
        - 57.0
      - - 1.26
        - 59.6
      - - 1.276
        - 55.2
      - - 1.293
        - 56.8
      - - 1.309
        - 61.2
      - - 1.326
        - 66.9
      - - 1.343
        - 73.8
      - - 1.361
        - 63.7
      - - 1.378
        - 62.9
      - - 1.396
        - 66.1
      - - 1.414
        - 68.0
      - - 1.432
        - 68.7
      - - 1.451
        - 60.0
      - - 1.469
        - 72.2
      - - 1.488
        - 72.9
      - - 1.508
        - 67.4
      - - 1.547
        - 76.1
      - - 1.587
        - 69.6
      - - 1.628
        - 69.4
      - - 1.649
        - 75.2
      - - 1.67
        - 68.4
      - - 1.714
        - 65.7
      - - 1.758
        - 73.1
      - - 1.781
        - 69.1
      - - 1.804
        - 68.9
      - - 1.827
        - 65.8
      - - 1.851
        - 72.9
      - - 1.875
        - 73.4
      - - 1.899
        - 74.0
      - - 1.924
        - 71.3
      - - 1.948
        - 72.6
      - - 1.974
        - 65.8
      - - 1.999
        - 64.7
      - - 2.025
        - 66.2
      - - 2.051
        - 65.6
      - - 2.077
        - 68.8
      - - 2.104
        - 65.0
      - - 2.131
        - 69.8
      - - 2.159
        - 65.6
      - - 2.187
        - 68.2
      - - 2.215
        - 65.9
      - - 2.243
        - 61.5
      - - 2.272
        - 57.1
      - - 2.302
        - 60.4
      - - 2.331
        - 67.9
      - - 2.392
        - 59.8
      - - 2.454
        - 71.1
      - - 2.486
        - 71.1
      - - 2.518
        - 73.8
      - - 2.583
        - 74.6
      - - 2.65
        - 76.0
      - - 2.719
        - 75.8
      - - 2.754
        - 83.1
      - - 2.79
        - 79.9
      - - 2.826
        - 87.0
      - - 2.862
        - 81.4
      - - 2.899
        - 80.2
      - - 2.937
        - 80.9
      - - 2.975
        - 84.5
      - - 3.052
        - 82.8
      - - 3.131
        - 79.4
      - - 3.213
        - 79.7
      - - 3.296
        - 78.5
      - - 3.382
        - 77.9
      - - 3.425
        - 85.3
      - - 3.469
        - 87.4
      - - 3.514
        - 88.5
      - - 3.56
        - 83.7
      - - 3.606
        - 90.7
      - - 3.652
        - 83.2
      - - 3.747
        - 86.8
      - - 3.844
        - 91.3
      - - 3.894
        - 91.2
      - - 3.944
        - 101.2
      - - 3.995
        - 95.5
      - - 4.047
        - 100.7
      - - 4.099
        - 96.9
      - - 4.152
        - 97.3
      - - 4.205
        - 100.3
      - - 4.26
        - 101.0
      - - 4.314
        - 101.1
      - - 4.37
        - 103.2
      - - 4.427
        - 99.8
      - - 4.484
        - 105.6
      - - 4.542
        - 102.4
      - - 4.6
        - 107.5
      - - 4.66
        - 102.8
      - - 4.72
        - 107.2
      - - 4.781
        - 109.6
      - - 4.842
        - 107.6
      - - 4.905
        - 111.8
      - - 4.968
        - 110.8
reproduce:
  command: python3 findings/code/pavo-nebula-dusty-star-hendrik/analyze.py
  files:
  - path: findings/code/pavo-nebula-dusty-star-hendrik/analyze.py
    label: Nebula brightness and kinematics (needs numpy)
  - path: findings/code/pavo-nebula-dusty-star-hendrik/decam_griz.csv
    label: Legacy Surveys cutouts in g, r, i, z
  - path: findings/code/pavo-nebula-dusty-star-hendrik/spherex_star.csv
    label: SPHEREx spectrum of the star
  - path: findings/code/pavo-nebula-dusty-star-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Legacy Surveys DR10 images, GALEX GR6/7 images, SPHEREx DR1 images, Gaia DR3.
credit:
  observed_by: Legacy Surveys, GALEX, SPHEREx, Gaia
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, in a search for ionized gas in 2,126 Legacy Surveys fields
data:
  survey: Legacy Surveys, GALEX, SPHEREx, Gaia
  release: DR10, GR6/7, DR1, DR3
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - Strasbourg-ESO and MASH planetary nebula catalogs
  - Chornay and Walton 2021 (central stars for the HASH nebulae)
  - NED
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex
  - web search
  result: The star is entry 241 in the R Coronae Borealis candidate list of Tisserand et al. (2020). No mention of the nebula found. SIMBAD and HASH could not be reached.
reported_to: not yet
---

## Plain-language summary
Thin veils of gas surround an orange star in the southern sky. The star is probably old, wrapped in warm dust, and races through the outskirts of the Milky Way. It probably lost its outer layers, or a companion did, as dying stars do. The star itself is too cool to make the gas glow. A small hot companion, such as a young white dwarf, could do it. Planetary nebulae around such old and fast stars are very rare.

## Evidence
- **Real nebula.** The same shell appears in the g, r and z images and independently in both GALEX bands.
- **Gas, not reflected light.** The nebula is brightest in r, about one magnitude fainter in g, and more than a magnitude fainter in i and z. This fits H alpha and [O III] emission.
- **The star.** Gaia lists weak H alpha emission. The SPHEREx spectrum shows a cool star that peaks near 1.6 micron, with a dip at 2.3 micron where carbon monoxide absorbs, and dust that takes over beyond 2.5 micron.
- **Steady dust.** NEOWISE shows only changes within 0.08 magnitudes between 2014 and 2024.
- **Motion.** The brightest edge of the shell lies northwest of the star, the direction in which the star moves. This may be gas running into the interstellar medium.

## What it could be
- **Planetary nebula around a binary:** the simplest explanation, with a hot white dwarf hidden next to the cool star, similar to a yellow symbiotic star.
- **Shell of a dying star:** possible for a star that has just left the giant branch, but then the source of ionization is missing.
- **Nova shell:** less likely at a size of more than one parsec.

## Limits
- There is no spectrum of the nebula or the star. The gas emission follows from colors.
- The star does not sit in the center of the shell. A chance alignment is not excluded.
- SIMBAD and the HASH catalog were offline during the check, so a known entry there is possible.

## Confidence
- **Real nebula:** very high.
- **Ionized gas:** high.
- **Belongs to the star:** likely.
- **Planetary nebula:** plausible, needs a spectrum.

## What would help
A long-slit spectrum through the star and the bright northwestern rim, covering 4800 to 6800 Angstrom, would settle the nature of the gas and show signs of a hot companion.
