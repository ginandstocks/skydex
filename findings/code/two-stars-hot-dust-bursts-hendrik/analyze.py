#!/usr/bin/env python3
# Size and duration of the infrared bursts, and the dip of December 2018. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
N, G = R("neowise.csv"), R("gaia.csv"); yr = lambda m: 2000 + (float(m) - 51544.5) / 365.25
for s in dict.fromkeys(r["star"] for r in N):
    d = [r for r in N if r["star"] == s]; c = lambda r: float(r["w1"]) - float(r["w2"])
    q = [r for r in d if r["color_scatter_neighbors"] and abs(c(r)) < .045]; b1, b2 = (median(float(r[k]) for r in q) for k in ("w1", "w2"))
    sc = 1.48 * median(abs(c(r) - median(c(x) for x in q)) for r in q); p = max((r for r in d if r["color_scatter_neighbors"]), key=c); hi = [float(r["year"]) for r in d if r["color_scatter_neighbors"] and c(r) > .045]
    print(f"{s}: quiet level W1 {b1:.2f}, W2 {b2:.2f}, color scatter {sc:.3f} on {len(q)} visits; peak {float(p['year']):.1f} with W1 {float(p['w1']):.2f}, W2 {float(p['w2']):.2f}, W1-W2 {c(p):.2f}; excess visits {hi[0]:.1f} to {hi[-1]:.1f} ({len(hi)})")
    print(f"{s}: extra flux at the peak {100 * (10 ** (.4 * (b1 - float(p['w1']))) - 1):.0f} percent in W1 and {100 * (10 ** (.4 * (b2 - float(p['w2']))) - 1):.0f} percent in W2; WISE 2010 W1-W2 {c(d[0]):.2f} +- {(float(d[0]['e1']) ** 2 + float(d[0]['e2']) ** 2) ** .5:.2f}")
    g = [(yr(r["mjd"]), float(r["g"])) for r in G if r["star"] == s]
    print(f"{s}: Gaia G median " + ", ".join(f"{a}: {median(m for t, m in g if a <= t < a + 1):.3f}" for a in range(2015, 2020)))
print("ZTF g, December 2018:", ", ".join(f"MJD {float(r['mjd']):.1f} {float(r['light']):.2f}" for r in R("ztf_dec2018.csv") if r["band"] == "g" and 58460 < float(r["mjd"]) < 58482))
t = [(float(r["mjd"]), float(r["light"]) / float(r["neighbors"])) for r in R("tess_dec2018.csv")]; m = min(t, key=lambda x: x[1])
print(f"TESS, light of the aperture divided by neighboring apertures: minimum {m[1]:.3f} on MJD {m[0]:.1f}, median {median(x for _, x in t):.3f}")
