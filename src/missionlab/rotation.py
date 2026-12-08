"""Earth's rotation: turning inertial coordinates into Earth-fixed coordinates.

Abbreviations used in this file
-------------------------------
ECI   = Earth-Centred Inertial frame. Axes fixed relative to the stars.
ECEF  = Earth-Centred Earth-Fixed frame. Axes turn with the Earth.
GMST  = Greenwich Mean Sidereal Time. The angle between the stars' x-axis and
        the Greenwich meridian, in radians here.
UT1   = Universal Time 1. Time defined by Earth's actual spin. UTC is kept
        within 0.9 s of it. This file treats UTC as UT1.
JD    = Julian Date, in days.
T     = Julian centuries since J2000, used inside the GMST formula.
J2000 = 1 January 2000, 12:00 TT.
rad   = radians.  s = seconds.  deg = degrees.

This is the simple model: one turn about the z-axis. It ignores precession,
nutation and polar motion (see the notes in the guide for step 3).
"""
import math

import numpy as np

from missionlab import timescales as ts


def gmst_angle(jd_ut1):
    """Greenwich Mean Sidereal Time (GMST) in rad, between 0 and 2*pi.

    jd_ut1 is the Julian Date (JD) of the moment, read on the UT1 clock.
    """
    t = (jd_ut1 - ts.J2000_JD) / 36525.0
    gmst_seconds = (67310.54841
                    + (876600.0 * 3600.0 + 8640184.812866) * t
                    + 0.093104 * t**2
                    - 6.2e-6 * t**3)
    # 86400 s of sidereal time make a full turn of 360 deg, so 1 s = 1/240 deg
    gmst_deg = (gmst_seconds % 86400.0) / 240.0
    return math.radians(gmst_deg)


def rotation_z(angle):
    """3x3 matrix that turns the axes by angle (rad) about the z-axis.

    Applied to a vector written in the old axes, it gives the same vector
    written in the new, turned axes.
    """
    c, s = math.cos(angle), math.sin(angle)
    return np.array([[c, s, 0.0],
                     [-s, c, 0.0],
                     [0.0, 0.0, 1.0]])


def eci_to_ecef(r_eci, jd_ut1):
    """Position vector in ECEF (m) from position vector in ECI (m)."""
    return rotation_z(gmst_angle(jd_ut1)) @ np.asarray(r_eci, dtype=float)