---
id: gas-around-seven-hot-stars-hendrik
name: 'Gas around seven hot stars: four nebulae, one oxygen trail, two bow shocks'
batch_count: 7
short_description: Nebula at symbiotic star V3929 Sgr, oxygen trail behind GD 300, three more nebulae, two bow shocks
claim: Seven hot stars show glowing gas or warm dust that was not found in the catalogs that could be reached. V3929 Sgr has a bent chain of H-alpha knots, where a 1999 search reported no nebula. The fast subdwarf GD 300 has an [O III] trail opposite to its motion, confirmed with SDSS spectra. KUV 03459+0037, WDJ2238+6400 and KPD 0553+1755 light up gas around them. BD+14 3763 and BD+63 1907 have 22 micron bow shocks. Origin and ownership of the gas are not proven.
claim_type: new discovery
status: candidate
kind: nebula-candidates
uat:
- Emission nebulae
- Stellar bow shocks
- Symbiotic binary stars
- White dwarf stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/gas-around-seven-hot-stars-hendrik/v3929.webp
  cutouts:
  - src: findings/assets/gas-around-seven-hot-stars-hendrik/v3929.webp
    label: 'V3929 Sgr: VPHAS+ H-alpha minus r, 76 by 140 arcsec, star at the right edge, north up, east left'
  - src: findings/assets/gas-around-seven-hot-stars-hendrik/wd2238.webp
    label: 'WDJ2238+6400: IPHAS H-alpha minus r, lit cloud edge south of the star, 8 arcmin wide, north up'
  - src: findings/assets/gas-around-seven-hot-stars-hendrik/bd63.webp
    label: 'BD+63 1907: WISE 22 micron, 6 arcmin wide, star at the centre, north up'
  - src: findings/assets/gas-around-seven-hot-stars-hendrik/bd14.webp
    label: 'BD+14 3763: WISE 22 micron, 6 arcmin wide, star at the centre; the round source to the west is unrelated'
  cutout_label: 'V3929 Sgr: VPHAS+ H-alpha minus r, 76 by 140 arcsec, star at the right edge, north up, east left'
  crosshair: false
  fov_arcsec: 140
  survey: auto
coords:
  ra_deg: 275.24528
  dec_deg: -26.80715
  epoch_mjd: null
identifiers:
- V3929 Sgr
- GD 300
- KUV 03459+0037
- WDJ2238+6400
- KPD 0553+1755
- BD+14 3763
- BD+63 1907
summary_rows:
- label: V3929 Sgr
  value: bent chain of H-alpha knots out to 56 arcsec
  dim: 275.2453 -26.8072
- label: GD 300
  value: '[O III] trail of about 22 arcmin opposite to the motion'
  dim: 148.8306 +51.6160
- label: KUV 03459+0037
  value: '[O III] bubble about 20 arcmin wide'
  dim: 57.1306 +0.7712
- label: WDJ2238+6400
  value: lit cloud edge 1 to 2 arcmin south of the star
  dim: 339.5480 +64.0004
- label: KPD 0553+1755
  value: nebula about 15 arcmin wide with two arcs
  dim: 89.0097 +17.9370
- label: BD+14 3763
  value: 22 micron arc, star moves at 41 km/s
  dim: 285.9055 +14.9401
- label: BD+63 1907
  value: 22 micron arc, star moves at 57 km/s
  dim: 344.1101 +64.4650
viewer_data:
  export_pill: '[O III] around KUV 03459+0037 in SDSS spectra'
  plot:
    mode: timeseries
    x_label: Distance from the star (arcmin)
    y_label: Mean [O III] 5007 flux (1e-17 erg/s/cm2)
    series:
    - label: KUV 03459+0037
      color: '#c8432b'
      style: points
      points:
      - - 5
        - 5.56
        - 0.34
      - - 12.5
        - 1.71
        - 0.17
      - - 23
        - 0.4
        - 0.2
      - - 45
        - -0.11
        - 0.06
reproduce:
  command: python3 findings/code/gas-around-seven-hot-stars-hendrik/analyze.py
  files:
  - path: findings/code/gas-around-seven-hot-stars-hendrik/analyze.py
    label: Stacks the line fluxes (needs numpy)
  - path: findings/code/gas-around-seven-hot-stars-hendrik/sdss_fibres.csv
    label: Line flux per SDSS spectrum
  - path: findings/code/gas-around-seven-hot-stars-hendrik/catalog.csv
    label: Machine-readable list
  - path: findings/code/gas-around-seven-hot-stars-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: SDSS DR17 spectra, VPHAS+ DR4, IPHAS DR2, AllWISE and Northern Sky Narrowband Survey images.
credit:
  observed_by: SDSS, VPHAS+, IPHAS and WISE teams; Northern Sky Narrowband Survey (S. Ziegenbalg)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: SDSS; VPHAS+; IPHAS; WISE
  release: SDSS DR17; VPHAS+ DR4; IPHAS DR2; AllWISE
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main and pull requests, by position
  - HASH extract
  - list of 586 amateur nebula candidates
  - Corradi et al. 1999
  - Kobulnicky 2016/2017/2019
  - Milky Way Project DR2
  - E-BOSS
  - arXiv and web search
  result: None of the seven was found. BD+63 1907 is a row in the scan table of gaia-dr4-runaway-bow-shocks, not flagged there as a bow shock. SIMBAD and the HASH website could not be reached.
reported_to: not yet
---

## Plain-language summary
Very hot stars can make the gas around them glow. V3929 Sgr is a red giant with a hot companion, and a chain of glowing knots curves around it. GD 300 races through the Milky Way at about 360 km/s and leaves a trail of glowing oxygen behind it. Two fast giants push up arcs of warm dust, like water in front of a ship.

## Evidence
- **V3929 Sgr.** The chain is in two VPHAS+ exposures on different detectors at about 20 sigma each, and faintly on an old photographic plate.
- **GD 300.** SDSS spectra of unrelated objects in the direction of the trail contain [O III] at 8.3 and 4.4 sigma. The other three directions contain none.
- **KUV 03459+0037.** The [O III] light in SDSS spectra falls with distance from the star and is gone beyond 30 arcmin.
- **WDJ2238+6400 and KPD 0553+1755.** Both nebulae are in three narrow-band filters and in IPHAS H-alpha.
- **Bow shocks.** In both cases the 22 micron arc lies on the side the star is moving to.

## Measured
Mean line flux per SDSS spectrum in 1e-17 erg/s/cm².

| Field | Region | Spectra | [O III] 5007 | [O III] 4959 |
|---|---|---|---|---|
| KUV 03459+0037 | 0 to 9 arcmin | 28 | 5.56 ± 0.34 (16.6 sigma) | 1.03 ± 0.34 (3.1 sigma) |
| KUV 03459+0037 | 9 to 16 arcmin | 83 | 1.71 ± 0.17 (10.3 sigma) | 0.38 ± 0.17 (2.3 sigma) |
| KUV 03459+0037 | 16 to 30 arcmin | 63 | 0.40 ± 0.20 (2.0 sigma) | -0.58 ± 0.20 (-2.9 sigma) |
| KUV 03459+0037 | 30 to 60 arcmin | 223 | -0.11 ± 0.06 (-2.0 sigma) | -0.16 ± 0.06 (-2.8 sigma) |
| GD 300 | trail, position angle 7 to 97 | 58 | 1.25 ± 0.15 (8.3 sigma) | 0.66 ± 0.15 (4.4 sigma) |
| GD 300 | position angle 97 to 187 | 71 | -0.33 ± 0.15 (-2.3 sigma) | 0.01 ± 0.15 (0.1 sigma) |
| GD 300 | position angle 187 to 277 | 60 | -0.60 ± 0.14 (-4.2 sigma) | -0.00 ± 0.14 (-0.0 sigma) |
| GD 300 | position angle 277 to 7 | 62 | -0.03 ± 0.14 (-0.2 sigma) | 0.18 ± 0.14 (1.3 sigma) |
| GD 300 | beyond 24 arcmin | 146 | -0.33 ± 0.09 (-3.5 sigma) | -0.17 ± 0.09 (-1.8 sigma) |

## Inferred
- **V3929 Sgr:** either material thrown out earlier or older gas that is now lit up.
- **GD 300:** gas ionized by the passing star that still glows. The whole trail corresponds to about 11,000 years of motion.
- **The three other nebulae** are probably interstellar gas, not ejected shells.

## Limits
- The quoted errors are statistical. Empty directions around GD 300 scatter down to -4 sigma, so the true uncertainty is larger.
- V3929 Sgr itself is listed as a nebula in old catalogs (Hen 2-390) because of its emission lines. The extended chain is not described there.
- None of the nebulae has its own spectrum with a velocity.
- GD 300: a chance alignment with an unrelated gas filament is not excluded.
- KPD 0553+1755: that the star belongs to the nebula rests on position and motion only.
- BD+14 3763: the arc fits the motion at 22 micron, but is 60 degrees off at 12 micron.
- The [O III] images come from the Northern Sky Narrowband Survey and are not included here because of their license.

## Confidence
Judgment calls, not computed probabilities.
- **The gas and dust are real:** very high, GD 300 high.
- **They belong to the stars:** high for KUV 03459+0037, WDJ2238+6400 and the bow shocks, medium for the others.
- **They are new:** medium, because SIMBAD and HASH could not be checked.

## Open questions
- **Spectra** of the V3929 Sgr knots would show whether they are moving away from the star.
- **Velocities along the GD 300 trail** would test whether it belongs to the star.

## Reproduce
- `python3 findings/code/gas-around-seven-hot-stars-hendrik/analyze.py` prints the table above.

## Corrections
- None yet.
