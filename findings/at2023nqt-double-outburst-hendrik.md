---
id: at2023nqt-double-outburst-hendrik
name: 'AT 2023nqt: two outbursts five months apart at the same position'
short_description: Faint outburst in July 2023, slow rise from September, then a five times brighter outburst in December 2023
claim: AT 2023nqt, reported in July 2023, was the first of two outbursts at the same position. It faded within six weeks, brightened slowly again from September and reached a much brighter second outburst by 17 December 2023, at an r-band absolute magnitude near -18.6. The two positions agree within 0.1 arcsec. This looks like activity of a massive star months before it exploded, but no spectrum confirms that.
claim_type: new analysis of a known object
status: candidate
kind: transient-candidate
uat:
- Supernovae
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/at2023nqt-double-outburst-hendrik/host.webp
  cutouts:
  - src: findings/assets/at2023nqt-double-outburst-hendrik/host.webp
    label: Legacy Survey color image of the host galaxy, 21 arcsec wide, north up, east left
  - src: findings/assets/at2023nqt-double-outburst-hendrik/before.webp
    label: ZTF r band difference image, April to July 2023, before the first outburst, 41 arcsec wide
  - src: findings/assets/at2023nqt-double-outburst-hendrik/first.webp
    label: ZTF r band difference image, July 2023, first outburst, 41 arcsec wide
  - src: findings/assets/at2023nqt-double-outburst-hendrik/between.webp
    label: ZTF r band difference image, August to September 2023, fading, 41 arcsec wide
  - src: findings/assets/at2023nqt-double-outburst-hendrik/second.webp
    label: ZTF r band difference image, December 2023 and January 2024, second outburst, 41 arcsec wide
  cutout_label: Legacy Survey color image of the host galaxy, 21 arcsec wide, north up, east left
  crosshair: false
  fov_arcsec: 21
  survey: auto
coords:
  ra_deg: 240.03081
  dec_deg: 11.07568
  epoch_mjd: 60147.27
identifiers:
- AT 2023nqt
- ZTF23aatfyci
summary_rows:
- label: First outburst
  value: July 2023
  dim: r = 19.4 to 19.5 mag
- label: Second outburst
  value: December 2023
  dim: r = 17.7 to 17.9 mag
- label: Between them
  value: never fully gone
  dim: slow rise from September
- label: Host galaxy
  value: z = 0.0416
  dim: DESI
viewer_data:
  export_pill: ZTF difference flux
  plot:
    mode: timeseries
    x_label: MJD
    y_label: Flux (microjansky)
    series:
    - label: r
      color: '#c8432b'
      style: points
      points:
      - - 60051.42
        - 6.0
      - - 60053.44
        - 5.3
      - - 60055.4
        - 6.3
      - - 60057.43
        - 8.7
      - - 60061.46
        - 9.4
      - - 60063.4
        - 7.4
      - - 60067.37
        - 16.9
      - - 60075.33
        - 7.7
      - - 60078.4
        - 7.5
      - - 60082.34
        - 4.7
      - - 60084.38
        - 2.2
      - - 60085.42
        - 11.9
      - - 60086.34
        - 6.4
      - - 60087.37
        - 10.4
      - - 60088.36
        - 8.1
      - - 60089.31
        - 7.5
      - - 60090.3
        - 2.5
      - - 60091.37
        - 12.6
      - - 60092.38
        - 7.8
      - - 60093.42
        - 9.0
      - - 60097.26
        - 16.7
      - - 60098.38
        - 0.1
      - - 60099.37
        - 33.9
      - - 60101.35
        - 10.0
      - - 60103.3
        - 8.3
      - - 60104.32
        - 11.2
      - - 60105.28
        - 12.8
      - - 60108.29
        - 4.8
      - - 60110.23
        - 5.9
      - - 60111.3
        - 3.0
      - - 60112.27
        - 6.6
      - - 60113.37
        - 13.1
      - - 60114.35
        - 13.9
      - - 60115.32
        - 11.3
      - - 60116.3
        - 9.5
      - - 60117.35
        - 12.0
      - - 60120.24
        - 7.4
      - - 60121.28
        - 12.6
      - - 60124.24
        - -4.1
      - - 60126.34
        - 12.5
      - - 60128.32
        - 3.8
      - - 60134.23
        - 2.1
      - - 60136.29
        - 7.2
      - - 60137.24
        - 7.7
      - - 60140.25
        - 6.9
      - - 60141.24
        - 6.7
      - - 60143.22
        - 16.9
      - - 60147.27
        - 55.7
      - - 60149.25
        - 66.5
      - - 60153.23
        - 68.4
      - - 60155.3
        - 67.2
      - - 60159.25
        - 55.5
      - - 60161.18
        - 53.7
      - - 60166.26
        - 42.9
      - - 60169.28
        - -25.9
      - - 60171.22
        - 49.2
      - - 60173.17
        - 42.8
      - - 60182.26
        - 16.0
      - - 60184.16
        - 23.8
      - - 60186.22
        - 23.7
      - - 60188.19
        - 18.4
      - - 60194.21
        - 22.0
      - - 60196.21
        - 28.8
      - - 60221.13
        - 33.3
      - - 60224.11
        - 23.0
      - - 60227.11
        - 41.3
      - - 60230.12
        - 25.3
      - - 60231.12
        - 31.9
      - - 60238.09
        - 47.2
      - - 60240.09
        - 37.2
      - - 60242.1
        - 47.1
      - - 60243.11
        - 61.7
      - - 60245.09
        - 19.8
      - - 60250.09
        - 42.7
      - - 60295.56
        - 298.2
      - - 60295.56
        - 257.6
      - - 60306.56
        - 217.3
      - - 60307.56
        - 219.7
      - - 60314.51
        - 160.2
      - - 60327.53
        - 99.0
      - - 60351.5
        - 56.0
      - - 60353.54
        - 46.5
      - - 60355.47
        - 41.8
      - - 60368.52
        - 22.6
      - - 60389.5
        - 4.2
      - - 60391.44
        - 6.1
      - - 60396.46
        - 1.9
      - - 60398.45
        - 1.6
    - label: g
      color: '#3f8f5a'
      style: points
      points:
      - - 60051.37
        - 4.6
      - - 60053.39
        - 9.4
      - - 60055.45
        - 4.8
      - - 60057.37
        - 1.1
      - - 60059.37
        - 5.8
      - - 60061.41
        - -4.6
      - - 60063.44
        - 6.1
      - - 60067.35
        - 3.1
      - - 60078.34
        - 7.6
      - - 60080.26
        - 3.9
      - - 60082.38
        - 6.6
      - - 60084.37
        - 7.8
      - - 60085.32
        - 7.9
      - - 60086.45
        - 6.0
      - - 60087.26
        - 8.2
      - - 60088.32
        - 5.2
      - - 60089.4
        - 4.7
      - - 60090.28
        - 4.1
      - - 60091.43
        - 7.6
      - - 60092.38
        - 11.1
      - - 60093.3
        - 5.5
      - - 60094.41
        - 8.4
      - - 60097.43
        - 6.2
      - - 60098.2
        - 7.7
      - - 60099.43
        - 26.5
      - - 60101.46
        - 19.2
      - - 60103.27
        - 7.6
      - - 60104.27
        - 10.0
      - - 60110.3
        - 5.8
      - - 60111.28
        - 4.2
      - - 60112.23
        - 3.8
      - - 60113.27
        - 6.6
      - - 60114.27
        - 4.8
      - - 60115.27
        - 6.1
      - - 60116.33
        - 11.8
      - - 60117.32
        - 5.0
      - - 60120.31
        - 2.2
      - - 60121.39
        - 7.7
      - - 60122.32
        - 3.6
      - - 60126.39
        - 23.8
      - - 60128.19
        - 10.0
      - - 60134.39
        - -6.6
      - - 60136.19
        - 5.2
      - - 60137.21
        - 3.6
      - - 60138.24
        - -2.5
      - - 60140.28
        - 6.0
      - - 60141.31
        - 9.0
      - - 60143.2
        - 8.7
      - - 60145.35
        - 38.5
      - - 60147.2
        - 57.2
      - - 60149.28
        - 50.2
      - - 60151.29
        - 52.0
      - - 60153.29
        - 52.0
      - - 60155.23
        - 46.1
      - - 60159.29
        - 52.0
      - - 60161.2
        - 44.0
      - - 60163.31
        - 39.9
      - - 60166.18
        - 34.6
      - - 60171.2
        - 37.6
      - - 60173.19
        - 27.5
      - - 60175.18
        - 27.1
      - - 60182.21
        - 24.9
      - - 60184.2
        - 27.9
      - - 60186.18
        - 19.1
      - - 60188.17
        - 16.1
      - - 60327.52
        - 69.9
      - - 60351.54
        - 22.5
      - - 60353.5
        - 24.2
      - - 60355.5
        - 22.3
      - - 60368.47
        - 17.4
      - - 60389.46
        - 2.7
      - - 60391.41
        - 7.2
reproduce:
  command: python3 findings/code/at2023nqt-double-outburst-hendrik/analyze.py
  files:
  - path: findings/code/at2023nqt-double-outburst-hendrik/analyze.py
    label: Mean fluxes and peak ratio (needs numpy)
  - path: findings/code/at2023nqt-double-outburst-hendrik/lightcurve.csv
    label: ZTF light curve in g and r
  - path: findings/code/at2023nqt-double-outburst-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: ZTF difference images from IRSA, ZTF alerts from ALeRCE.
credit:
  observed_by: Zwicky Transient Facility
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: ZTF (first outburst); second outburst noted by Hendrik (@Ginandstocks) with Claude
data:
  survey: ZTF
  release: IRSA public archive, ALeRCE alerts
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - OpenAlex full text
  - arXiv
  - web search
  result: The first outburst is reported as AT 2023nqt. No publication on it or on the second outburst was found. TNS and SIMBAD could not be queried, so a later classification there is possible.
reported_to: not yet
---

## Plain-language summary
In July 2023 a faint new point of light appeared in a galaxy about 580 million light-years away. It faded, slowly brightened again in autumn, and in December it flared up a second time, five times brighter. A massive star may have thrown off part of its outer layers in summer and exploded months later. Such warnings before a supernova have been seen only a few times.

## Evidence
- **Same position.** The median positions of both outbursts agree within 0.1 arcsec.
- **Never fully gone.** Between the outbursts the flux stayed well above the level before July, which argues against two unrelated stars.
- **Two bands.** The first outburst and the fading of the second are seen in g and r.

## Measured
From `analyze.py`, r band:
- Before, April to 13 July 2023: 7.8 ± 0.4 microjansky (46 images)
- First outburst, 22 July to 5 August: 56.5 ± 1.5 microjansky (6 images)
- Fading, 26 August to 8 September: 22.1 ± 2.3 microjansky (5 images)
- 28 September to 17 October: 29.7 ± 2.6 microjansky (5 images)
- 19 October to 3 November: 43.5 ± 4.2 microjansky (6 images)
- Second outburst, 17 December: 273.9 ± 23.1 microjansky (2 images)
- 28 December 2023: 217.3 ± 5.6 microjansky (1 images)
- 18 to 30 March 2024: 4.2 ± 1.8 microjansky (4 images)
- First outburst, 22 July to 5 August: absolute magnitude -16.7 (r band, no extinction correction)
- Second outburst, 17 December: absolute magnitude -18.6 (r band, no extinction correction)
- Second outburst over first: factor 5.5 above the earlier level

The fluxes come from the ZTF difference images. They were scaled to the photometry in the ZTF alerts, by a factor of 1.26 in r and 1.31 in g, because the simple fit misses part of the light. The two points of 17 December are taken directly from the alerts.

## Inferred
- **A precursor outburst before a supernova** fits best, as in SN 2023fyq.
- **One long, uneven explosion** driven by collisions with surrounding gas is also possible.

## Limits
- There is no spectrum, so the type of the event is unknown.
- All data come from one telescope.
- There are no images between 3 November and 17 December 2023. The true maximum may lie there.
- The flux before July 2023 is slightly above zero, about 8 microjansky. That may be a residual of the galaxy core, 1.1 arcsec away.

## Confidence
Judgment calls, not computed probabilities.
- **Two outbursts at the same position:** very high.
- **Precursor of a supernova:** medium.

## Open questions
- **Did any telescope take a spectrum** in December 2023 or January 2024?
- **Is there infrared light today** from dust or surrounding gas?

## Reproduce
- `python3 findings/code/at2023nqt-double-outburst-hendrik/analyze.py` prints the mean fluxes and the peak ratio.

## Corrections
- None yet.
