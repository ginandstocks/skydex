"""Compare the soft X-ray counts at the position in 2022 and 2024."""
import csv
import os
here = os.path.dirname(os.path.abspath(__file__))
rows = {(r["date"][:4], r["camera"]): {k: float(r[k]) for k in ("seconds", "soft_counts", "soft_background", "hard_counts", "hard_background")}
        for r in csv.DictReader(open(os.path.join(here, "counts.csv")))}
for cam in ("PN", "M2"):
    old, new = rows["2022", cam], rows["2024", cam]
    net = new["soft_counts"] - new["soft_background"]
    expect = net * old["seconds"] / new["seconds"]
    seen = old["soft_counts"] - old["soft_background"]
    err = old["soft_counts"] ** 0.5
    limit = max(seen, 0) + 3 * err
    print(f"{cam}: {net:.0f} soft photons in 2024; 2022 {seen:.0f} +- {err:.0f}, {expect:.0f} expected, at least {expect / limit:.0f} times fainter")
