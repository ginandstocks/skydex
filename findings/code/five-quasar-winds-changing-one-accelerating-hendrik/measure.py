"""Measure the absorption troughs of five quasars. Needs numpy."""
import csv
import os
import numpy as np
C = 299792.458
here = os.path.dirname(os.path.abspath(__file__))
data = {}
for r in csv.DictReader(open(os.path.join(here, "spectra.csv"))):
    data.setdefault((r["quasar"], r["line"]), {}).setdefault((int(r["mjd"]), r["source"]), []).append(
        (float(r["rest_wavelength_A"]), float(r["flux"]), float(r["error"])))
# continuum windows and trough range, rest wavelengths in angstrom
WIN = {("J0042+0022", "CIV"): ((1312, 1322), (1366, 1382), 1322, 1366),
       ("J1427+0235", "AlIII"): ((1790, 1800), (1840, 1846), 1805, 1839),
       ("J1427+0235", "MgII"): ((2650, 2660), (2700, 2725), 2664, 2700),
       ("J1331+0125", "AlIII"): ((1773, 1780), (1812, 1822), 1782, 1812),
       ("J1331+0125", "MgII"): ((2665, 2690), (2732, 2740), 2692, 2730),
       ("J1104+5700", "AlIII"): ((1775, 1790), (1814, 1824), 1791, 1813),
       ("J1104+5700", "MgII"): ((2680, 2700), (2728, 2736), 2702, 2727),
       ("J1637+2446", "AlIII"): ((1790, 1805), (1832, 1840), 1807, 1831),
       ("J1637+2446", "MgII"): ((2700, 2722), (2748, 2754), 2724, 2747)}


def fit(x, y, e, w):
    """Straight continuum through both windows, then the light missing between them."""
    a, b, lo, hi = w
    q = ((x > a[0]) & (x < a[1])) | ((x > b[0]) & (x < b[1]))
    if q.sum() < 6:
        return None
    n = y / np.polyval(np.polyfit(x[q], y[q], 1, w=1 / e[q]), x)
    m = (x > lo) & (x < hi)
    step = np.gradient(x)
    return x[m], n[m], ((1 - n[m]) * step[m]).sum()


rng = np.random.default_rng(1)
for key, epochs in data.items():
    for (mjd, source), rows in sorted(epochs.items()):
        x, y, e = np.array(rows).T
        r = fit(x, y, e, WIN[key])
        if r is None:
            continue
        ew = np.std([fit(x, y + rng.normal(size=len(y)) * e, e, WIN[key])[2] for _ in range(200)])
        text = f"{key[0]} {key[1]} {2000 + (mjd - 51544.5) / 365.25:.1f} {source}: missing light {r[2]:.1f} +- {ew:.1f} A"
        if key[1] == "CIV" and mjd > 59000:
            k = np.ones(7) / 7
            s = np.convolve(r[1], k, "same")[3:-3]
            v = r[0][3:-3]
            v = C * ((1549.06 / v) ** 2 - 1) / ((1549.06 / v) ** 2 + 1)
            d = np.clip(1 - s, 0, None)
            j = int(np.argmax(d * ((v > 36000) & (v < 46000))))
            g = (d > d[j] / 2) & (abs(v - v[j]) < 3000)
            text += f", center {(d * v)[g].sum() / d[g].sum():.0f} km/s"
        print(text)
