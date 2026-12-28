"""Infrared brightness of three galaxy nuclei relative to their quiet level."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "measurements.csv"))))
quiet_until = {"J0352-2905": 2021.9, "J0909+0239": 2022.2, "J1402+3922": 2015.6}
for name, end in quiet_until.items():
    w = [r for r in rows if r["galaxy"] == name and r["instrument"] == "NEOWISE"]
    t = np.array([float(r["year"]) for r in w])
    flux = 10 ** (-0.4 * np.array([float(r["w2_mag"]) for r in w]))
    flux /= np.median(flux[t < end])
    i = flux.argmax()
    text = f"{name}: quiet scatter {np.std(flux[t < end]):.2f}, highest {flux[i]:.1f} times at {t[i]:.1f}"
    if name == "J1402+3922":
        j = np.where((t > 2018) & (t < 2022))[0]
        text += f", lowest in between {flux[j].min():.1f} at {t[j][flux[j].argmin()]:.1f}, again {flux[-1]:.1f} at {t[-1]:.1f}"
    s = [r for r in rows if r["galaxy"] == name and r["instrument"] == "SPHEREx"]
    print(text + "; SPHEREx " + ", ".join(f"{r['flux_ratio_4p6um']} at {r['year']}" for r in s))
