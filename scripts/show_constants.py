from missionlab import constants as c

print(f"Polar radius : {c.R_POLAR:.3f} m")
print(f"e squared    : {c.E2_EARTH:.11f}")
print(f"Sidereal day : {c.SIDEREAL_DAY:.2f} s")
print(f"Bulge        : {(c.R_EARTH - c.R_POLAR) / 1000:.2f} km")