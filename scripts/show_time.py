from missionlab import timescales as t

jd = t.julian_date(1996, 10, 26, 14, 20, 0.0)
print(f"Julian date 1996-10-26 14:20 : {jd:.8f}")
print(f"J2000 check                  : {t.julian_date(2000, 1, 1, 12):.1f}")
print(f"Modified JD                  : {t.mjd(jd):.8f}")
for scale in ("TAI", "GPS", "TT"):
    print(f"{scale} - UTC : {t.offset_from_utc(scale):.3f} s")