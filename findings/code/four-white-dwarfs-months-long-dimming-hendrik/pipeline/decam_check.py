#!/usr/bin/env python3
"""DECam check of J0127-2436 from the public NOIRLab Source Catalog DR2 (writes decam.csv). Needs numpy, pandas.
Each magnitude is compared with stars in the same exposure (up to 80 within 0.08 deg); medians exclude MJD 57330-57560."""
import io, os, urllib.parse, urllib.request
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RA, DE = 21.89413, -24.60559
def q(sql):
    p = urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=sql))
    return pd.read_csv(io.BytesIO(urllib.request.urlopen("https://datalab.noirlab.edu/tap/sync?" + p, timeout=120).read()))
o = q(f"SELECT id,ra,dec FROM nsc_dr2.object WHERE ra BETWEEN {RA-.08} AND {RA+.08} AND dec BETWEEN {DE-.07} AND {DE+.07} AND gmag BETWEEN 16.5 AND 20.5 AND ndet>8 AND class_star>0.7")
o["r"] = np.hypot((o.ra - RA) * np.cos(np.radians(DE)), o.dec - DE) * 3600; me = o.loc[o.r.idxmin(), "id"]
t = q("SELECT objectid,exposure,filter,mjd,mag_auto,magerr_auto FROM nsc_dr2.meas WHERE objectid IN (" + ",".join(f"'{i}'" for i in o.sort_values("r").id.head(80)) + ") AND filter IN ('g','r','i')")
t = t[t.mag_auto < 30]; quiet = t[(t.mjd < 57330) | (t.mjd > 57560)]
t = t.merge(quiet.groupby(["objectid", "filter"]).mag_auto.median().rename("med").reset_index()); t["d"] = t.mag_auto - t.med
out = []
for (x, f, j), g in t.groupby(["exposure", "filter", "mjd"]):
    a, c = g[g.objectid == me], g[g.objectid != me].d
    if len(a) and len(c) > 5: out.append([round(2000 + (j - 51544.5) / 365.25, 3), f, round(a.d.iloc[0] - c.median(), 4), round(float(np.hypot(a.magerr_auto.iloc[0], 1.25 * c.std() / len(c) ** .5)), 4), len(c)])
d = pd.DataFrame(sorted(out), columns="year band dmag err n_comparison".split()); d.to_csv(os.path.join(HERE, "decam.csv"), index=False); print(d.to_string(index=False))
