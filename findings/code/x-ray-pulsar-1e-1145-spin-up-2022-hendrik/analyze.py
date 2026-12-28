"""Measure the spin period of 1E 1145.1-6141 in 2019 and 2022, corrected for the binary orbit."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
P_ORB, AXSINI, ECC, OMEGA = 14.365, 99.4, 0.20, np.radians(-52)  # published orbit, Ray & Chakrabarty 2002
groups = {}
for r in csv.DictReader(open(os.path.join(here, "light_curve.csv"))):
    groups.setdefault(r["group"], []).append([float(x) for x in list(r.values())[1:]])


def delay(t, t0):
    m = 2 * np.pi * (((t - t0) / P_ORB) % 1)
    e = m.copy()
    for _ in range(20):
        e = m + ECC * np.sin(e)
    return AXSINI * (np.sin(OMEGA) * (np.cos(e) - ECC) + np.sqrt(1 - ECC ** 2) * np.cos(OMEGA) * np.sin(e))


def power(t, y, w, periods):
    p = np.exp(-2j * np.pi * np.outer(1 / periods, t))
    return sum(2 * abs((p ** h * (w * y)).sum(1)) ** 2 / (w ** 2 * y ** 2).sum() for h in (1, 2))


periods = np.arange(295.5, 298.0, 0.01)
for name, rows in groups.items():
    t, y, w = np.array(rows).T
    s = (t - t[0]) * 86400
    z = power(s, y, w, periods)
    print(f"{name}: no orbit correction {periods[z.argmax()]:.2f} s, power {z.max():.0f}")
    for t0 in (59701.0, 59701.2, 59701.5):  # periastron, fitted to the 2022 data
        z = power(s - delay(t, t0), y, w, periods)
        print(f"   periastron MJD {t0}: {periods[z.argmax()]:.2f} s, power {z.max():.0f}")
