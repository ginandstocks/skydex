"""Measure the peak in all VLASS quick-look images at a position. Needs requests, numpy, scipy, astropy.

Usage: python3 measure.py RA DEC
"""
import io
import sys
import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
ra, dec = float(sys.argv[1]), float(sys.argv[2])
query = (
    "SELECT Artifact.uri FROM caom2.Observation AS Observation "
    "JOIN caom2.Plane AS Plane ON Observation.obsID=Plane.obsID "
    "JOIN caom2.Artifact AS Artifact ON Plane.planeID=Artifact.planeID "
    "WHERE Observation.collection='VLASS' AND "
    f"INTERSECTS(CIRCLE('ICRS',{ra},{dec},0.002),Plane.position_bounds)=1"
)
text = requests.get("https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync",
                    params=dict(LANG="ADQL", FORMAT="csv", QUERY=query), timeout=90).text
files = sorted({x.split(",")[-1] for x in text.splitlines() if "tt0.subim.fits" in x and ".ql." in x})
g = np.arange(-60, 60.1, 0.5)
gx, gy = np.meshgrid(g, g)
r = np.hypot(gx, gy)
for name in files:
    q = requests.get("https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/" + name,
                     params=dict(CIRCLE=f"{ra} {dec} 0.03"), timeout=200)
    q.raise_for_status()
    hdu = fits.open(io.BytesIO(q.content))[0]
    x, y = WCS(hdu.header).celestial.all_world2pix(ra - gx / 3600 / np.cos(np.radians(dec)), dec + gy / 3600, 0)
    image = map_coordinates(np.nan_to_num(np.squeeze(hdu.data) * 1e3), [y, x], order=1)
    sky = image[r > 12]
    noise = 1.4826 * np.median(abs(sky - np.median(sky)))
    print(name.split("/")[-1][:8], hdu.header["DATE-OBS"][:10], f"{image[r < 2.5].max():.2f} mJy, noise {noise:.2f}")
