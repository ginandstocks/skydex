---
id: recurrent-x-ray-outbursts-globular-cluster-m81-hendrik
name: Recurrent X-ray outbursts from a globular cluster in M81
short_description: Four outbursts in Swift data since 2009, black hole candidate
claim: The X-ray source in the M81 globular cluster H16 (CXO J095521.5+690639) went through at least four outbursts since 2009. In 624 Swift/XRT observations from 2005 to 2026 it is bright in the winters of 2009/10 and 2013/14, from autumn 2023 to autumn 2024 and in November 2025, and nearly invisible in between. An XMM-Newton spectrum of March 2024 fits a disk of 1.44 keV at about 1.8e39 erg/s. The source and an outburst of 1993 are known and a black hole was suggested in 2001. We found no report of the later outbursts.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- Globular star clusters
- Black holes
- X-ray transient sources
- Ultraluminous x-ray sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/recurrent-x-ray-outbursts-globular-cluster-m81-hendrik/swift-light-curve.webp
  cutouts:
  - src: findings/assets/recurrent-x-ray-outbursts-globular-cluster-m81-hendrik/swift-light-curve.webp
    label: Monthly Swift/XRT rates, dark and bright state
  - src: findings/assets/recurrent-x-ray-outbursts-globular-cluster-m81-hendrik/hubble-cluster.webp
    label: The globular cluster with Hubble, 15 arcsec wide
  - src: findings/assets/recurrent-x-ray-outbursts-globular-cluster-m81-hendrik/m81.webp
    label: Position in M81, SDSS, 15 arcmin wide
  cutout_label: Swift
  crosshair: false
  survey: auto
coords:
  ra_deg: 148.84137
  dec_deg: 69.11049
  epoch_mjd: 60400.0
identifiers:
- CXO J095521.5+690639
- NGC 3031:[IW2001] H16
- LSXPS J095521.9+690638
- WISEA J095521.91+690636.6
summary_rows:
- label: Outbursts
  value: 2009/10, 2013/14, 2023/24, 2025
  dim: Swift/XRT, own counts
- label: Highest monthly rate
  value: 23 per ks
  dim: March 2024, 0.5 to 7 keV
- label: Quiet level
  value: about 0.3 per ks
  dim: all months outside the outbursts
- label: Luminosity in outburst
  value: 1.6 to 1.9e39 erg/s
  dim: XMM-Newton, 21 March 2024, for 3.6 Mpc
- label: Host
  value: globular cluster H16 in M81
  dim: within 1 to 3 arcsec
viewer_data:
  export_pill: Swift
  plot:
    mode: scatter
    x_label: Year
    y_label: Photons per ks
    series:
    - label: Outburst months
      color: '#e08a3c'
      points:
      - - 2009.71
        - 6.61
      - - 2009.79
        - 4.09
      - - 2009.9
        - 6.76
      - - 2009.96
        - 8.85
      - - 2010.05
        - 14.53
      - - 2010.12
        - 14.2
      - - 2010.22
        - 2.12
      - - 2013.96
        - 6.38
      - - 2014.05
        - 3.81
      - - 2014.12
        - 2.23
      - - 2014.21
        - 1.95
      - - 2023.7
        - 4.4
      - - 2023.78
        - 5.84
      - - 2024.2
        - 23.42
      - - 2024.36
        - 13.55
      - - 2024.78
        - 4.12
      - - 2025.87
        - 4.54
    - label: Other months
      color: '#8d867c'
      points:
      - - 2005.3
        - 0.41
      - - 2005.65
        - 0.39
      - - 2006.48
        - 0.21
      - - 2006.88
        - 0.43
      - - 2007.1
        - -0.29
      - - 2008.03
        - 0.48
      - - 2008.96
        - -0.12
      - - 2009.23
        - 0.1
      - - 2009.29
        - 0.25
      - - 2009.37
        - 0.1
      - - 2009.46
        - 1.16
      - - 2009.53
        - 0.21
      - - 2009.63
        - 0.71
      - - 2010.28
        - 0.77
      - - 2010.36
        - -0.44
      - - 2010.48
        - -0.04
      - - 2010.54
        - 0.55
      - - 2010.62
        - 0.35
      - - 2010.7
        - 1.03
      - - 2010.79
        - 0.22
      - - 2010.89
        - 0.43
      - - 2010.96
        - 0.49
      - - 2011.04
        - 0.83
      - - 2011.13
        - -0.08
      - - 2011.23
        - 0.03
      - - 2011.69
        - 0.16
      - - 2011.9
        - 0.25
      - - 2011.96
        - 0.15
      - - 2012.05
        - 0.1
      - - 2012.11
        - 0.23
      - - 2012.22
        - 0.52
      - - 2012.28
        - 0.44
      - - 2012.37
        - 0.22
      - - 2012.88
        - 0.43
      - - 2012.93
        - -0.14
      - - 2013.38
        - 0.43
      - - 2013.47
        - 0.34
      - - 2013.55
        - -0.11
      - - 2013.63
        - 0.49
      - - 2013.7
        - 0.18
      - - 2013.8
        - 0.44
      - - 2013.9
        - 1.3
      - - 2014.28
        - 1.49
      - - 2014.38
        - 0.69
      - - 2014.47
        - 0.88
      - - 2014.5
        - 1.1
      - - 2015.3
        - 0.41
      - - 2015.38
        - 0.38
      - - 2015.76
        - 0.33
      - - 2016.8
        - -0.48
      - - 2017.45
        - 0.95
      - - 2018.5
        - 0.21
      - - 2018.52
        - 0.45
      - - 2021.31
        - -0.31
      - - 2021.37
        - -0.45
      - - 2022.29
        - 0.32
      - - 2022.38
        - 0.42
      - - 2022.45
        - 0.38
      - - 2022.55
        - 0.2
      - - 2022.64
        - 0.23
      - - 2022.7
        - 0.35
      - - 2022.82
        - 0.8
      - - 2022.86
        - 0.2
      - - 2022.97
        - -0.16
      - - 2023.04
        - -0.38
      - - 2023.14
        - 0.19
      - - 2023.2
        - 1.01
      - - 2024.69
        - 3.04
      - - 2025.22
        - 0.34
reproduce:
  command: python3 findings/code/recurrent-x-ray-outbursts-globular-cluster-m81-hendrik/light_curve.py
  files:
  - path: findings/code/recurrent-x-ray-outbursts-globular-cluster-m81-hendrik/light_curve.py
    label: Monthly rates
  - path: findings/code/recurrent-x-ray-outbursts-globular-cluster-m81-hendrik/swift_counts.csv
    label: Photon counts of 624 observations
  repo: null
  data_inputs: Public Swift/XRT photon-counting event files around M81 from HEASARC, 2005 to 2026.
credit:
  observed_by: Neil Gehrels Swift Observatory, XMM-Newton, Chandra
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event files
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: Swift/XRT
  release: HEASARC public archive
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main, by position and name
  - OpenAlex
  - arXiv
  - NED
  result: Ghosh et al. 2001 (arXiv astro-ph/0110330) describe the source, its outburst of 1993 and the possible black hole. The transient Swift J095520.7+690401 of Brightman et al. 2023 (arXiv 2305.01693) lies 2.6 arcmin away and the flaring source M81F4 (arXiv 2610.23339) 3.3 arcmin away, both are different objects. No report of the outbursts since 2009 found. SIMBAD and the Astronomer's Telegram could not be checked.
reported_to: not yet
---

## Plain-language summary
A globular cluster in the galaxy M81 holds a very dense object that pulls gas from a companion star. Most of the time it is barely visible. Every few years a large amount of gas falls in, and the object shines brightly in X-rays for months. It gets brighter than an ordinary neutron star usually can, which points to a black hole. Securely known black holes in globular clusters are rare.

## Evidence
Photons were counted within 18 arcsec of the source and compared with a ring around it. Output of light_curve.py:
- 624 observations, 738 ks
- 2009.71: 50 photons, 2.3 expected, 6.6 +- 1.0 per ks
- 2009.79: 50 photons, 3.2 expected, 4.1 +- 0.6 per ks
- 2009.90: 39 photons, 2.1 expected, 6.8 +- 1.1 per ks
- 2009.96: 94 photons, 3.2 expected, 8.8 +- 0.9 per ks
- 2010.05: 150 photons, 4.9 expected, 14.5 +- 1.2 per ks
- 2010.12: 83 photons, 1.7 expected, 14.2 +- 1.6 per ks
- 2010.22: 41 photons, 4.5 expected, 2.1 +- 0.4 per ks
- 2013.97: 44 photons, 3.0 expected, 6.4 +- 1.0 per ks
- 2014.05: 22 photons, 1.5 expected, 3.8 +- 0.9 per ks
- 2014.12: 14 photons, 1.7 expected, 2.2 +- 0.7 per ks
- 2014.21: 11 photons, 0.9 expected, 2.0 +- 0.6 per ks
- 2023.70: 12 photons, 0.8 expected, 4.4 +- 1.4 per ks
- 2023.78: 12 photons, 0.8 expected, 5.8 +- 1.8 per ks
- 2024.20: 56 photons, 1.3 expected, 23.4 +- 3.2 per ks
- 2024.36: 135 photons, 7.2 expected, 13.5 +- 1.2 per ks
- 2024.78: 10 photons, 0.9 expected, 4.1 +- 1.4 per ks
- 2025.87: 16 photons, 2.6 expected, 4.5 +- 1.4 per ks
- All other months: 328 photons, 157 expected, 0.32 per ks in 540 ks

- **Host.** The Chandra position falls on the cluster H16, which is clearly resolved by Hubble.
- **Spectrum.** The XMM-Newton spectrum of 21 March 2024 fits a multicolor disk of 1.44 keV (chi2 34 for 35 degrees of freedom). A power law fits worse (117 for 35).
- **Another satellite.** XMM-Newton also saw the source at 6e38 erg/s on 18 March 2020, between the Swift campaigns.

## Limits
- Swift observed M81 irregularly. Outbursts between 2015 and 2022 may be missing, and the lengths are uncertain.
- The aperture of 18 arcsec could hold more than one source. Several sources in the same cluster are possible.
- A neutron star is not ruled out. No pulsations were found between 0.05 and 6.8 Hz, with sensitivity only to amplitudes above 12 percent.

## Confidence
- **Real outbursts:** very high.
- **Origin in the globular cluster:** high.
- **Black hole:** possible.

## What would help now
A long X-ray observation in the next outburst, and a radio observation at the same time to weigh the object.
