"""Eclipse depth of OGLE-SMC-ECL-02912 against time: cycle length from OGLE, checked against Gaia."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PERIOD = 2.2967835  # days
data = np.genfromtxt(os.path.join(HERE, "lightcurve.csv"), delimiter=",", skip_header=1, dtype=None, encoding=None)
band = np.array([r[0] for r in data])
t, y = np.array([[r[1], r[2]] for r in data]).T
good = np.abs(y) < 0.4
ogle, gaia = np.char.startswith(band, "ogle") & good, (band == "gaia_g") & good

# eclipse shape: upper envelope of the folded OGLE data
grid = (np.arange(50) + 0.5) / 50
phase = t / PERIOD % 1
shape = np.array([np.percentile(y[ogle][np.abs((phase[ogle] - g + 0.5) % 1 - 0.5) < 0.012], 75) for g in grid])
shape = np.clip(shape - np.percentile(shape, 25), 0, None)
eclipse = np.interp(phase, grid, shape / shape.max(), period=1)


def terms(time, cycle):
    cols = [np.ones(time.size)]
    if cycle:
        for h in (1, 2):
            cols += [np.sin(2 * np.pi * h * time / cycle), np.cos(2 * np.pi * h * time / cycle)]
    return np.column_stack(cols)


def fit(cycle):
    m = np.c_[np.ones(ogle.sum()), eclipse[ogle][:, None] * terms(t[ogle], cycle)]
    w = np.ones(ogle.sum())
    for _ in range(4):
        c = np.linalg.lstsq(m * w[:, None], y[ogle] * w, rcond=None)[0]
        r = y[ogle] - m @ c
        w = 1 / np.sqrt(1 + (r / 0.03) ** 2)
    return (np.minimum(np.abs(r), 0.06) ** 2).sum() / 0.0165 ** 2, c


print("chi2 of single OGLE values, two harmonics")
print(f"  constant depth          {fit(None)[0]:6.0f}")
cycles = 1 / np.linspace(1 / 5000, 1 / 250, 2500)
chi = np.array([fit(q)[0] for q in cycles])
for low, high in ((950, 1060), (1900, 2150), (550, 600), (260, 280)):
    k = (cycles > low) & (cycles < high)
    print(f"  {cycles[k][chi[k].argmin()]:6.0f} days             {chi[k].min():6.0f}")
best = cycles[chi.argmin()]
print(f"best cycle between 250 and 5000 days: {best:.0f} days")

inside = gaia & (eclipse > 0.5)
print(f"Gaia, never used in the fit: {inside.sum()} values inside eclipses")
for name, q in (("constant depth", None), ("575 days", 575.0), (f"{best:.0f} days", best)):
    c = fit(q)[1]
    r = y[inside] - eclipse[inside] * (terms(t[inside], q) @ c[1:])
    print(f"  prediction with {name:15s} misses by {np.sqrt((r ** 2).mean()):.3f} mag")

print("eclipse depth per observing season (OGLE), magnitudes")
for year in range(2001, 2025):
    k = ogle & (np.abs(1995.77 + t / 365.25 - year - 0.75) < 0.5)
    if (k & (eclipse > 0.5)).sum() < 3:
        continue
    m = np.c_[np.ones(k.sum()), eclipse[k]]
    cov = np.linalg.inv(m.T @ m)
    c = cov @ m.T @ y[k]
    e = np.sqrt(cov[1, 1]) * max((y[k] - m @ c).std(), 0.012)
    print(f"  {1995.77 + t[k].mean() / 365.25:.1f}  {k.sum():4d} values  {c[1]:.3f} +- {e:.3f}")
