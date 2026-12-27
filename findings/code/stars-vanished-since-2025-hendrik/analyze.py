#!/usr/bin/env python3
# Light of each star before and after it vanished. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
G, D, L, W = R("gaia.csv"), R("ztf_dr.csv"), R("alerts.csv"), R("own.csv")
yr = lambda m: 2000 + (float(m) - 51544.5) / 365.25
for s in dict.fromkeys(r["star"] for r in L):
    g = [float(r["g"]) for r in G if r["star"] == s]; m = median(g)
    print(f"{s}: Gaia G {m:.2f}, scatter {1.48 * median(abs(x - m) for x in g):.3f} mag, faintest {max(g):.2f}, {len(g)} points")
    for b in "ri":
        z = [r for r in D if r["star"] == s and r["band"] == b]
        if z:
            f = [float(r["light"]) for r in z if yr(r["mjd"]) < 2024.5]; print(f"{s}: ZTF {b} on {len(z)} nights, {yr(z[0]['mjd']):.1f} to {yr(z[-1]['mjd']):.1f}, median light before mid 2024 {median(f):.2f}")
        a = [r for r in L if r["star"] == s and r["band"] == b and float(r["mjd"]) > 61041]
        if a:
            v = [float(r["light"]) for r in a]; print(f"{s}: 2026 in {b}, {len(a)} alerts, median light {median(v):.2f}, last on MJD {float(a[-1]['mjd']):.1f}")
    for r in W:
        if r["star"] == s: print(f"{s}: own stack {r['epoch']} in {r['band']}, {r['images']} images, light {float(r['light']):.2f} +- {float(r['err']):.2f}")
