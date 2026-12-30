"""Redshift of the host galaxy from two LAMOST spectra, and the brightness of the 1994 flash at that distance."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = {"H beta": 4862.7, "[O III] 4960": 4960.3, "[O III] 5008": 5008.2, "H alpha": 6564.6, "[S II] 6718": 6718.3, "[S II] 6733": 6732.7}
grid = np.arange(0.0, 0.0100, 0.0001)
for name in ("lamost_2014-03-01.csv", "lamost_2015-12-16.csv"):
    w, f, iv = np.loadtxt(os.path.join(HERE, name), delimiter=",", skiprows=1).T
    flux = f - np.array([np.median(f[abs(w - x) < 60]) for x in w])

    def signal(center):
        k = (abs(w - center) < 5) & (iv > 0)
        return (flux[k] * iv[k]).sum() / iv[k].sum() ** 0.5 if k.sum() > 3 else 0.0

    total = [sum(signal(x * (1 + z)) for x in LINES.values()) for z in grid]
    z = grid[int(np.argmax(total))]
    print(name, f"best redshift {z:.4f};", ", ".join(f"{n} {signal(x * (1 + z)):.0f} sigma" for n, x in LINES.items()))
    print("  H alpha at the color redshift 0.157:", f"{signal(6564.6 * 1.157):.1f} sigma")
for mpc in (15, 21):
    lum = 4 * np.pi * (mpc * 3.0857e24) ** 2 * 6.29e-26
    print(f"at {mpc} Mpc: blue magnitude 14.0 means absolute {14.0 - 5 * np.log10(mpc * 1e5):.1f} before dust, 1.4 GHz luminosity {lum:.1e} erg/s/Hz in 1995")
