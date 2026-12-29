"""One source or two? Direction of the mirrored pairs and common-ratio test for the brightening of HW1 and the second point.
Input: rise.csv (d = change between the visits, s = noise; only ratios are reliable)."""
import csv, os
import numpy as np
P = {"upper arc knots": ((1.57, 0.01), (-1.36, 0.65)), "lower arc knots": ((2.39, -1.01), (-2.85, 0.12)), "second point - star": ((0.65, 0.148), (-0.67, -0.11))}
for k, (a, b) in P.items():
    v = np.subtract(a, b); print(f"{k:20s} length {np.hypot(*v):.2f} arcsec, direction {np.degrees(np.arctan2(v[1], v[0])):+.1f} deg")
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rise.csv"))))
a, b, s = [np.array([float(r[c]) for r in R]) for c in ("dHW1", "dHWB1", "s")]
for u in (0, 0.10):
    chi = lambda k: ((b - k * a) ** 2 / (s ** 2 * (1 + k * k) + (u * b) ** 2 + (u * k * a) ** 2)).sum()
    K = np.arange(0.1, 1.5, 0.002); c = [chi(k) for k in K]; print(f"extra error {u:.0%}: common ratio {K[np.argmin(c)]:.2f}, chi2 {min(c):.1f} for 9 degrees of freedom")
