"""Monthly Swift/XRT rates of the X-ray source in the M81 globular cluster H16. Needs numpy.

swift_counts.csv: photons of 0.5 to 7 keV within 18 arcsec of the source and in a ring of 28 to 50 arcsec,
counted in the cleaned photon-counting event files of each observation.
"""
import csv
import math
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
d = np.array([[float(r[k]) for k in ("mjd", "photons_18arcsec", "photons_28_to_50arcsec", "exposure_s")]
              for r in csv.DictReader(open(os.path.join(here, "swift_counts.csv")))])
year = 2000 + (d[:, 0] - 51544.5) / 365.25
month = np.floor(year * 12).astype(int)
area = 18 ** 2 / (50 ** 2 - 28 ** 2)
print(f"{len(d)} observations, {d[:, 3].sum() / 1000:.0f} ks")
quiet = np.zeros(4)
for m in np.unique(month):
    s = d[month == m]
    n, b, t = s[:, 1].sum(), s[:, 2].sum() * area, s[:, 3].sum()
    if t < 1500:
        continue
    b0 = max(b, 0.2)
    below = sum(math.exp(-b0 + k * math.log(b0) - math.lgamma(k + 1)) for k in range(int(n)))
    if (n - b) / t * 1000 > 1.8 and 1 - below < 1e-5:
        print(f"{np.average(year[month == m], weights=s[:, 3]):.2f}: {n:.0f} photons, {b:.1f} expected, {(n - b) / t * 1000:.1f} +- {math.sqrt(n) / t * 1000:.1f} per ks")
    elif not (2009.6 < m / 12 < 2010.4 or 2013.7 < m / 12 < 2014.6 or m / 12 > 2023.1):
        quiet += (n, b, t, 1)
print(f"All other months: {quiet[0]:.0f} photons, {quiet[1]:.0f} expected, {(quiet[0] - quiet[1]) / quiet[2] * 1000:.2f} per ks in {quiet[2] / 1000:.0f} ks")
