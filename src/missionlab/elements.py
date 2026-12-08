"""Orbital elements <-> position and velocity (step 5).

Converts between the six classical orbital elements and the position and
velocity vectors in an inertial frame (Earth-Centred Inertial, ECI), for
two-body (point-mass) motion. All angles are radians, lengths metres, speeds
metres per second.

Abbreviations used in this file:
    ECI   = Earth-Centred Inertial (axes fixed with respect to the stars)
    a     = semi-major axis
    e     = eccentricity
    i     = inclination
    raan  = right ascension of the ascending node
    argp  = argument of perigee
    nu    = true anomaly (angle from perigee to the satellite)
    mu    = gravitational parameter of the central body
    PQW   = perifocal frame (P toward perigee, Q 90 degrees ahead, W along the
            orbit normal)
"""
import math

import numpy as np

from missionlab.constants import MU_EARTH

_SMALL = 1e-11


def _rot_z(angle):
    c, s = math.cos(angle), math.sin(angle)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


def _rot_x(angle):
    c, s = math.cos(angle), math.sin(angle)
    return np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]])


def elements_to_cartesian(a, e, i, raan, argp, nu, mu=MU_EARTH):
    """Orbital elements -> (position, velocity) in the inertial frame."""
    p = a * (1.0 - e ** 2)                       # semi-latus rectum
    r_pqw = (p / (1.0 + e * math.cos(nu))) * np.array([math.cos(nu), math.sin(nu), 0.0])
    v_pqw = math.sqrt(mu / p) * np.array([-math.sin(nu), e + math.cos(nu), 0.0])
    to_inertial = _rot_z(raan) @ _rot_x(i) @ _rot_z(argp)
    return to_inertial @ r_pqw, to_inertial @ v_pqw


def _angle_between(u, v, reference):
    """Angle from u to v in [0, 2 pi); the sign of reference says which way is positive."""
    angle = math.acos(max(-1.0, min(1.0, float(u @ v) / (np.linalg.norm(u) * np.linalg.norm(v)))))
    return angle if reference >= 0.0 else 2.0 * math.pi - angle


def cartesian_to_elements(r, v, mu=MU_EARTH):
    """Position and velocity -> (a, e, i, raan, argp, nu).

    Special cases: for a circular orbit argp is set to 0 and nu is measured
    from the ascending node; for an equatorial orbit raan is set to 0 and the
    reference direction is the inertial x axis.
    """
    r = np.asarray(r, dtype=float)
    v = np.asarray(v, dtype=float)
    r_norm, v_norm = np.linalg.norm(r), np.linalg.norm(v)
    h = np.cross(r, v)                                   # angular momentum
    node = np.cross([0.0, 0.0, 1.0], h)                  # points to the ascending node
    e_vec = ((v_norm ** 2 - mu / r_norm) * r - float(r @ v) * v) / mu
    e = float(np.linalg.norm(e_vec))
    a = -mu / (2.0 * (v_norm ** 2 / 2.0 - mu / r_norm))
    i = math.acos(h[2] / np.linalg.norm(h))
    equatorial = np.linalg.norm(node) < _SMALL * np.linalg.norm(h)
    circular = e < _SMALL
    if equatorial:
        node = np.array([1.0, 0.0, 0.0])
        raan = 0.0
    else:
        raan = math.atan2(node[1], node[0]) % (2.0 * math.pi)
    if circular:
        argp = 0.0
        nu = _angle_between(node, r, float(np.cross(node, r) @ h))
    else:
        argp = _angle_between(node, e_vec, float(np.cross(node, e_vec) @ h))
        nu = _angle_between(e_vec, r, float(r @ v))
    return a, e, i, raan, argp, nu