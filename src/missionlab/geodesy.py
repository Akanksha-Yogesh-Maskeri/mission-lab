"""Latitude, longitude and height of a point, and back (step 4).

Converts between Earth-fixed Cartesian coordinates (x, y, z) in metres and
geodetic latitude, longitude and height above the WGS84 ellipsoid.

Abbreviations used in this file:
    WGS84  = World Geodetic System 1984 (the Earth model, see constants.py)
    ECEF   = Earth-Centred, Earth-Fixed (axes that turn with the Earth)
    lat    = geodetic latitude, in radians (angle of the surface normal)
    lon    = longitude, in radians, positive east of Greenwich
    height = height above the ellipsoid, in metres
"""
import math

import numpy as np

from missionlab.constants import E2_EARTH, R_EARTH


def prime_vertical_radius(lat):
    """Distance along the surface normal from the surface to the polar axis."""
    return R_EARTH / math.sqrt(1.0 - E2_EARTH * math.sin(lat) ** 2)


def geodetic_to_ecef(lat, lon, height):
    """Latitude, longitude (radians) and height (m) -> x, y, z in metres."""
    n = prime_vertical_radius(lat)
    x = (n + height) * math.cos(lat) * math.cos(lon)
    y = (n + height) * math.cos(lat) * math.sin(lon)
    z = (n * (1.0 - E2_EARTH) + height) * math.sin(lat)
    return np.array([x, y, z])


def ecef_to_geodetic(r_ecef, tolerance=1e-12, max_iterations=20):
    """x, y, z in metres -> (latitude, longitude, height), radians and metres.

    Latitude has no closed form on an ellipsoid, so it is refined by
    repeating one improvement step until it stops changing.
    """
    x, y, z = (float(v) for v in r_ecef)
    lon = math.atan2(y, x)
    p = math.hypot(x, y)                       # distance from the polar axis
    lat = math.atan2(z, p * (1.0 - E2_EARTH))  # first guess
    for _ in range(max_iterations):
        n = prime_vertical_radius(lat)
        height = _height(p, z, lat, n)
        new_lat = math.atan2(z, p * (1.0 - E2_EARTH * n / (n + height)))
        converged = abs(new_lat - lat) < tolerance
        lat = new_lat
        if converged:
            break
    n = prime_vertical_radius(lat)
    return lat, lon, _height(p, z, lat, n)


def _height(p, z, lat, n):
    """Height from whichever formula is stable (cos is tiny near the poles)."""
    if abs(lat) < math.pi / 4:
        return p / math.cos(lat) - n
    return z / math.sin(lat) - n * (1.0 - E2_EARTH)