"""Size and significance of the radio changes."""
import csv
import os
here = os.path.dirname(os.path.abspath(__file__))
data = {}
for r in csv.DictReader(open(os.path.join(here, "vlass.csv"))):
    data.setdefault(r["name"], []).append((r["date"], float(r["peak_mjy"]), float(r["noise_mjy"])))
for name, rows in data.items():
    (d1, a, ea), (d2, b, eb) = rows[0], rows[-1]
    # 10 percent uncertainty of the flux scale of the quick-look images
    s = abs(b - a) / (ea ** 2 + eb ** 2 + (0.1 * a) ** 2 + (0.1 * b) ** 2) ** 0.5
    print(f"{name}: {a:.2f} mJy on {d1}, {b:.2f} mJy on {d2}, change of {s:.1f} standard deviations")
