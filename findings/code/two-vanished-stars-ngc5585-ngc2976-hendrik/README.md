# two-vanished-stars-ngc5585-ngc2976-hendrik

- `photometry.csv`: PSF-fit fluxes in microJy from CFHT, SDSS, Pan-STARRS and Legacy Surveys images.
- `catalog.csv`: the two stars.
- `analyze.py`: change per band and the second measurement (standard library only).
- `pipeline/frames.csv`: the public CFHT MegaCam frames used for the second measurement.
- `pipeline/cfht_check.py`: downloads cutouts of these frames, aligns them and measures both stars against field stars. Writes `cfht_relative.csv`. With a folder as argument it also writes the r images. Runs in under two minutes.
