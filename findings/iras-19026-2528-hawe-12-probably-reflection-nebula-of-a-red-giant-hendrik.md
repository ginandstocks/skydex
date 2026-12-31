---
id: iras-19026-2528-hawe-12-probably-reflection-nebula-of-a-red-giant-hendrik
name: 'IRAS 19026-2528 = HaWe 12: listed as a possible planetary nebula, probably the reflection nebula of a red giant'
short_description: 'A two-lobed nebula shines in all filters from green to near-infrared around a very cool giant 1.4 kpc away'
claim: 'HaWe 12 (= HDW 10, ESO 524-6) has been listed as a possible planetary nebula since 1983. At its center stands the very red giant IRAS 19026-2528, 1.4 kpc away. Pan-STARRS shows two lobes, about 80 arcsec long in total. The brighter one is clearly seen in g, r, i and z, so it shines in a continuum and not only in emission lines. We propose that the nebula is dust thrown off by the giant and lit by it, similar to the Toby Jug Nebula IC 2220. We found no earlier statement of this. The HASH database could not be reached, and no spectrum of the nebula is known to us.'
claim_type: discovery
status: candidate
kind: 'reflection nebula around a red giant (proposed)'
uat:
- Reflection nebulae
- Asymptotic giant branch stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/iras-19026-2528-hawe-12-probably-reflection-nebula-of-a-red-giant-hendrik/context.jpg
  figure: findings/assets/iras-19026-2528-hawe-12-probably-reflection-nebula-of-a-red-giant-hendrik/nebula.webp
  cutout_label: 'The nebula in the box, Pan-STARRS, north up'
  fov_arcsec: 120
coords:
  ra_deg: 286.4281
  dec_deg: -25.39833
  epoch_mjd: 55800
identifiers:
- 'IRAS 19026-2528'
- 'HaWe 12'
- 'HDW 10'
- 'ESO 524-6'
summary_rows:
- label: 'size'
  value: 'about 80 arcsec, two lobes'
  dim: 'bright lobe to the north-northwest, faint one opposite'
- label: 'bright lobe'
  value: 'visible in g, r, i and z'
  dim: 'each time more than 10 sigma above the sky beside the star'
- label: 'star'
  value: 'G = 9.19, BP - RP = 3.99'
  dim: 'Gaia DR3'
- label: 'parallax'
  value: '0.712 +- 0.051 mas'
  dim: 'Gaia DR3, about 1.4 kpc'
- label: 'infrared'
  value: '22.8 / 15.5 / 6.4 / 6.5 Jy'
  dim: 'IRAS at 12, 25, 60 and 100 um, from Hartl and Weinberger 1987'
reproduce:
  command: uv run --with numpy python findings/code/iras-19026-2528-hawe-12-probably-reflection-nebula-of-a-red-giant-hendrik/reproduce.py
  files:
  - path: findings/code/iras-19026-2528-hawe-12-probably-reflection-nebula-of-a-red-giant-hendrik/reproduce.py
    label: 'Compares the bright lobe with the sky beside the star in four filters'
  - path: findings/code/iras-19026-2528-hawe-12-probably-reflection-nebula-of-a-red-giant-hendrik/nebula.csv
    label: 'Pan-STARRS signal in fields of 2 arcsec, bright star left out'
  repo: null
  data_inputs: 'Pan-STARRS DR1 stack images (HiPS); Digitized Sky Survey; Gaia DR3'
credit:
  observed_by: 'Pan-STARRS'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), search through free-text remarks in old catalogs'
data:
  survey: 'Pan-STARRS'
  release: 'DR1 stack images'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'VizieR mirror (Acker 1992, Kohoutek 2001, Magakian 2003)'
  - 'OpenAlex, arXiv and ADS scans'
  result: 'Hartl and Weinberger 1987 describe the red star and the shape of an 8 and leave open whether the star belongs to the nebula. Kohoutek 1989, Acker et al. 1992 and Kohoutek 2001 list a possible planetary nebula. None of the sources we could read calls it a reflection nebula. HASH and the thesis of Frew (2008) were not accessible.'
reported_to: not yet
---

## Plain-language summary

Aging stars throw off their outer layers. A planetary nebula begins to glow when the star has died and its hot core is exposed. Here the star is still a cool giant. Its dust seems to reflect the light of the star, in two lobes on opposite sides.

## Results

- **Light in every filter.** Glowing gas shines in a few narrow colors and would be almost dark in the i filter. The bright lobe is clear there. The blue, red and infrared survey plates show it too.
- **The star is in the middle.** The two lobes start at the giant. A chance alignment is unlikely.
- **An old remark.** The ESO/Uppsala catalog of 1982 notes: "this star? appears very red on PSS, like a double-shell planetary".

## Discussion

- **No spectrum.** A spectrum of the bright lobe would decide: reflected light shows the bands of the red giant, glowing gas shows bright lines.
- **Camera effects.** The star is far too bright for Pan-STARRS. Streaks and halos make the faint lower lobe uncertain in size.
- **HASH.** The database of planetary nebulae may already hold a different classification.
