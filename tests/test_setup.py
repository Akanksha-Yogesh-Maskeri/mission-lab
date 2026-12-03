import pytest

from missionlab import orekit_init
from missionlab.twobody import period_closure


def test_orbit_closes_after_one_period():
    period, gap = period_closure()
    assert 5700 < period < 5760
    assert gap < 1e-3


@pytest.mark.orekit_data
def test_orekit_data_gives_utc():
    orekit_init.start()
    from org.orekit.time import TimeScalesFactory

    assert TimeScalesFactory.getUTC() is not None
