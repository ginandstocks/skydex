"""Size of the X-ray changes in four galaxy nuclei. Needs only Python."""
import csv
import math
import os
here = os.path.dirname(os.path.abspath(__file__))
fl = list(csv.DictReader(open(os.path.join(here, "fluxes.csv"))))
for n in ("J0425-4410", "J0504-3802", "J0317-6644"):
    p = [(float(r["soft_flux_erg_s_cm2"]), r["upper_limit"] == "1", r["year"], r["telescope"]) for r in fl if r["object"] == n]
    hi = max(q for q in p if not q[1])
    lo = min(p)
    print(f"{n}: {hi[0]:.1e} ({hi[3]}, {hi[2]}) against {'less than ' if lo[1] else ''}{lo[0]:.1e} ({lo[3]}, {lo[2]}), factor {'above ' if lo[1] else ''}{hi[0] / lo[0]:.0f}")
for r in csv.DictReader(open(os.path.join(here, "chandra.csv"))):
    m, b, t = int(r["counts_0.5_7keV"]), float(r["expected_background"]), float(r["exposure_ks"])
    print(f"{r['object']} {r['date']}, observation {r['obsid']}: {m} counts, {b:.1f} from the background, {(m - b) / t:.2f} +- {math.sqrt(m + 1) / t:.2f} counts/ks")
