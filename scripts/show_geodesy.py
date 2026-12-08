"""Print the step 4 results: latitude, longitude, height of a few points.

Abbreviations used in this file:
    ECEF = Earth-Centred, Earth-Fixed
    ECI  = Earth-Centred Inertial
"""
import math

import numpy as np

from missionlab import geodesy as geo
from missionlab import rotation as rot
from missionlab import timescales as ts


def show(name, r):
    lat, lon, h = geo.ecef_to_geodetic(r)
    print(f"{name:28s} lat {math.degrees(lat):9.4f} deg  "
          f"lon {math.degrees(lon):9.4f} deg  height {h / 1000:9.3f} km")


print("Points typed in as ECEF x, y, z (metres)")
show("on the equator", [6378137.0, 0.0, 0.0])
show("100 km above the equator", [6478137.0, 0.0, 0.0])
show("north pole surface", [0.0, 0.0, 6356752.314])

print("\nBengaluru (12.97 N, 77.59 E) on the surface, and back")
r = geo.geodetic_to_ecef(math.radians(12.97), math.radians(77.59), 920.0)
print("x, y, z (km):", np.round(r / 1000, 3))
show("round trip", r)

print("\nSatellite at [7000, 0, 0] km in ECI on 1 Dec 2026 00:00")
jd = ts.julian_date(2026, 12, 1)
r_ecef = rot.eci_to_ecef(np.array([7000e3, 0.0, 0.0]), jd)
show("satellite", r_ecef)