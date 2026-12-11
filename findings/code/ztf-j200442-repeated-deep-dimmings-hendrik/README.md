# ztf-j200442-repeated-deep-dimmings-hendrik

Files
- analyze.py  recomputes all numbers in findings/ztf-j200442-repeated-deep-dimmings-hendrik.md and the figures (needs numpy, pandas, matplotlib)
- ztf_dr24_lightcurve.csv  ZTF DR24 PSF light curve from the IRSA light-curve service (all filters, catflags kept)
- gaia_dr4_epoch_photometry.csv  Gaia DR4 epoch photometry; MJD = g_obs_time + 55197.0
- ztf_alerts_alerce.csv  ZTF alert detections (ALeRCE API); isdiffpos = -1 means the source got fainter than the reference
ztf_bright_neighbour_686213300059611.csv  ZTF light curve of the r = 14.5 neighbour 4.8" away
- pipeline/  search and vetting code (ZTF DR24 parquet quadrant search, vetting, coincidence and injection tests) and summary_controls.json

Search pipeline order: quadrant.py -> prevet.py -> vet2.py -> final.py -> coincidence.py / cm_check.py; controls: inject_e2e.py.
The pipeline scripts were written for the original working directory and use relative data paths; they are attached as provenance.
