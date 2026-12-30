---
id: at-1994ar-nearby-unrecognized-supernova-with-radio-afterglow-hendrik
name: 'The suspected nearby supernova AT 1994ar left a radio source that has faded since'
short_description: 'A magnitude 14 flash of January 1994 lies in a dwarf galaxy at redshift 0.0038, on a FIRST source that is gone today'
claim: 'The flash AT 1994ar, reported in 2021 as an apparent supernova, (blue magnitude 14.0 on a Palomar plate of 16 January 1994) coincides within 0.2 arcsec with the radio source FIRST J111124.0+261426, 5.0 mJy in May 1995, 6.3 mJy in November 1995 and below about 0.4 mJy in 2019 to 2024. Two LAMOST spectra put the host galaxy at redshift 0.0038, 15 to 21 Mpc away, not at the color redshift of 0.157. The flash then reached absolute magnitude -17 to -17.7. This supports a supernova. A star torn apart by a small central black hole is not ruled out. No spectrum of the flash exists.'
claim_type: discovery
status: candidate
kind: 'supernova candidate with radio emission'
uat:
- Supernovae
- Radio transient sources
- Dwarf galaxies
- Core-collapse supernovae
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/at-1994ar-nearby-unrecognized-supernova-with-radio-afterglow-hendrik/context.jpg
  figure: findings/assets/at-1994ar-nearby-unrecognized-supernova-with-radio-afterglow-hendrik/plates.webp
  cutouts:
  - src: findings/assets/at-1994ar-nearby-unrecognized-supernova-with-radio-afterglow-hendrik/radio.webp
    label: 'Radio images of 1995, 2021 and 2024 and all measurements'
  cutout_label: 'Legacy Surveys, north up. The dwarf galaxy is in the box'
  fov_arcsec: 60
coords:
  ra_deg: 167.85031
  dec_deg: 26.24079
  epoch_mjd: 49368
identifiers:
- 'AT 1994ar'
- 'FIRST J111124.0+261426'
- 'SDSS J111124.07+261426.9'
summary_rows:
- label: 'flash'
  value: 'magnitude 14.0 on the blue plate SJ05659 of 1994-01-16'
  dim: 'Guide Star Catalog 2.3: 14.03; absent on plates of 1950, April 1992 and March 2000'
- label: 'host redshift'
  value: '0.0038'
  dim: 'H alpha, H beta, [O III] and [S II] in both LAMOST spectra'
- label: 'distance'
  value: '15 to 21 Mpc'
  dim: 'redshift with different corrections for local motions'
- label: 'absolute magnitude'
  value: '-16.9 to -17.6, about 0.1 more with foreground dust'
  dim: 'the whole galaxy has about -13'
- label: 'radio 1995'
  value: '6.29 +- 0.16 mJy at 1.4 GHz'
  dim: 'own fit to the FIRST image, 0.07 arcsec from the galaxy center'
- label: 'radio 2021'
  value: '0.05 +- 0.18 mJy at 1.37 GHz'
  dim: 'RACS-mid; three VLASS passes are empty as well'
- label: 'radio luminosity in 1995'
  value: '1.7 to 3.3e27 erg/s/Hz'
  dim: 'typical for supernovae that run into gas around the star'
reproduce:
  command: uv run --with numpy python findings/code/at-1994ar-nearby-unrecognized-supernova-with-radio-afterglow-hendrik/reproduce.py
  files:
  - path: findings/code/at-1994ar-nearby-unrecognized-supernova-with-radio-afterglow-hendrik/reproduce.py
    label: 'Measures the redshift from both spectra and computes the brightness'
  - path: findings/code/at-1994ar-nearby-unrecognized-supernova-with-radio-afterglow-hendrik/lamost_2014-03-01.csv
    label: 'LAMOST spectrum of 2014, parts around the lines'
  - path: findings/code/at-1994ar-nearby-unrecognized-supernova-with-radio-afterglow-hendrik/lamost_2015-12-16.csv
    label: 'LAMOST spectrum of 2015, parts around the lines'
  - path: findings/code/at-1994ar-nearby-unrecognized-supernova-with-radio-afterglow-hendrik/radio.csv
    label: 'All radio measurements'
  repo: null
  data_inputs: 'Digitized Palomar plates; FIRST, NVSS, VLASS, RACS and LoTSS images; LAMOST spectra'
credit:
  observed_by: 'Palomar Observatory and STScI (plates); NRAO; CSIRO; LOFAR; LAMOST; Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while comparing radio surveys of the 1990s with new ones'
data:
  survey: 'FIRST'
  release: 'FIRST and VLASS'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'Transient Name Server, public daily copy'
  - 'OpenAlex and arXiv'
  result: 'The flash is listed at TNS since 2021 as an apparent supernova, without a confirmed type. The Rochester supernova list gives the galaxy redshift as 0.004. The vanished radio source is mentioned in the Skydex entry first-j0911-5158-vanished-dwarf-galaxy-radio, there with the color redshift 0.157 and read as an active galaxy. The link between both was not found anywhere.'
reported_to: not yet
---

## Plain-language summary

On 16 January 1994 a camera on Palomar Mountain photographed a small galaxy that was suddenly outshone by a bright point. Apparently nobody noticed. Minkovskiy and Denisenko found the point on the scanned plate and reported it in 2021 as an apparent supernova. Independently, a radio survey recorded a source at the same place in 1995 that has since gone silent. Put together, this looks like a supernova next door that nobody noticed at the time.

## Methods

The search compared radio surveys of the 1990s with VLASS and RACS and matched vanished sources with lists of old outbursts. I repeated the redshift from the LAMOST spectra and measured the VLASS images again with separate code.

## Results

- **It is close.** Both spectra give redshift 0.0038 without doubt. At 0.157 there is no line.
- **It was bright enough.** At 15 to 21 Mpc the flash matches an ordinary supernova.
- **The radio light faded.** From 1995 to 2021 it dropped at least twelvefold at the same frequency.
- **The match is no accident.** The search puts the chance at about 2 in a million, if the two sources were unrelated.

## Discussion

- **No spectrum, one plate.** The type of the explosion is unknown.
- **Position.** Flash and radio source lie at the center of the galaxy, where only a few percent of supernovae happen. A star torn apart by a small black hole is therefore the main alternative. The line ratios, the WISE color and the steady ZTF light curve show no sign of a permanently active nucleus.
- **The radio light came after the flash.** Ofek and Frail (2011, ApJ 737, 45, table 1) give mean observing dates for single NVSS sources. For this one it is 22 May 1995, about 490 days after the flash. They call the dates approximate.
- **Broad lines.** A broad part of H alpha at 8 +- 4 percent is not secure.

The DASCH plates end in 1989. Three usable Hamburg plates of 1990, 1991 and 2 February 1995 show no outburst. Plates of early 1994 from Sonneberg or Asiago could give a light curve.
