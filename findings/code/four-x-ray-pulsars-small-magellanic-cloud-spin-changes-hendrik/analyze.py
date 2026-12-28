"""Measure the rotation period of four X-ray pulsars in every observation."""
import csv
import os
import numpy as np
RANGE = {"SXP202A": (180, 215), "SXP172": (155, 185), "SXP755": (690, 780), "SXP280": (270, 305)}
here = os.path.dirname(os.path.abspath(__file__))
for r in csv.DictReader(open(os.path.join(here, "counts.csv"))):
    n = np.array([int(x) for x in r["counts_per_10s"].split()])
    t = 10.0 * np.arange(len(n)) + 5
    low, high = RANGE[r["pulsar"]]
    f = np.arange(1 / high, 1 / low, 1 / t[-1] / 40)
    z = np.array([2 / n.sum() * abs((n * np.exp(2j * np.pi * t * q)).sum()) ** 2 for q in f])
    k = z.argmax()
    period = 1 / f[k]
    error = period ** 2 / t[-1] * (6 / z[k]) ** 0.5 / np.pi
    print(f"{r['pulsar']} {r['date']} {r['obsid']}: {period:.2f} +- {error:.2f} s, power {z[k]:.0f}")
