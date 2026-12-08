"""Earth constants (WGS84). SI units: metres, seconds, radians."""
import math

MU_EARTH = 3.986004418e14           # gravitational parameter, m^3/s^2
R_EARTH = 6378137.0                 # equatorial radius, m
F_EARTH = 1.0 / 298.257223563       # flattening, no unit
OMEGA_EARTH = 7.292115e-5           # rotation rate, rad/s

# Values calculated from the ones above
R_POLAR = R_EARTH * (1.0 - F_EARTH)         # polar radius, m
E2_EARTH = F_EARTH * (2.0 - F_EARTH)        # eccentricity squared
SIDEREAL_DAY = 2.0 * math.pi / OMEGA_EARTH  # one turn of the Earth, s
