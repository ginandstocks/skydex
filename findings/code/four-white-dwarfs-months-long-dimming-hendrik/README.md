# four-white-dwarfs-months-long-dimming-hendrik

- `photometry.csv`: all light-curve points used (Gaia G, DECam g/r/i, ZTF g/r), relative flux.
- `catalog.csv`: the four stars with Gaia DR4 ids and catalogue parameters.
- `analyze.py`: prints depth, lowest point, comparison stars and the two independent checks (standard library only).
- `pipeline/gaia_g.csv`: Gaia DR4 G transits. `comparison_median` is the median of stars of similar brightness in the same source file within 15 days.
- `pipeline/decam_check.py` rebuilds `decam.csv`, `pipeline/ztf_check.py` rebuilds `ztf.csv`, both from public services.
