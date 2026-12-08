# Module M0 requirements

Each requirement has an identifier, a statement, how it is verified, and the
test that checks it. "Orekit" is the open-source space-flight library used as
an independent reference.

| ID | Requirement | Verification | Test file |
|---|---|---|---|
| M0-R1 | The package shall hold the WGS84 (World Geodetic System 1984) constants in one file, with derived values computed from them, not typed in. | Comparison with Orekit constants; polar radius to 1 mm | `tests/test_constants.py` |
| M0-R2 | The package shall convert a calendar date and time to Julian Date and Modified Julian Date. | Comparison with Orekit date components; JD of J2000 equals 2 451 545.0 | `tests/test_timescales.py` |
| M0-R3 | The package shall convert between UTC, GPS, TAI and TT using fixed offsets (37 s leap seconds). | Comparison with Orekit TT-TAI and, with data, UTC offsets | `tests/test_timescales.py` |
| M0-R4 | The package shall compute the Greenwich Mean Sidereal Time angle to within 2 arcseconds of Orekit. | Textbook values (J2000, Vallado example); Orekit comparison, 1e-5 rad | `tests/test_rotation.py` |
| M0-R5 | The package shall rotate inertial vectors to Earth-fixed vectors preserving length and the z component. | Property tests | `tests/test_rotation.py` |
| M0-R6 | The package shall convert between Earth-fixed x, y, z and geodetic latitude, longitude, height, round trip within 0.1 mm in height and 1e-10 rad in latitude. | Round trips (8 latitudes, 4 heights); Orekit comparison | `tests/test_geodesy.py` |
| M0-R7 | The package shall convert between classical orbital elements and inertial position and velocity, including circular and equatorial orbits. | Textbook example; round trips; conservation of energy and angular momentum; Orekit comparison | `tests/test_elements.py` |
| M0-R8 | The error of the simple rotation relative to Orekit's full transform shall be measured and documented. Rotation-only error below 2 km at 7000 km radius. | Comparison B in `scripts/validate_frames.py` | `tests/test_frames_validation.py` |
| M0-R9 | The whole test suite shall run on a fresh computer and in GitHub Actions without manual steps beyond the documented setup. | Green tick on the main branch | `.github/workflows/tests.yml` |
| M0-R10 | Every source file shall write abbreviations out in full in its docstring. | Review | all files |
