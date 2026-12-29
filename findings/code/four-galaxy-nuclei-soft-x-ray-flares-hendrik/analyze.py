"""Compare the soft X-ray rate of each galaxy nucleus in the bright and the faint observation."""
import csv
import os
here = os.path.dirname(os.path.abspath(__file__))
data = {}
for r in csv.DictReader(open(os.path.join(here, "counts.csv"))):
    c = {k: float(r[k]) for k in ("seconds", "soft_counts", "soft_background", "hard_counts", "hard_background")}
    data.setdefault(r["name"], {}).setdefault(r["state"], []).append(c)
for name, d in data.items():
    # same cameras in both states; a point source spreads over the cameras in the same way
    b, f = d["bright"], d["faint"]
    tot = lambda rows, key: sum(x[key] for x in rows)
    net = tot(b, "soft_counts") - tot(b, "soft_background")
    hard = tot(b, "hard_counts") - tot(b, "hard_background")
    # photons expected in the faint observation if the source had stayed the same
    expect = sum((x["soft_counts"] - x["soft_background"]) * y["seconds"] / x["seconds"] for x, y in zip(b, f))
    seen = tot(f, "soft_counts") - tot(f, "soft_background")
    err = (tot(f, "soft_counts") + tot(f, "soft_background") * 0.05) ** 0.5
    limit = max(seen, 0) + 3 * err
    print(f"{name}: {net:.0f} soft and {hard:.0f} hard photons when bright; later or earlier {seen:.0f} +- {err:.0f}, "
          f"{expect:.0f} expected, at least {expect / limit:.0f} times fainter")
