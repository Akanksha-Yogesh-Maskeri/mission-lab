"""Step 6 test: our simple rotation versus Orekit, with sensible limits.

Abbreviations used in this file:
    TOD  = True Of Date, GTOD = Greenwich True Of Date, ITRF = International
    Terrestrial Reference Frame, EME2000 = Earth Mean Equator and Equinox of 2000
(see scripts/validate_frames.py for the full explanation)
"""
import importlib.util
from pathlib import Path

import pytest


def _load_gaps():
    path = Path(__file__).resolve().parents[1] / "scripts" / "validate_frames.py"
    spec = importlib.util.spec_from_file_location("validate_frames", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.gaps_in_metres


@pytest.mark.orekit_data
def test_rotation_formula_is_within_two_kilometres_of_orekit():
    """Comparison B: only the sidereal-angle step. Limit covers the equation of
    the equinoxes (about 0.6 km at 7000 km radius), which our model leaves out."""
    gaps_in_metres = _load_gaps()

    for year in (2000, 2010, 2020):
        _, only = gaps_in_metres(year, 1, 1)
        assert only < 2000.0


@pytest.mark.orekit_data
def test_full_chain_gap_is_dominated_by_precession_and_stays_below_100_km():
    """Comparison A: since J2000 precession has grown to about 0.4 degrees,
    which is about 46 km at 7000 km radius."""
    gaps_in_metres = _load_gaps()

    full, _ = gaps_in_metres(2026, 12, 1)
    assert 10e3 < full < 100e3