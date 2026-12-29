#!/usr/bin/env python3
# Quiet years before 2026 and remaining light since then for each star. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
G, D, L, W = R("gaia.csv"), R("ztf_dr.csv"), R("alerts.csv"), R("own.csv")
yr = lambda m: 2000 + (float(m) - 51544.5) / 365.25
for s in dict.fromkeys(r["star"] for r in L):
    g = [float(r["g"]) for r in G if r["star"] == s]; z = [r for r in D if r["star"] == s and r["band"] == "r"]
    if g:
        m = median(g); print(f"{s}: Gaia G {m:.2f}, scatter {1.48 * median(abs(x - m) for x in g):.3f} mag, faintest {max(g):.2f}, {len(g)} points")
    f = [float(r["light"]) for r in z]; print(f"{s}: ZTF r on {len(f)} nights, {yr(z[0]['mjd']):.1f} to {yr(z[-1]['mjd']):.1f}, scatter {1.48 * median(abs(x - 1) for x in f):.2f}, lowest {min(f):.2f} of normal")
    for b in "ri":
        a = [r for r in L if r["star"] == s and r["band"] == b and float(r["mjd"]) > 61250]
        if a:
            v = [float(r["light"]) for r in a]; e = a[-1]; print(f"{s}: autumn 2026 in {b}, {len(a)} alerts, median light {median(v):.2f}, last {float(e['light']):.2f} +- {float(e['err']):.2f} on MJD {float(e['mjd']):.1f}")
    o = [float(r["light"]) for r in W if r["star"] == s and float(r["mjd"]) > 61250]
    if o:
        print(f"{s}: own photometry on {len(o)} image cutouts, median {median(o):.2f}, lowest {min(o):.2f}")
