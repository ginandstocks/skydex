"""Quiet level, peak and color of the extra light for each flare, from the Gaia visits."""
import csv, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(here, f))))
num = lambda x: float(x) if x else np.nan
gaia = rd("gaia.csv")
ZP = {"G": 25.6874, "BP": 25.3385, "RP": 24.7479}
for f in rd("flares.csv"):
    q = [r for r in gaia if r["flare"] == f["flare"]]
    t = np.array([float(r["mjd"]) for r in q])
    pk = float(f["peak_mjd"])
    quiet = (t < pk - 220) | (t > pk + 660)
    near = abs(t - pk) < 60
    fl = {b: 10 ** (-0.4 * (np.array([num(r[b]) for r in q]) - ZP[b])) for b in ZP}
    base = {b: np.nanmedian(fl[b][quiet]) for b in ZP}
    ratio = np.nanmedian(fl["G"][near]) / base["G"]
    scatter = 1.48 * np.nanmedian(abs(fl["G"][quiet] / base["G"] - 1))
    ex = {b: fl[b][near] - base[b] for b in ("BP", "RP")}
    b, r = np.nanmedian(ex["BP"]), np.nanmedian(ex["RP"])
    col = "extra light too red to measure" if b <= 0 else ("no extra red light" if r <= 0 else f"color of the extra light BP-RP {-2.5*np.log10(b/r)+ZP['BP']-ZP['RP']:+.2f}")
    print(f"Flare {f['flare']} ({f['ra']} {f['dec']}): {near.sum()} visits near the peak, {ratio:.1f} times the usual light, "
          f"quiet scatter {100*scatter:.0f} %, {quiet.sum()} quiet visits, {col}")
ir = rd("infrared.csv")
y = np.array([float(r["year"]) for r in ir]); n = np.array([int(r["n"]) for r in ir])
for b in ("W1", "W2"):
    m = np.array([float(r[b]) for r in ir]); k = n > 5
    b0 = np.median(m[k & (y < 2018.6)]); s = np.std(m[k & (y < 2018.6)]); e = m[k & (y > 2020) & (y < 2022.1)]
    print(f"Flare 1 infrared {b}: {b0-e.mean():.2f} mag brighter in 2020 to 2022, earlier scatter {s:.2f} mag")
