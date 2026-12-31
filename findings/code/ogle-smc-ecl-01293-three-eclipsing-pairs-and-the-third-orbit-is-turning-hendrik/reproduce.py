"""Three eclipsing pairs in OGLE-SMC-ECL-01293, and the changing eclipses of pair 3 from 1993 to 2024."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P1, P2, P3 = 0.670385, 1.059834, 2.279511  # days
EARLY, LATE = 0.385, 0.685                  # orbital phase of the two eclipses of pair 3
EPOCHS = (-1200, -400, 200, 700, 1300, 2000, 3000, 4000, 5000, 5700, 7300, 9000, 10150, 10500)

data = np.genfromtxt(os.path.join(HERE, "lightcurve.csv"), delimiter=",", skip_header=1, dtype=None, encoding=None)
band = np.array([r[0] for r in data])
t, y = np.array([[r[1], r[2]] for r in data]).T


def smooth(phase, value, bins):
    grid = (np.arange(bins) + 0.5) / bins
    out = [np.median(value[np.abs((phase - g + 0.5) % 1 - 0.5) < 0.6 / bins]) for g in grid]
    return grid, np.array(out)


def dip(phase, center, half=0.055):
    return np.clip(1.25 * (1 - np.abs((phase - center + 0.5) % 1 - 0.5) / half), 0, 1)


# shapes of pairs 1 and 2 from OGLE-IV
o4 = band == "ogle4_i"
model = {P1: np.zeros(o4.sum()), P2: np.zeros(o4.sum())}
shape = {}
for _ in range(12):
    for p, other, bins in ((P1, P2, 40), (P2, P1, 50)):
        shape[p] = smooth(t[o4] / p % 1, y[o4] - model[other], bins)
        model[p] = np.interp(t[o4] / p % 1, *shape[p], period=1)
        model[p] -= np.median(model[p])

# subtract pairs 1 and 2 in every block of time, small phase shifts allowed
rest, weight = np.full(t.size, np.nan), np.zeros(t.size)
sigma = {P1: [], P2: []}
for name in np.unique(band):
    for start, end in zip(EPOCHS[:-1], EPOCHS[1:]):
        k = (band == name) & (t > start) & (t < end)
        if k.sum() < 60:
            continue
        r, sub = y[k] - np.median(y[k]), {P1: 0.0, P2: 0.0}
        for _ in range(3):
            for p in (P1, P2):
                r = r + sub[p]
                best = (-9.0,)
                for shift in np.linspace(-0.08, 0.08, 41):
                    x = np.interp((t[k] / p + shift) % 1, *shape[p], period=1)
                    x -= x.mean()
                    amp = (x * r).sum() / (x * x).sum()
                    best = max(best, (amp * np.sqrt((x * x).sum()), amp, shift), key=lambda b: b[0])
                x = np.interp((t[k] / p + best[2]) % 1, *shape[p], period=1)
                sub[p] = best[1] * (x - x.mean())
                r = r - sub[p]
                r -= np.median(r)
        s = 1.4826 * np.median(np.abs(r))
        r = np.clip(r, -3 * s, 0.09)
        rest[k], weight[k] = r - r.mean(), 1 / r.std() ** 2
        for p in (P1, P2):
            sigma[p].append((name, start, np.sqrt((sub[p] ** 2).sum()) / r.std()))
for i, p in enumerate((P1, P2), 1):
    for name in ("macho_red", "macho_blue", "ogle3_i", "ogle4_i"):
        print(f"pair {i} ({p} d), {name:10s}: {np.sqrt(sum(s[2] ** 2 for s in sigma[p] if s[0] == name)):.0f} sigma")

# blind search for pair 3 in two independent halves
use = np.isfinite(rest)
for label, k in (("MACHO 1993-2000", use & np.char.startswith(band, "macho")), ("OGLE-IV 2010-2024", use & o4)):
    top = (0.0,)
    span = np.ptp(t[k])
    for f in np.arange(0.12, 0.62, 0.01 / span * 2):
        q = ((t[k] * f) % 1 * 40).astype(int)
        sw = np.bincount(q, weight[k], 40)
        sr = np.bincount(q, weight[k] * rest[k], 40)
        c = (sr + np.roll(sr, -1)) / np.sqrt(np.maximum(sw + np.roll(sw, -1), 1e-9))
        c[sw + np.roll(sw, -1) < 0.02 * sw.sum()] = 0
        top = max(top, (c.max(), 1 / f))
    print(f"pair 3 blind, {label}: {top[1]:.4f} days, {top[0]:.1f} sigma")

print("pair 3, depth in magnitudes at the two eclipse phases")
for start, end in zip(EPOCHS[:-1], EPOCHS[1:]):
    k = use & (t > start) & (t < end)
    if k.sum() < 60:
        continue
    ph = t[k] / P3 % 1
    m = np.c_[np.ones(k.sum()), dip(ph, EARLY), dip(ph, LATE)]
    cov = np.linalg.inv((m * weight[k][:, None]).T @ m)
    c, e = cov @ ((m * weight[k][:, None]).T @ rest[k]), np.sqrt(np.diag(cov))
    print(f"{1995.77 + np.median(t[k]) / 365.25:.1f}  {k.sum():4d} values  early {c[1]:+.4f} +- {e[1]:.4f}   late {c[2]:+.4f} +- {e[2]:.4f}")
