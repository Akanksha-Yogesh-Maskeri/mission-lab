"""Run from the project folder: python scripts/check_setup.py"""
import sys
from importlib.metadata import version

from missionlab import orekit_init
from missionlab.twobody import period_closure

print("Python        ", sys.version.split()[0])
print("orekit-jpype  ", version("orekit-jpype"))

period, gap = period_closure()
print(f"Step 1 OK      Orekit runs: period {period:.1f} s, closure {gap:.2e} m")

orekit_init.start()
from org.orekit.frames import FramesFactory  # noqa: E402
from org.orekit.time import AbsoluteDate, TimeScalesFactory  # noqa: E402
from org.orekit.utils import IERSConventions  # noqa: E402

utc = TimeScalesFactory.getUTC()
date = AbsoluteDate(2026, 12, 1, 0, 0, 0.0, utc)
itrf = FramesFactory.getITRF(IERSConventions.IERS_2010, True)
FramesFactory.getEME2000().getTransformTo(itrf, date)
print("Step 2 OK      Orekit data loaded: UTC and Earth-fixed frame work")
