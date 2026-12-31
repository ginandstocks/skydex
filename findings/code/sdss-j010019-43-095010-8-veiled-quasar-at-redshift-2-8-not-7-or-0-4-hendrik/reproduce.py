"""Fits the strongest infrared line of J0100+0950 and does the same for the star next to it."""
import os

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
wave, _, quasar, err, star = np.loadtxt(os.path.join(HERE, "spherex.csv"), delimiter=",", skiprows=1).T
keep = (wave > 2.25) & (wave < 2.85)
x = wave[keep]
for name, y in (("quasar", quasar[keep]), ("neighbor star", star[keep])):
    e = np.hypot(err[keep], 0.05 * np.abs(y))

    def model(p):
        return p[0] + p[1] * (x - x.mean()) + p[2] * np.exp(-0.5 * ((x - p[3]) / p[4]) ** 2)

    mid = np.median(y)
    flat = least_squares(lambda p: (p[0] + p[1] * (x - x.mean()) - y) / e, [mid, 0], loss="soft_l1").cost
    fits = [least_squares(lambda p: (model(p) - y) / e, [mid, 0, y.max() - mid, c, 0.03], loss="soft_l1",
                          bounds=([-1e5, -1e6, -1e5, 2.25, 0.025], [1e5, 1e6, 1e5, 2.85, 0.09]))
            for c in np.linspace(2.3, 2.8, 14)]
    best = min(fits, key=lambda r: r.cost)
    p = best.x
    print(f"{name}: continuum {p[0]:.0f} uJy, line {p[2]:+.0f} uJy at {p[3]:.3f} um, "
          f"chi squared better by {2 * (flat - best.cost):.0f}, as H-alpha redshift {p[3] / 0.65646 - 1:.2f}")
