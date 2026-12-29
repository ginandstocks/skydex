"""Fits the H-alpha line of both nuclei of every pair with one Gaussian plus a sloped continuum."""
import csv, os
import numpy as np
from scipy.optimize import curve_fit
here = os.path.dirname(os.path.abspath(__file__))
pairs = list(csv.DictReader(open(os.path.join(here, "pairs.csv"))))
rows = list(csv.DictReader(open(os.path.join(here, "spectra.csv"))))
KMS = 299792.458
def model(x, a, m, s, c, d):
    return a * np.exp(-0.5 * ((x - m) / s) ** 2) + c + d * (x - m) / 1000
for p in pairs:
    w0 = 6564.6 * (1 + float(p["z_start"]))
    out = []
    for k in ("1", "2"):
        q = [r for r in rows if r["pair"] == p["pair"] and r["nucleus"] == k]
        w, y, v = (np.array([float(r[c]) for r in q]) for c in ("wavelength_A", "signal", "variance"))
        use = abs(w - w0) < 700
        w, y, e = w[use], y[use], np.sqrt(v[use])
        base = np.median(y)
        near = abs(w - w0) < 120
        f, cov = curve_fit(model, w, y, [y[near].max() - base, w0, 50, base, 0], sigma=e, maxfev=20000)
        s = np.sqrt(np.diag(cov))
        out.append((f[1], s[1], 2.3548 * abs(f[2]) / f[1] * KMS, 2.3548 * s[2] / f[1] * KMS, f[0] / s[0]))
    a, b = out
    dv = (b[0] - a[0]) / a[0] * KMS
    ed = np.hypot(a[1], b[1]) / a[0] * KMS
    print(f"Pair {p['pair']} ({p['ra1']} {p['dec1']}): z {a[0]/6564.6-1:.4f} and {b[0]/6564.6-1:.4f}, "
          f"difference {dv:+.0f} +- {ed:.0f} km/s, width {a[2]:.0f} +- {a[3]:.0f} and {b[2]:.0f} +- {b[3]:.0f} km/s, line S/N {a[4]:.0f} and {b[4]:.0f}")
