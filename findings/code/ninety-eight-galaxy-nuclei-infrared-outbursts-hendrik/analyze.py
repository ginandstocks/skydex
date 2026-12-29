"""Brightness of 98 galaxy nuclei at 4.6 micrometers relative to their quiet level."""
import csv
import os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "measurements.csv"))))
for name in dict.fromkeys(r["galaxy"] for r in rows):
    get = lambda inst: [(float(r["year"]), float(r["flux_ratio_4p6um"])) for r in rows if r["galaxy"] == name and r["instrument"] == inst]
    neo, spx = get("NEOWISE"), get("SPHEREx")
    t, f = max(neo, key=lambda x: x[1])
    print(f"{name}: NEOWISE highest {f:.1f} times at {t:.1f}, last {neo[-1][1]:.1f} at {neo[-1][0]:.1f}; SPHEREx " + (", ".join(f"{b:.1f} at {a:.1f}" for a, b in spx) or "no data"))
