"""Photons of the flash, background level and chance probability."""
import csv, os
from math import exp, factorial, log10
here = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(here, f))))
ev = rd("events.csv")
r = lambda e: (float(e["dx_arcsec"]) ** 2 + float(e["dy_arcsec"]) ** 2) ** 0.5
for ob in rd("observations.csv"):
    q = [e for e in ev if e["obsid"] == ob["obsid"]]
    src = sorted(float(e["time_s"]) for e in q if r(e) < 3)
    bkg = sum(1 for e in q if 8 < r(e) < 30) * 9 / (900 - 64)
    print(f"Observation {ob['obsid']} from {ob['start_utc']}, {ob['exposure_s']} s: {len(src)} photons within 3 arcsec, {bkg:.1f} expected from the background")
    if src:
        t0, dt = src[0], src[-1] - src[0]
        mu = bkg * dt / float(ob["exposure_s"])
        p = sum(exp(-mu) * mu ** k / factorial(k) for k in range(len(src), len(src) + 20))
        en = sorted(float(e["energy_ev"]) for e in q if r(e) < 3)
        print(f"All {len(src)} photons arrive within {dt:.0f} s, starting {t0:.0f} s after the start of the observation; expected background in that time {mu:.4f}")
        print(f"Chance probability for one such window at this position: 10^{log10(p):.0f}")
        print(f"Median photon energy {en[len(en)//2]:.0f} eV, range {en[0]:.0f} to {en[-1]:.0f} eV, {len(set((e['chipx'], e['chipy']) for e in q if r(e) < 3))} different detector pixels")
