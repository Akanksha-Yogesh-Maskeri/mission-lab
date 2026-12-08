import math

import numpy as np
import pytest

from missionlab import orekit_init
from missionlab import rotation as rot
from missionlab import timescales as ts


def test_gmst_at_j2000():
    # 280.46061837 deg is the standard value at 1 Jan 2000, 12:00
    assert math.degrees(rot.gmst_angle(ts.J2000_JD)) == pytest.approx(280.46061837, abs=1e-6)


def test_gmst_book_example():
    # Vallado, example on GMST: 20 Aug 1992, 12:14 UT1 (check the value in your edition)
    jd = ts.julian_date(1992, 8, 20, 12, 14, 0.0)
    assert math.degrees(rot.gmst_angle(jd)) == pytest.approx(152.578787810, abs=1e-5)


def test_gmst_gain_per_solar_day():
    # Earth turns 360 deg plus about 0.9856 deg in one solar day (step 1 of M0)
    jd = ts.julian_date(2026, 12, 1)
    gain = (rot.gmst_angle(jd + 1.0) - rot.gmst_angle(jd)) % (2 * math.pi)
    assert math.degrees(gain) == pytest.approx(0.98564737, abs=1e-6)


def test_rotation_matrix_is_a_proper_rotation():
    m = rot.rotation_z(0.7)
    assert np.allclose(m @ m.T, np.eye(3))
    assert np.linalg.det(m) == pytest.approx(1.0)


def test_rotation_keeps_length_and_z():
    jd = ts.julian_date(2026, 12, 1, 6, 30, 0.0)
    r = np.array([1.0e6, 2.0e6, 3.0e6])
    out = rot.eci_to_ecef(r, jd)
    assert np.linalg.norm(out) == pytest.approx(np.linalg.norm(r))
    assert out[2] == pytest.approx(r[2])


@pytest.mark.orekit_data
def test_gmst_matches_orekit():
    orekit_init.start()
    from org.orekit.time import AbsoluteDate, TimeScalesFactory
    from org.orekit.utils import IERSConventions

    ut1 = TimeScalesFactory.getUT1(IERSConventions.IERS_2010, True)
    date = AbsoluteDate(2026, 12, 1, 0, 0, 0.0, ut1)
    orekit_angle = float(IERSConventions.IERS_2010.getGMSTFunction(ut1).value(date))
    mine = rot.gmst_angle(ts.julian_date(2026, 12, 1))
    difference = math.remainder(mine - orekit_angle, 2 * math.pi)
    assert abs(difference) < 1e-5     # about 2 arcseconds