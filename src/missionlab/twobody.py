"""Small two-body helpers used by the setup check."""
import math

from missionlab import orekit_init


def period_closure(altitude_m: float = 550e3) -> tuple[float, float]:
    """Propagate a circular-like orbit for one period with Orekit.

    Returns (period in seconds, distance in metres between start and end).
    Needs no Orekit data files.
    """
    orekit_init.start(load_data=False)
    from org.orekit.frames import FramesFactory
    from org.orekit.orbits import KeplerianOrbit, PositionAngleType
    from org.orekit.propagation.analytical import KeplerianPropagator
    from org.orekit.time import AbsoluteDate, TimeScalesFactory
    from org.orekit.utils import Constants

    mu = Constants.WGS84_EARTH_MU
    a = Constants.WGS84_EARTH_EQUATORIAL_RADIUS + altitude_m
    frame = FramesFactory.getEME2000()
    t0 = AbsoluteDate(2027, 1, 1, 0, 0, 0.0, TimeScalesFactory.getTAI())
    orbit = KeplerianOrbit(a, 1e-3, math.radians(97.6), 0.0, 0.0, 0.0,
                           PositionAngleType.MEAN, frame, t0, mu)
    period = 2.0 * math.pi * math.sqrt(a**3 / mu)
    propagator = KeplerianPropagator(orbit)
    start = propagator.propagate(t0).getPVCoordinates(frame).getPosition()
    end = propagator.propagate(t0.shiftedBy(period)).getPVCoordinates(frame).getPosition()
    return period, float(start.distance(end))
