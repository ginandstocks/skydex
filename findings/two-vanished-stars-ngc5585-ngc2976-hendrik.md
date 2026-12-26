---
id: two-vanished-stars-ngc5585-ngc2976-hendrik
name: 'Two stars that nearly vanished in visible light: NGC 5585 and NGC 2976'
batch_count: 2
short_description: A luminous star in NGC 5585 left only a red trace, and a star in NGC 2976 faded to an eighth in red light
claim: Two stars in nearby galaxies have nearly disappeared. NGC5585-V1 (RA 215.00873, Dec +56.75290) was present in u, g, r, i and z from 2003 to 2008; by 2010-2014 it was gone in g, and in 2017 about one sixth of its r light was left. NGC2976-V1 (RA 146.81117, Dec +67.94429) was present from 2005 to December 2022 and had only about 10 to 16% of its r light left in February 2025. Euclid images from October 2024 already show the drop, but a red source shines at the same place in the near infrared, so this star may be hidden by dust, or a red neighbour was there all along. No bright outburst was seen in either case. For NGC 5585 collapse to a black hole, new dust and the end of a long bright phase all remain possible.
claim_type: new discovery
status: candidate
kind: disappearing-star-candidate
uat:
- Massive stars
- Supergiant stars
- Stellar evolution
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/two-vanished-stars-ngc5585-ngc2976-hendrik/ngc5585_r_2008_2.webp
  cutouts:
  - src: findings/assets/two-vanished-stars-ngc5585-ngc2976-hendrik/ngc5585_r_2008_2.webp
    label: NGC 5585 star, r, 2008, CFHT, 15 arcsec wide, star at the centre (N up, E left)
  - src: findings/assets/two-vanished-stars-ngc5585-ngc2976-hendrik/ngc5585_r_2017_2.webp
    label: NGC 5585 star, r, 2017, CFHT, 15 arcsec wide, star at the centre (N up, E left)
  - src: findings/assets/two-vanished-stars-ngc5585-ngc2976-hendrik/ngc2976_r_2014_4.webp
    label: NGC 2976 star, r, 2014, CFHT, 15 arcsec wide, star at the centre (N up, E left)
  - src: findings/assets/two-vanished-stars-ngc5585-ngc2976-hendrik/ngc2976_r_2025_2.webp
    label: NGC 2976 star, r, February 2025, CFHT, 15 arcsec wide, star at the centre (N up, E left)
  - src: findings/assets/two-vanished-stars-ngc5585-ngc2976-hendrik/ngc2976_euclid_vis.webp
    label: NGC 2976 star, Euclid visible light, October 2024, 15 arcsec wide, star position at the centre (N up, E left)
  - src: findings/assets/two-vanished-stars-ngc5585-ngc2976-hendrik/ngc2976_euclid_rh.webp
    label: NGC 2976 star, Euclid near infrared (H), October 2024, 15 arcsec wide, star position at the centre (N up, E left)
  cutout_label: NGC 5585 star, r, 2008, CFHT, 15 arcsec wide, star at the centre (N up, E left)
  crosshair: false
  fov_arcsec: 15
  survey: auto
coords:
  ra_deg: 215.00873
  dec_deg: 56.7529
  epoch_mjd: null
identifiers:
- NGC5585-V1
- NGC2976-V1
summary_rows:
- label: NGC 5585, g
  value: 8.2 ± 0.3 to -0.04 ± 0.25 µJy
  dim: 2005 to about 2016
- label: NGC 5585, r
  value: 7.5 ± 1.4 to 1.0 ± 0.15 µJy
  dim: 2008 to 2017, a red remnant stays
- label: NGC 5585, before
  value: about 130,000 to 400,000 suns
  dim: 7 Mpc assumed, depends on temperature and dust
- label: NGC 2976, r
  value: 8.5 ± 0.7 to 0.8 ± 0.6 µJy
  dim: 2014 to February 2025, two frames from two nights
- label: NGC 2976, Euclid October 2024
  value: visible 0.30, Y 0.81, H 2.1
  dim: brightness relative to the star 2.3 arcsec north; before the drop 0.86 to 0.88 in r and 0.92 to 0.99 in i
- label: NGC 2976, before
  value: about 20,000 to 35,000 suns
  dim: if it belongs to the galaxy
- label: not done
  value: no Hubble or Webb image of either position was used
  dim: no image of NGC2976-V1 after February 2025 that is deep enough
viewer_data:
  export_pill: 2 vanished stars
  plot:
    mode: timeseries
    x_label: Year
    y_label: Flux (µJy)
    series:
    - label: NGC5585-V1 g
      color: '#2f8f5b'
      style: points
      points:
      - - 2003.0
        - 8.8
        - 0.5
      - - 2005.5
        - 8.2
        - 0.3
      - - 2012.0
        - 0.8
        - 0.7
      - - 2016.5
        - -0.04
        - 0.25
    - label: NGC5585-V1 r
      color: '#c8432b'
      style: points
      points:
      - - 2003.0
        - 7.1
        - 0.6
      - - 2005.5
        - 6.1
        - 0.7
      - - 2008.2
        - 7.5
        - 1.4
      - - 2012.0
        - 3.1
        - 0.7
      - - 2016.5
        - 1.25
        - 0.27
      - - 2017.2
        - 1.0
        - 0.15
    - label: NGC5585-V1 z
      color: '#7a5fc0'
      style: points
      points:
      - - 2007.3
        - 5.8
        - 0.2
      - - 2012.0
        - 4.8
        - 1.0
      - - 2016.5
        - 3.55
        - 0.31
    - label: NGC2976-V1 r
      color: '#b7791f'
      style: points
      points:
      - - 2005.8
        - 7.2
        - 0.7
      - - 2005.9
        - 6.4
        - 0.5
      - - 2014.4
        - 8.5
        - 0.7
      - - 2016.5
        - 6.1
        - 0.5
      - - 2022.1
        - 5.0
        - 0.5
      - - 2025.16
        - 0.8
        - 0.6
    - label: NGC2976-V1 i
      color: '#8a6d5a'
      style: points
      points:
      - - 2022.2
        - 8.7
        - 0.6
      - - 2022.95
        - 10.2
        - 0.9
reproduce:
  command: python3 findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/analyze.py
  files:
  - path: findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/analyze.py
    label: Prints the change per band and the second measurement
  - path: findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/photometry.csv
    label: All fluxes used
  - path: findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/catalog.csv
    label: The two stars
  - path: findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/README.md
    label: What each file contains
  - path: findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/pipeline/cfht_check.py
    label: Second measurement from public CFHT frames
  - path: findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/pipeline/frames.csv
    label: List of the frames
  - path: findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/pipeline/cfht_relative.csv
    label: Output of cfht_check.py
  - path: findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/pipeline/ngc2976_vs_neighbour.csv
    label: NGC 2976 star relative to its neighbour, CFHT and Euclid
  repo: null
  data_inputs: CFHT MegaCam (CADC), Euclid DR1, SDSS, Pan-STARRS and Legacy Surveys images.
credit:
  observed_by: CFHT, Euclid, SDSS, Pan-STARRS and Legacy Surveys teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival images
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: CFHT MegaCam; Euclid; SDSS; Pan-STARRS; Legacy Surveys
  release: Euclid DR1; other public archives, December 2026
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main and pull requests
  - Rochester supernova list
  - NED
  - AAVSO VSX (mirror copy, not up to date)
  - ALeRCE (ZTF alerts)
  - web search
  result: No report of either star vanishing was found. NED lists a Spitzer source, SSTSL2 J094714.74+675638.7, within an arcsecond of NGC2976-V1. TNS and SIMBAD could not be reached.
reported_to: not yet
---

## Plain-language summary
Massive stars usually end in a bright supernova. Some may collapse to a black hole without one, and the star is then simply gone. We compared old and new images of 28 nearby galaxies, about 262,000 sources in all, and found two stars that were there for years and then disappeared. One left a faint red trace. The other dropped between December 2022 and October 2024. The Euclid telescope still sees a bright source there in the infrared, so it may be hidden behind dust, or the infrared source is a neighbour.

## Evidence
- **NGC5585-V1.** SDSS and CFHT show it from 2003 to 2008. Pan-STARRS, the Legacy Surveys and CFHT 2017 show it missing or much fainter. Neighbouring stars and the gas nebula 5.5 arcsec away do not change.
- **NGC2976-V1.** CFHT shows it in 2005, 2014 and 2022. In February 2025 it is missing in two frames from 26 and 28 February, while the stars just north and south of it are still there. Artificial stars of its old brightness were recovered there in 97 to 100% of the tests.
- **NGC2976-V1 in Euclid.** After aligning all images on the field stars, the old position falls on a red source to about 0.1 arcsec. Relative to the star 2.3 arcsec north, it had 0.86 to 0.88 of the light in r and 0.92 to 0.99 in i until 2022. In October 2024 it had 0.30 in the wide visible filter, 0.81 in Y and 2.1 in H.
- **Second measurement.** A separate script on the CFHT frames gives 0.17 of the 2005 r flux for NGC5585-V1 in 2017. NGC2976-V1 drops from 1.39 (2014 and 2022) to 0.23, relative to 2005. Similar stars do not fade.

## Measured
| Star | Year | Band | Flux (µJy) |
|---|---|---|---|
| NGC5585-V1 | 2003 / 2005.5 | g | 8.8 ± 0.5 / 8.2 ± 0.3 |
| NGC5585-V1 | 2010-14 / about 2016 | g | 0.8 ± 0.7 / -0.04 ± 0.25 |
| NGC5585-V1 | 2005.5 / 2008.2 | r | 6.1 ± 0.7 / 7.5 ± 1.4 |
| NGC5585-V1 | 2010-14 / 2017.2 | r | 3.1 ± 0.7 / 1.0 ± 0.15 |
| NGC5585-V1 | 2007.3 / about 2016 | z | 5.8 ± 0.2 / 3.55 ± 0.31 |
| NGC2976-V1 | 2005.8 / 2014.4 | r | 7.2 ± 0.7 / 8.5 ± 0.7 |
| NGC2976-V1 | 2022.1 / 2025.16 | r | 5.0 ± 0.5 / 0.8 ± 0.6 |
| NGC2976-V1 | 2022.2 / 2022.95 | i | 8.7 ± 0.6 / 10.2 ± 0.9 |

## Inferred
- **NGC5585-V1** was probably a luminous blue or white star. The red remnant may be the cooled star, dust or a red companion.
- **NGC2976-V1** has the colours of a yellow supergiant if it belongs to the galaxy. The drop is strongest in blue and red light and the infrared source remains, which fits new dust, but also a red neighbour that outlived the star.

## Limits
- The red source at NGC2976-V1 could also be an unrelated neighbour that was always there: NED lists a Spitzer source within an arcsecond. No sharp infrared image from before the drop was compared. The late r measurement comes from one month. Two more frames from that month were left out because a chip gap falls on or near the star. It could also be a foreground star.
- NGC5585-V1 may be a luminous blue variable whose long bright phase ended. No good images exist from 2009, so a short outburst then would have been missed.
- The g flux of NGC5585-V1 in June 2008 is uncertain: one method finds half the earlier value, the other 76 to 85%.
- In a reversed search, new stars are as common as vanished ones. The number of cases alone proves nothing.

## Confidence
Judgment calls, not computed probabilities.
- **NGC5585-V1 faded strongly and stayed faint:** very high.
- **NGC2976-V1 dropped strongly in visible light:** very high.
- **The infrared source is the same star behind dust:** open.
- **Either star collapsed to a black hole:** open.

## Open questions
- **NGC 2976:** a new infrared image shows whether the red source changes, a new r image whether the star returns.
- **NGC 5585:** Hubble or Webb could show what the red remnant is.

## Reproduce
- `python3 findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/analyze.py` prints the changes.
- `python3 findings/code/two-vanished-stars-ngc5585-ngc2976-hendrik/pipeline/cfht_check.py` repeats the CFHT measurement from the public archive.

## Corrections
- None yet.
