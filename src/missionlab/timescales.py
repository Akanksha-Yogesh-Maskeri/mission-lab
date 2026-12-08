"""Time scales and Julian dates. Times are plain numbers of seconds or days.

Abbreviations used in this file
-------------------------------
UTC  = Coordinated Universal Time. The civil clock. It gets leap seconds.
TAI  = International Atomic Time (from the French, Temps Atomique International).
       A continuous count of seconds from atomic clocks. It never jumps.
TT   = Terrestrial Time. Used for planet and Earth-frame calculations.
GPS  = Global Positioning System time. The clock used by the GPS satellites.
JD   = Julian Date. A count of days, used to turn a date and time into one number.
MJD  = Modified Julian Date. JD minus 2400000.5, which gives smaller numbers.
J2000 = The reference moment of 1 January 2000 at 12:00 TT.
s    = seconds.
"""

# TAI minus UTC, in seconds. Valid from 1 January 2017 until the next leap second.
LEAP_SECONDS = 37.0
# TT minus TAI, in seconds. Fixed by definition.
TT_MINUS_TAI = 32.184
# TAI minus GPS time, in seconds. Fixed by definition.
TAI_MINUS_GPS = 19.0

# Julian Date minus Modified Julian Date, in days.
MJD_OFFSET = 2400000.5
# Julian Date of the J2000 moment (1 January 2000, 12:00 TT).
J2000_JD = 2451545.0


def julian_date(year, month, day, hour=0, minute=0, second=0.0):
    """Julian Date (JD) for a calendar date, valid for the years 1901 to 2099."""
    whole = (367 * year
             - int(7 * (year + int((month + 9) / 12)) / 4)
             + int(275 * month / 9)
             + day + 1721013.5)
    return whole + (hour + minute / 60.0 + second / 3600.0) / 24.0


def mjd(jd):
    """Modified Julian Date (MJD) from Julian Date (JD)."""
    return jd - MJD_OFFSET


def offset_from_utc(scale):
    """Seconds to add to a UTC clock reading to get the reading in another scale.

    scale is one of "UTC", "TAI", "GPS" or "TT" (see the list at the top).
    """
    offsets = {
        "UTC": 0.0,                            # Coordinated Universal Time
        "TAI": LEAP_SECONDS,                   # International Atomic Time
        "GPS": LEAP_SECONDS - TAI_MINUS_GPS,   # Global Positioning System time
        "TT": LEAP_SECONDS + TT_MINUS_TAI,     # Terrestrial Time
    }
    return offsets[scale]