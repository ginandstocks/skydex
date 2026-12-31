"""Compares the upper lobe of the nebula with the sky beside the star at the same distance, in four filters."""
import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "nebula.csv")) as f:
    rows = list(csv.DictReader(f))
for band in "griz":
    e, n, v = np.array([[float(r[k]) for k in ("east_arcsec", "north_arcsec", "signal")]
                        for r in rows if r["filter"] == band]).T
    dist, angle = np.hypot(e, n), np.degrees(np.arctan2(e, n)) % 360

    def sector(center, half):
        return (dist > 17) & (dist < 27) & (np.abs((angle - center + 180) % 360 - 180) < half)

    sky = v[dist > 60]
    noise = 1.4826 * np.median(np.abs(sky - np.median(sky)))
    lobe, side = v[sector(350, 18)], v[sector(60, 25)]
    diff = np.median(lobe) - np.median(side)
    sigma = noise * 1.25 * np.hypot(lobe.size ** -0.5, side.size ** -0.5)
    print(f"{band}: lobe brighter than the side by {diff:.3g} +- {sigma:.2g} image units, {diff / sigma:.0f} sigma")
