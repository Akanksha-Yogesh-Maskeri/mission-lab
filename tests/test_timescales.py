import pytest

from missionlab import orekit_init
from missionlab import timescales as t


def test_julian_date_book_values():
    assert t.julian_date(2000, 1, 1, 12) == pytest.approx(2451545.0)
    assert t.julian_date(1996, 10, 26, 14, 20, 0.0) == pytest.approx(2450383.09722222)


def test_mjd_of_j2000():
    assert t.mjd(t.J2000_JD) == pytest.approx(51544.5)


def test_julian_date_matches_orekit():
    orekit_init.start(load_data=False)
    from org.orekit.time import DateComponents

    for y, m, d in [(2000, 1, 1), (2024, 2, 29), (2026, 12, 1)]:
        expected = DateComponents(y, m, d).getMJD()
        assert t.mjd(t.julian_date(y, m, d)) == pytest.approx(expected)


def test_tt_minus_tai_matches_orekit():
    orekit_init.start(load_data=False)
    from org.orekit.time import AbsoluteDate, TimeScalesFactory

    tai = TimeScalesFactory.getTAI()
    tt = TimeScalesFactory.getTT()
    same_label_tai = AbsoluteDate(2026, 12, 1, 0, 0, 0.0, tai)
    same_label_tt = AbsoluteDate(2026, 12, 1, 0, 0, 0.0, tt)
    # TT runs ahead of TAI: the same label in TT is 32.184 s earlier in time
    assert same_label_tai.durationFrom(same_label_tt) == pytest.approx(t.TT_MINUS_TAI)


@pytest.mark.orekit_data
def test_offsets_match_orekit_utc():
    orekit_init.start()
    from org.orekit.time import AbsoluteDate, TimeScalesFactory

    utc = TimeScalesFactory.getUTC()
    date_utc = AbsoluteDate(2026, 12, 1, 0, 0, 0.0, utc)
    scales = {"TAI": TimeScalesFactory.getTAI(), "GPS": TimeScalesFactory.getGPS(),
              "TT": TimeScalesFactory.getTT()}
    for name, scale in scales.items():
        same_label = AbsoluteDate(2026, 12, 1, 0, 0, 0.0, scale)
        assert date_utc.durationFrom(same_label) == pytest.approx(t.offset_from_utc(name))