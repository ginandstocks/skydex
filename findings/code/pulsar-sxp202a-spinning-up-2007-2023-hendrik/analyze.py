"""Measure the rotation period of SXP202A in every observation."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
data = {}
for r in csv.DictReader(open(os.path.join(here, "photons.csv"))):
    data[r["date"], r["obsid"]] = [float(x) for x in r["times_s"].split()]
for (date, obs), t in sorted(data.items()):
    t = np.array(t)
    length = t.max() - t.min()
    f = np.arange(1 / 215, 1 / 180, 1 / length / 60)
    z = np.array([2 / len(t) * abs(np.exp(2j * np.pi * t * q).sum()) ** 2 for q in f])
    k = z.argmax()
    period = 1 / f[k]
    error = period ** 2 / length * (6 / z[k]) ** 0.5 / np.pi
    print(f"{date} {obs}: {period:.2f} +- {error:.2f} s, power {z[k]:.0f}, {len(t)} photons")
