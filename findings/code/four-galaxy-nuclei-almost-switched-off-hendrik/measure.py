"""Broad line strengths and infrared brightness of four fading galaxy nuclei. Needs numpy."""
import csv
import os
import numpy as np
C = 299792.458
here = os.path.dirname(os.path.abspath(__file__))
# line center, line range and continuum range in km/s, masked narrow lines in angstrom
LINES = {"Ha": (6564.6, (1000, 6000), (8000, 13000), ((6578, 6594), (6540, 6556), (6700, 6745), (6290, 6390))),
         "Hb": (4862.7, (700, 5000), (6500, 12000), ((4950, 5030), (4670, 4700))),
         "MgII": (2799.1, (0, 5000), (6500, 13000), ())}
data = {}
for r in csv.DictReader(open(os.path.join(here, "spectra.csv"))):
    data.setdefault((r["galaxy"], r["line"]), {}).setdefault((float(r["mjd"]), r["source"]), []).append(
        (float(r["rest_wavelength_A"]), float(r["flux"]), float(r["error"])))
for (galaxy, line), epochs in data.items():
    center, wing, cont, masks = LINES[line]
    for (mjd, source), rows in sorted(epochs.items()):
        x, y, e = np.array(rows).T
        v = (x / center - 1) * C
        ok = np.ones(len(x), bool)
        for lo, hi in masks:
            ok &= ~((x > lo) & (x < hi))
        k = ok & (abs(v) > cont[0]) & (abs(v) < cont[1])
        p = np.polyfit(v[k], y[k], 1, w=1 / e[k])
        d = y - np.polyval(p, v)
        w = ok & (abs(v) >= wing[0]) & (abs(v) < wing[1])
        step = x * 200 / C
        scale = max(1, np.std((d / e)[k]))
        text = f"{galaxy} {line} {2000 + (mjd - 51544.5) / 365.25:.1f} {source}: broad line {(d * step)[w].sum():.0f} +- {scale * np.sqrt(((e * step)[w] ** 2).sum()):.0f}"
        if line == "Hb":
            o = (x > 4998) & (x < 5019)
            s = ((x > 4980) & (x < 4998)) | ((x > 5019) & (x < 5040))
            text += f", narrow [O III] {((y - np.polyval(np.polyfit(x[s], y[s], 1), x)) * step)[o].sum():.0f}"
        print(text)
ir = {}
for r in csv.DictReader(open(os.path.join(here, "infrared.csv"))):
    ir.setdefault(r["galaxy"], []).append((float(r["year"]), float(r["relative_flux_4.6um"]), r["telescope"]))
for galaxy, rows in ir.items():
    old = np.mean([f for y, f, t in rows if y < 2019 and t == "WISE"])
    new = np.mean([f for y, f, t in rows if y > 2022.5 and t == "WISE"])
    sx = np.median([f for y, f, t in rows if t == "SPHEREx"])
    print(f"{galaxy} at 4.6 um: 2014 to 2018 {old:.2f}, 2023/24 {new:.2f}, SPHEREx 2025/26 {sx:.2f} (1 = 2014/15)")
