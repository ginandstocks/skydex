---
id: three-white-dwarfs-minute-spin-periods-hendrik
name: Three white dwarfs with spin periods of 5, 34 and 56 minutes
short_description: Two intermediate polar candidates and one massive single white dwarf
claim: TESS and ZTF data show spin signals of three white dwarfs for which we found no published spin period. J2059+4301 (SWIFT J2059.6+4301A) repeats every 160.68 s in four of four TESS sectors, most likely two pulses per spin of 321.36 s. MGAB-V253 shows five frequencies that fit one spin of 3374 s (56.2 min) in its known orbit of 86.2 min, similar to EX Hydrae. The hot and massive helium-atmosphere white dwarf J2320-1757 repeats every 2043.34 s (34.1 min) in ZTF data of seven years.
claim_type: archival candidate
status: candidate
kind: stellar-variability
batch_count: 3
uat:
- White dwarf stars
- DQ Herculis stars
- Cataclysmic variable stars
- Stellar rotation
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/three-white-dwarfs-minute-spin-periods-hendrik/power-and-folded-light.webp
  cutouts:
  - src: findings/assets/three-white-dwarfs-minute-spin-periods-hendrik/power-and-folded-light.webp
    label: Power spectra and folded light of the three stars
  - src: findings/assets/three-white-dwarfs-minute-spin-periods-hendrik/j2059-field.webp
    label: J2059+4301 (lower star in the circle), Pan-STARRS, 40 arcsec wide
  cutout_label: TESS
  crosshair: false
  survey: auto
coords:
  ra_deg: 314.8154
  dec_deg: 43.0187
  epoch_mjd: 60400.0
identifiers:
- SWIFT J2059.6+4301A
- ZTF18abjwsby
- TIC 1973288530
- Gaia DR3 2161857567809570176
- MGAB-V253
- TIC 874383420
- Gaia DR3 5463274408550748160
- WDJ232029.82-175734.43
- TIC 2052217418
- Gaia DR3 2405493294227579392
summary_rows:
- label: J2059+4301
  value: 160.680 s, spin likely 321.36 s
  dim: 314.8154 +43.0187, G 18.3
- label: MGAB-V253
  value: spin 3374 s (56.2 min)
  dim: 148.2491 -31.0462, G 17.2, orbit 86.2 min
- label: J2320-1757
  value: 2043.34 s (34.1 min)
  dim: 350.1243 -17.9596, G 18.1, about 220 pc
viewer_data:
  export_pill: TESS, ZTF
  plot:
    mode: line
    x_label: Rotation phase
    y_label: Relative brightness (%)
    series:
    - label: J2320-1757, 34 min
      color: '#e08a3c'
      points:
      - - 0.031
        - -12.15
      - - 0.094
        - -7.32
      - - 0.156
        - -1.45
      - - 0.219
        - 1.68
      - - 0.281
        - 2.52
      - - 0.344
        - 2.29
      - - 0.406
        - 2.82
      - - 0.469
        - 3.16
      - - 0.531
        - 1.77
      - - 0.594
        - 1.88
      - - 0.656
        - 2.74
      - - 0.719
        - 3.29
      - - 0.781
        - 0.68
      - - 0.844
        - -1.04
      - - 0.906
        - -4.97
      - - 0.969
        - -10.28
    - label: MGAB-V253, 56 min
      color: '#8d867c'
      points:
      - - 0.025
        - -3.45
      - - 0.075
        - -2.89
      - - 0.125
        - -1.43
      - - 0.175
        - 0.62
      - - 0.225
        - 2.17
      - - 0.275
        - 2.53
      - - 0.325
        - 1.1
      - - 0.375
        - -1.6
      - - 0.425
        - -3.36
      - - 0.475
        - -4.18
      - - 0.525
        - -3.79
      - - 0.575
        - -1.72
      - - 0.625
        - 1.13
      - - 0.675
        - 3.95
      - - 0.725
        - 5.09
      - - 0.775
        - 5.04
      - - 0.825
        - 3.72
      - - 0.875
        - 1.13
      - - 0.925
        - -1.26
      - - 0.975
        - -2.83
reproduce:
  command: python3 findings/code/three-white-dwarfs-minute-spin-periods-hendrik/periods.py
  files:
  - path: findings/code/three-white-dwarfs-minute-spin-periods-hendrik/periods.py
    label: All three periods
  - path: findings/code/three-white-dwarfs-minute-spin-periods-hendrik/j2059_sums.csv
    label: J2059+4301, TESS Fourier sums per half day
  - path: findings/code/three-white-dwarfs-minute-spin-periods-hendrik/mgab_v253.csv
    label: MGAB-V253, TESS light curve in 5 min bins
  - path: findings/code/three-white-dwarfs-minute-spin-periods-hendrik/j2320_ztf.csv
    label: J2320-1757, ZTF magnitudes
  repo: null
  data_inputs: Public TESS 20 s and 120 s light curves from MAST and ZTF light curves from IRSA.
credit:
  observed_by: TESS (NASA), Zwicky Transient Facility
  measured_by: Hendrik (@Ginandstocks) with Claude, from public light curves
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: TESS, ZTF
  release: public archives, December 2026
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main, by position
  - VSX
  - OpenAlex, by names
  - arXiv
  result: All three stars are cataloged. J2059+4301 is a known cataclysmic variable with hard X-rays (arXiv 2003.07199), listed in VSX without a period, and a magnetic white dwarf was suspected from its spectrum (arXiv 2007.12609). For MGAB-V253 the orbit is known, and Thorstensen et al. 2025 (arXiv 2511.12762) list signals at 25.60 and 26.72 cycles per day without an explanation and discuss a negative superhump. J2320-1757 is in VSX only as a white dwarf. No spin period found for any of them. SIMBAD could not be checked.
reported_to: not yet
---

## Plain-language summary
White dwarfs are the burnt-out cores of stars like the Sun, about as heavy as the Sun and as small as Earth. Most of them take hours or days for one rotation. These three need only minutes. Two probably pull gas from a companion onto their magnetic poles, which makes them blink like a lighthouse. The third is alone, very hot and unusually heavy. It may be the product of two merged stars.

## Evidence
Output of periods.py:
- J2059+4301, TESS sectors 75, 76, 82 and 83
- days 3340 to 3395, 160 s signal: power 49 at 160.6800 s
- days 3340 to 3395, 321 s signal: power 18 at 321.3660 s
- days 3533 to 3584, 160 s signal: power 60 at 160.6803 s
- days 3533 to 3584, 321 s signal: power 15 at 321.3624 s
- MGAB-V253, orbit of 16.7003 cycles per day and 12 harmonics removed
- sector 62: 2 spin 51.217 (power 454), spin 25.609 (power 85), spin - orbit 8.901 (power 21), 2 (spin - orbit) 17.820 (power 204), 3 (spin - orbit) 26.714 (power 4)
- sector 89: 2 spin 51.219 (power 22), spin 25.549 (power 2), spin - orbit 8.909 (power 87), 2 (spin - orbit) 17.814 (power 616), 3 (spin - orbit) 26.720 (power 43)
- sector 99: 2 spin 51.217 (power 308), spin 25.609 (power 96), spin - orbit 8.903 (power 9), 2 (spin - orbit) 17.814 (power 697), 3 (spin - orbit) 26.686 (power 0)
- J2320-1757, 761 ZTF points: power 101 at 2043.339 s, highest apart from daily aliases 34

- **J2059+4301.** The period did not change between spring and autumn 2024.
- **MGAB-V253.** The spin, twice the spin and three beats between spin and orbit all follow from one single frequency.
- **J2320-1757.** ZTF finds the period without prior knowledge. The star dims once per rotation by about 13 percent.

## Limits
- **J2059+4301:** only TESS shows the signal so far. XMM-Newton and NuSTAR data of July 2022 do not show it, with an amplitude limit of about 14 percent. A neighbor lies 1.2 arcsec away. The orbital period is unknown.
- **MGAB-V253:** a superhump with combination frequencies is not fully excluded. No X-ray pulse has been measured.
- **J2320-1757:** a spectrum that shows a magnetic field is missing. The mass and temperature come from catalogs.

## Confidence
- **Real periodic signals:** very high.
- **Rotation as the cause:** likely for all three.

## What would help now
Fast photometry of J2059+4301 with a larger telescope, an X-ray observation of MGAB-V253, and a spectrum of J2320-1757.
