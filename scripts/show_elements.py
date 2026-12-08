"""Print the step 5 results: elements <-> position and velocity.

Abbreviations used in this file:
    ECI = Earth-Centred Inertial
"""
import math

import numpy as np

from missionlab import elements as el

print("Vallado example: position and velocity -> elements")
r = np.array([6524.834, 6862.875, 6448.296]) * 1e3
v = np.array([4.901327, 5.533756, -1.976341]) * 1e3
a, e, i, raan, argp, nu = el.cartesian_to_elements(r, v)
print(f"a    = {a / 1e3:10.3f} km")
print(f"e    = {e:10.6f}")
print(f"i    = {math.degrees(i):10.4f} deg")
print(f"raan = {math.degrees(raan):10.4f} deg")
print(f"argp = {math.degrees(argp):10.4f} deg")
print(f"nu   = {math.degrees(nu):10.4f} deg")

print("\nGPS-like orbit: elements -> position and velocity")
r, v = el.elements_to_cartesian(26560e3, 0.01, math.radians(55), math.radians(40),
                                math.radians(75), math.radians(200))
print("r (km)  :", np.round(r / 1e3, 3))
print("v (km/s):", np.round(v / 1e3, 5))
print("speed   :", round(float(np.linalg.norm(v)) / 1e3, 4), "km/s")