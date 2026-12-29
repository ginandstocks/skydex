"""Count rates of three new X-ray sources in nearby galaxies. Needs only Python."""
import csv
import math
import os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "observations.csv"))))
START = {"NGC 1316": "2026-04", "M86": "2025-12", "NGC 4302": "2025-01"}
for g, s in START.items():
    old = [r for r in rows if r["galaxy"] == g and r["date"] < s and float(r["off_axis_arcmin"]) < 10]
    n = sum(int(r["counts_0.5_7keV"]) for r in old)
    b = sum(float(r["expected_background"]) for r in old)
    t = sum(float(r["exposure_ks"]) for r in old)
    print(f"{g} before: {len(old)} observations within 10 arcmin of the axis, {t:.0f} ks, {n} counts, {b:.1f} expected from the background")
    for r in rows:
        if r["galaxy"] == g and r["date"] >= s:
            m, bg, ex = int(r["counts_0.5_7keV"]), float(r["expected_background"]), float(r["exposure_ks"])
            print(f"{g} {r['date']}: {m} counts, {bg:.1f} from the background, {(m - bg) / ex:.2f} +- {math.sqrt(m) / ex:.2f} counts/ks")
