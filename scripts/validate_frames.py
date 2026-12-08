"""Step 6: how far is our simple Earth rotation from Orekit's full one?

Takes one position (7000 km from the Earth's centre, on the inertial x axis)
and turns it into Earth-fixed coordinates two ways:
  1. our simple rotation about the polar axis by the Greenwich Mean Sidereal
     Time angle (rotation.py);
  2. Orekit's frame transforms.
The difference between the two answers, in metres, is the error of the simple
model. Two comparisons are printed:
  A. FULL CHAIN: Orekit EME2000 -> ITRF (precession, nutation, Earth rotation,
     polar motion all included). Shows the total error of the simple model.
  B. ROTATION ONLY: Orekit TOD -> GTOD (the same step as ours, without
     precession). Shows how good the sidereal-angle formula itself is.

Run:  python scripts\\validate_frames.py   (needs the Orekit data files)

Abbreviations used in this file:
    ECI    = Earth-Centred Inertial
    ECEF   = Earth-Centred, Earth-Fixed
    EME2000 = Earth Mean Equator and Equinox of the year 2000 (inertial frame)
    ITRF   = International Terrestrial Reference Frame (Earth-fixed, full model)
    TOD    = True Of Date (inertial frame using the true equator and equinox
             of the date, so precession and nutation are already removed)
    GTOD   = Greenwich True Of Date (TOD turned by the Greenwich apparent
             sidereal angle; Earth-fixed, without polar motion)
    UTC    = Coordinated Universal Time
"""
import numpy as np

from missionlab import orekit_init
from missionlab import rotation as rot
from missionlab import timescales as ts

orekit_init.start()
from org.hipparchus.geometry.euclidean.threed import Vector3D  # noqa: E402
from org.orekit.frames import FramesFactory  # noqa: E402
from org.orekit.time import AbsoluteDate, TimeScalesFactory  # noqa: E402
from org.orekit.utils import IERSConventions  # noqa: E402

CONVENTIONS = IERSConventions.IERS_2010
UTC = TimeScalesFactory.getUTC()
EME2000 = FramesFactory.getEME2000()
ITRF = FramesFactory.getITRF(CONVENTIONS, True)
TOD = FramesFactory.getTOD(CONVENTIONS, True)
GTOD = FramesFactory.getGTOD(CONVENTIONS, True)

R_ECI = np.array([7000e3, 0.0, 0.0])


def orekit_position(frame_from, frame_to, year, month, day):
    date = AbsoluteDate(year, month, day, 0, 0, 0.0, UTC)
    transform = frame_from.getTransformTo(frame_to, date)
    out = transform.transformPosition(Vector3D(*[float(v) for v in R_ECI]))
    return np.array([out.getX(), out.getY(), out.getZ()])


def gaps_in_metres(year, month, day):
    ours = rot.eci_to_ecef(R_ECI, ts.julian_date(year, month, day))
    full = np.linalg.norm(ours - orekit_position(EME2000, ITRF, year, month, day))
    only = np.linalg.norm(ours - orekit_position(TOD, GTOD, year, month, day))
    return full, only


if __name__ == "__main__":
    print("Gap between our simple rotation and Orekit, for a point 7000 km from the centre")
    print(f"{'date':12s} {'A: full chain (km)':>20s} {'B: rotation only (m)':>22s}")
    for year in (2000, 2005, 2010, 2015, 2020, 2025):
        full, only = gaps_in_metres(year, 1, 1)
        print(f"{year}-01-01   {full / 1000:20.2f} {only:22.1f}")
    full, only = gaps_in_metres(2026, 12, 1)
    print(f"2026-12-01   {full / 1000:20.2f} {only:22.1f}")