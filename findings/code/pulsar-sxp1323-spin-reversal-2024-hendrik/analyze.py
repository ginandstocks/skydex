"""Measure the rotation period of SXP1323 in every observation."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rows = {}
for r in csv.DictReader(open(os.path.join(here, "counts.csv"))):
    rows[r["date"], r["obsid"]] = np.array([int(x) for x in r["counts_per_20s"].split()])
for (date, obs), n in sorted(rows.items()):
    t = 20.0 * np.arange(len(n)) + 10
    f = np.arange(1 / 1450, 1 / 800, 1 / t[-1] / 30)
    z = np.array([2 / n.sum() * abs((n * np.exp(2j * np.pi * t * q)).sum()) ** 2 for q in f])
    k = z.argmax()
    period = 1 / f[k]
    error = period ** 2 / t[-1] * (6 / z[k]) ** 0.5 / np.pi
    print(f"{date} {obs}: {period:.1f} +- {error:.1f} s, power {z[k]:.0f}, {n.sum()} photons")
f = np.arange(1 / 1200, 1 / 800, 1e-7)
z = 0
for r in csv.DictReader(open(os.path.join(here, "counts_chandra.csv"))):
    n = np.array([int(x) for x in r["counts_per_20s"].split()])
    t = 20.0 * np.arange(len(n)) + 10
    z = z + np.array([2 / n.sum() * abs((n * np.exp(2j * np.pi * t * q)).sum()) ** 2 for q in f])
good = 1 / f[z > z.max() - 2.3]
print(f"May 2024, three Chandra observations together: {1 / f[z.argmax()]:.0f} s, range {good.min():.0f} to {good.max():.0f} s, power {z.max():.0f}")
