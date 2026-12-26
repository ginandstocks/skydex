#!/usr/bin/env python3
"""Iron line strengths from the DESI spectra and size of the infrared flares. Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
Z = {r["object"]: float(r["redshift"]) for r in rd("catalog.csv")}; S = {}
for r in rd("spectra.csv"): S.setdefault((r["object"], r["arm"]), []).append((float(r["wavelength_A"]), float(r["flux"]), float(r["ivar"])))
L = [("He II 4686", 4687.0), ("[O III] 5007", 5008.24), ("[Fe XIV] 5303", 5304.3), ("[Fe VII] 5721", 5722.3), ("[Fe VII] 6087", 6088.7), ("[Fe X] 6375", 6376.3), ("[Fe XI] 7892", 7894.0)]
for o, z in Z.items():
    for n, l in L:
        for arm in "RZB":
            v = S.get((o, arm))
            if not v: continue
            x, f, iv = np.array(v).T; u = x - l * (1 + z)
            if not ((u < -38).any() and (u > 38).any()): continue
            q = (abs(u) < 7) & (iv > 0); c = (abs(u) > 14) & (abs(u) < 40) & (iv > 0); m = np.polyval(np.polyfit(u[c], f[c], 2), u)
            s = max(1, np.std(((f - m) * np.sqrt(iv))[c])); e = .8 * s * np.sqrt((1 / iv[q] / m[q] ** 2).sum()); w = .8 * ((f - m) / m)[q].sum()
            print(f"{o} {n}: equivalent width {w:+.2f} +- {e:.2f} A ({w / e:.1f} sigma)"); break
        else: print(f"{o} {n}: not covered")
    a = np.array([[float(r[k]) for k in ("year", "w2_relative", "w2_err")] for r in rd("neowise.csv") if r["object"] == o]); i = a[:, 1].argmax(); b = a[a[:, 0] < 2020.9]
    print(f"{o} WISE 4.6 micron: {b[:, 1].min():.2f} to {b[:, 1].max():.2f} before 2021, peak {a[i, 1]:.2f} +- {a[i, 2]:.2f} in {a[i, 0]:.1f}")
