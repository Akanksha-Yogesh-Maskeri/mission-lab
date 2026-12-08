import math

from missionlab import rotation as rot
from missionlab import timescales as ts

jd = ts.julian_date(2026, 12, 1)    # 1 Dec 2026, 00:00 (UTC treated as UT1)
gmst = rot.gmst_angle(jd)
print(f"GMST on 1 Dec 2026 00:00 : {math.degrees(gmst):.4f} deg")

r_eci = [7000e3, 0.0, 0.0]          # a point 7000 km from Earth's centre on the inertial x-axis
r_ecef = rot.eci_to_ecef(r_eci, jd)
print(f"ECI  (km): {[round(v / 1000, 1) for v in r_eci]}")
print(f"ECEF (km): {[round(float(v) / 1000, 1) for v in r_ecef]}")

lon = math.degrees(math.atan2(r_ecef[1], r_ecef[0]))
print(f"Longitude of that point  : {lon:.2f} deg (east is positive)")

one_day = rot.gmst_angle(jd + 1.0) - gmst
print(f"GMST gain in one solar day: {math.degrees(one_day % (2 * math.pi)):.6f} deg beyond 360")