"""Count the photons of five X-ray flashes and compare them with the background."""
import csv
import os
here = os.path.dirname(os.path.abspath(__file__))
photons = list(csv.DictReader(open(os.path.join(here, "photons.csv"))))
for f in csv.DictReader(open(os.path.join(here, "flashes.csv"))):
    a, b, r0, r1, r2 = (float(f[k]) for k in ("start_s", "end_s", "source_radius", "background_inner", "background_outer"))
    p = [(float(x["time_s"]), float(x["radius_arcsec"])) for x in photons if x["flash"] == f["flash"]]
    area = r0**2 / (r2**2 - r1**2)

    def count(t0, t1):
        return sum(t0 <= t < t1 and r < r0 for t, r in p), area * sum(t0 <= t < t1 and r1 < r < r2 for t, r in p)

    n, m = count(a, b)
    n0, m0 = count(a - 2 * (b - a), a)
    print(f"{f['flash']}: {n} photons in {b - a:.0f} s, {m:.1f} expected from the surroundings; {n0} photons in the {2 * (b - a):.0f} s before, {m0:.1f} expected")
