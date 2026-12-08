"""Tests for elements.py.

Abbreviations used in this file:
    ECI = Earth-Centred Inertial
    a, e, i, raan, argp, nu: see elements.py
"""
import math

import numpy as np
import pytest

from missionlab import constants as c
from missionlab import elements as el
from missionlab import orekit_init


def test_circular_equatorial_orbit_by_hand():
    a = 7000e3
    r, v = el.elements_to_cartesian(a, 0.0, 0.0, 0.0, 0.0, 0.0)
    assert r == pytest.approx([a, 0.0, 0.0])
    assert v == pytest.approx([0.0, math.sqrt(c.MU_EARTH / a), 0.0])


def test_vallado_example_position_velocity_to_elements():
    """Vallado example: r, v given in km and km/s, elements known from the book."""
    r = np.array([6524.834, 6862.875, 6448.296]) * 1e3
    v = np.array([4.901327, 5.533756, -1.976341]) * 1e3
    a, e, i, raan, argp, nu = el.cartesian_to_elements(r, v)
    assert a / 1e3 == pytest.approx(36127.343, abs=0.5)
    assert e == pytest.approx(0.832853, abs=1e-5)
    assert math.degrees(i) == pytest.approx(87.870, abs=2e-3)
    assert math.degrees(raan) == pytest.approx(227.898, abs=1e-2)
    assert math.degrees(argp) == pytest.approx(53.38, abs=1e-2)
    assert math.degrees(nu) == pytest.approx(92.335, abs=1e-2)


@pytest.mark.parametrize("e", [0.0, 0.001, 0.2, 0.7])
@pytest.mark.parametrize("i_deg", [0.0, 28.5, 97.8, 180.0])
def test_round_trip(e, i_deg):
    a = 26560e3
    angles = (math.radians(i_deg), math.radians(40.0), math.radians(75.0), math.radians(200.0))
    r, v = el.elements_to_cartesian(a, e, *angles)
    a2, e2, i2, raan2, argp2, nu2 = el.cartesian_to_elements(r, v)
    r2, v2 = el.elements_to_cartesian(a2, e2, i2, raan2, argp2, nu2)
    assert a2 == pytest.approx(a, rel=1e-10)
    assert e2 == pytest.approx(e, abs=1e-9)
    assert r2 == pytest.approx(r, abs=1e-4)
    assert v2 == pytest.approx(v, abs=1e-7)


def test_energy_and_angular_momentum_are_conserved_by_conversion():
    a, e = 12000e3, 0.3
    r, v = el.elements_to_cartesian(a, e, 0.9, 1.0, 2.0, 3.0)
    assert np.linalg.norm(np.cross(r, v)) == pytest.approx(math.sqrt(c.MU_EARTH * a * (1 - e ** 2)))
    assert np.dot(v, v) / 2 - c.MU_EARTH / np.linalg.norm(r) == pytest.approx(-c.MU_EARTH / (2 * a))


@pytest.mark.orekit_data
def test_matches_orekit():
    orekit_init.start()
    from org.orekit.frames import FramesFactory
    from org.orekit.orbits import KeplerianOrbit
    from org.orekit.time import AbsoluteDate
    try:
        from org.orekit.orbits import PositionAngleType as AngleType
    except ImportError:
        from org.orekit.orbits import PositionAngle as AngleType

    a, e = 26560e3, 0.2
    i, raan, argp, nu = (math.radians(x) for x in (55.0, 40.0, 75.0, 200.0))
    orbit = KeplerianOrbit(a, e, i, argp, raan, nu, AngleType.TRUE,
                           FramesFactory.getEME2000(), AbsoluteDate.J2000_EPOCH, c.MU_EARTH)
    pv = orbit.getPVCoordinates()
    r_ref = np.array([pv.getPosition().getX(), pv.getPosition().getY(), pv.getPosition().getZ()])
    v_ref = np.array([pv.getVelocity().getX(), pv.getVelocity().getY(), pv.getVelocity().getZ()])
    r, v = el.elements_to_cartesian(a, e, i, raan, argp, nu)
    assert r == pytest.approx(r_ref, abs=1e-3)
    assert v == pytest.approx(v_ref, abs=1e-6)