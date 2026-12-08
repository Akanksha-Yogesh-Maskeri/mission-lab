"""Earth constants from WGS84. SI units: metres, seconds, radians.

Abbreviations used in this file
-------------------------------
WGS84 = World Geodetic System 1984. The standard model of Earth's size and shape.
MU    = The Greek letter mu: gravitational parameter, G x (mass of Earth).
R     = Radius.
F     = Flattening: how much Earth is squashed at the poles.
E2    = Eccentricity squared: another way to describe the squashing.
OMEGA = The Greek letter omega: rotation rate.
m     = metres.  s = seconds.  rad = radians.
"""
import math

MU_EARTH = 3.986004418e14           # Earth's gravitational parameter, m^3/s^2
R_EARTH = 6378137.0                 # Earth's equatorial radius, m
F_EARTH = 1.0 / 298.257223563       # Earth's flattening, no unit
OMEGA_EARTH = 7.292115e-5           # Earth's rotation rate, rad/s

# Values calculated from the ones above
R_POLAR = R_EARTH * (1.0 - F_EARTH)         # Earth's polar radius, m
E2_EARTH = F_EARTH * (2.0 - F_EARTH)        # Earth's eccentricity squared, no unit
SIDEREAL_DAY = 2.0 * math.pi / OMEGA_EARTH  # One turn of Earth relative to the stars, s