import pytest

from missionlab import constants as c
from missionlab import orekit_init


def test_constants_match_orekit():
    orekit_init.start(load_data=False)
    from org.orekit.utils import Constants

    assert c.MU_EARTH == pytest.approx(Constants.WGS84_EARTH_MU)
    assert c.R_EARTH == pytest.approx(Constants.WGS84_EARTH_EQUATORIAL_RADIUS)
    assert c.F_EARTH == pytest.approx(Constants.WGS84_EARTH_FLATTENING)
    assert c.OMEGA_EARTH == pytest.approx(Constants.WGS84_EARTH_ANGULAR_VELOCITY)


def test_polar_radius():
    assert c.R_POLAR == pytest.approx(6356752.314, abs=0.001)