"""Count X-ray photons during the flares of eleven ultracool dwarfs."""
import csv
import os
here = os.path.dirname(os.path.abspath(__file__))
photons = list(csv.DictReader(open(os.path.join(here, "photons.csv"))))
for f in csv.DictReader(open(os.path.join(here, "flares.csv"))):
    a, w, scale = float(f["start_s"]), float(f["length_s"]), float(f["background_scale"])
    src = [float(p["time_s"]) for p in photons if p["dwarf"] == f["dwarf"] and p["region"] == "source"]
    bkg = [float(p["time_s"]) for p in photons if p["dwarf"] == f["dwarf"] and p["region"] == "background"]
    n = sum(a <= t < a + w for t in src)
    if bkg:
        expected = scale * sum(a <= t < a + w for t in bkg)
    else:  # no background region stored: use the time outside the flare
        out = [t for t in src if t < a - w or t > a + 3 * w]
        expected = len(out) / (float(f["last_s"]) - float(f["first_s"]) - 4 * w) * w
    print(f"{f['dwarf']}: {n} photons in {w / 60:.0f} minutes, {expected:.1f} expected from the background")
