"""Search the X-ray photon times for a period."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
data = {}
for r in csv.DictReader(open(os.path.join(here, "photons.csv"))):
    data.setdefault((r["obsid"], r["galaxy"]), []).append(float(r["time_s"]))
for (obs, galaxy), t in data.items():
    t = np.array(t)
    f = np.arange(1 / 2000, 1 / 20, 1 / (t.max() - t.min()) / 8)
    z = np.array([2 / len(t) * abs(np.exp(2j * np.pi * q * t).sum()) ** 2 for q in f])
    k = z.argmax()
    other = z[abs(f - f[k]) > 1.5 / (t.max() - t.min())].max()
    chance = len(f) / 8 * np.exp(-z[k] / 2)
    print(f"{obs} ({galaxy}): {len(t)} photons, period {1 / f[k]:.1f} s, power {z[k]:.1f}, next peak {other:.1f}, chance {chance:.0e}")
