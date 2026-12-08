"""Tests for geodesy.py.

Abbreviations used in this file:
    ECEF = Earth-Centred, Earth-Fixed
    WGS84 = World Geodetic System 1984
"""
import math

import numpy as np
import pytest

from missionlab import constants as c
from missionlab import geodesy as geo
from missionlab import orekit_init


def test_equator_point_is_on_the_equatorial_radius():
    r = geo.geodetic_to_ecef(0.0, 0.0, 0.0)
    assert r == pytest.approx([c.R_EARTH, 0.0, 0.0])


def test_north_pole_is_on_the_polar_radius():
    r = geo.geodetic_to_ecef(math.pi / 2, 0.0, 0.0)
    assert r[2] == pytest.approx(c.R_POLAR)
    assert abs(r[0]) < 1e-6


def test_height_is_added_along_the_normal_at_the_equator():
    r = geo.geodetic_to_ecef(0.0, math.radians(90), 1000.0)
    assert r == pytest.approx([0.0, c.R_EARTH + 1000.0, 0.0], abs=1e-6)


@pytest.mark.parametrize("lat_deg", [-90, -60, -10, 0, 12.97, 45, 80, 90])
@pytest.mark.parametrize("height", [-100.0, 0.0, 500e3, 36000e3])
def test_round_trip(lat_deg, height):
    lat, lon = math.radians(lat_deg), math.radians(77.59)
    r = geo.geodetic_to_ecef(lat, lon, height)
    lat2, lon2, h2 = geo.ecef_to_geodetic(r)
    assert lat2 == pytest.approx(lat, abs=1e-10)
    if abs(lat_deg) < 90:
        assert lon2 == pytest.approx(lon, abs=1e-10)
    assert h2 == pytest.approx(height, abs=1e-4)


@pytest.mark.orekit_data
def test_matches_orekit():
    orekit_init.start()
    from org.hipparchus.geometry.euclidean.threed import Vector3D
    from org.orekit.bodies import OneAxisEllipsoid
    from org.orekit.frames import FramesFactory
    from org.orekit.time import AbsoluteDate
    from org.orekit.utils import IERSConventions

    itrf = FramesFactory.getITRF(IERSConventions.IERS_2010, True)
    body = OneAxisEllipsoid(c.R_EARTH, c.F_EARTH, itrf)
    r = np.array([4.0e6, 3.0e6, 4.5e6])
    point = body.transform(Vector3D(*[float(v) for v in r]), itrf, AbsoluteDate.J2000_EPOCH)
    lat, lon, h = geo.ecef_to_geodetic(r)
    assert lat == pytest.approx(float(point.getLatitude()), abs=1e-9)
    assert lon == pytest.approx(float(point.getLongitude()), abs=1e-9)
    assert h == pytest.approx(float(point.getAltitude()), abs=1e-3)