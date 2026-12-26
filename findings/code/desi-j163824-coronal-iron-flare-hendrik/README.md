# desi-j163824-coronal-iron-flare-hendrik

- `catalog.csv`: positions, DESI target ids, redshifts.
- `spectra.csv`: DESI DR1 co-added spectra around the measured lines.
- `neowise.csv`: 4.6 micron brightness per half-year visit, relative to the quiet years.
- `ztf_g_J1638.csv`: ZTF g brightness of J1638+4137 in 58-day bins, relative to the years before 2021.
- `analyze.py`: line strengths and flare size (needs numpy).
- `pipeline/fetch_neowise.py`, `pipeline/targets.csv`: rebuilds the WISE visits from IRSA.
