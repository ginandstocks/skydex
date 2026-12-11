#!/usr/bin/env python3
"""Rebuild lightcurve_blazar_1043_42467.csv, catalog.csv, known_checks/blazar_catalog_lookups.json
and the viewer plot points from raw_results/ (stdlib only, offline).
Usage: python3 findings/code/roman-wfi-blazar-1043-hendrik/build_tables.py"""
import csv, json, os
from datetime import datetime
H = os.path.dirname(os.path.abspath(__file__))
bh = json.load(open(os.path.join(H, "raw_results/blackholes_result.json")))
nf = json.load(open(os.path.join(H, "raw_results/new_fields_result.json")))
blz = [c for c in bh["kandidaten"] if abs(c["ra"] - 294.79814) < 1e-4][0]
T0 = datetime(2026, 10, 18)
lc = blz["mag"]["lichtkurve_delta_mag"]
rows, plot = [], {}
for f, d in lc.items():
    pts = []
    for t, dm in d.items():
        dt = datetime.strptime("%s" % t, "%Y-%m-%d %H:%M")
        x = round((dt - T0).total_seconds() / 86400, 3)
        rows.append([f.upper(), t, x, dm]); pts.append([x, dm])
    plot[f.upper()] = pts
with open(os.path.join(H, "lightcurve_blazar_1043_42467.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["filter", "utc", "days_since_2026-10-18", "delta_mag_vs_median_nucleus_r0.4arcsec"])
    w.writerows(sorted(rows))
json.dump(plot, open(os.path.join(H, "plot_points_blazar.json"), "w"), indent=0)
json.dump({"object": "1043_42467", "ra": blz["ra"], "dec": blz["dec"], "checked_2026-12-10": blz["bekannt"]},
          open(os.path.join(H, "known_checks/blazar_catalog_lookups.json"), "w"), indent=1, ensure_ascii=False)
cat = [["id", "ra_deg", "dec_deg", "programme", "filters", "change", "peak_or_max_change", "confidence"]]
cat.append(["1043_42467 (lead)", blz["ra"], blz["dec"], "1043", "F062..F213 (8)", "nuclear outburst 2026-10-27, 2nd max 2026-11-06",
            "dm F062 -0.78 ... F213 -0.29", "probable (variability high; AGN/blazar nature without spectrum)"])
EN = {"S02": ("nucleus of compact galaxy: rise from ~10-31, max ~11-15/18, fading to 12-06", "high that variability is real; nature open"),
      "S03": ("new point source ~1\" S of a small galaxy, quiet 10-24..11-30, new on 12-06", "medium-high (one epoch, 3 filters x 4 pointings on 4 detectors)"),
      "T05": ("point source at end of elongated galaxy, F062 fading monotonically 10-24..12-06", "high that the fade is real; nature open")}
for c in nf["kandidaten"]:
    if c["name"] == "S01":
        continue  # = Skydex roman-wfi-transients-hendrik candidate F, not claimed again
    m = c["mag"].get("F062", {})
    cat.append([c["name"], c["ra"], c["dec"], "1042", c["filt"], EN[c["name"]][0],
                "F062 dflux %+.2f uJy (%.2f AB) on %s" % (m.get("dfluss_uJy"), m.get("mag_AB_der_aenderung"), m.get("datum")), EN[c["name"]][1]])
with open(os.path.join(H, "catalog.csv"), "w", newline="") as fh:
    csv.writer(fh).writerows(cat)
print("ok:", len(rows), "light-curve rows,", len(cat) - 1, "catalogue rows")
