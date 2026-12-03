"""Start the Java machine behind Orekit once per Python process.

Call start() before any ``from org.orekit...`` import.
"""
import os

import jpype
import orekit_jpype


def start(load_data: bool = True) -> None:
    if not jpype.isJVMStarted():
        try:
            import jdk4py  # Java shipped as a Python package

            os.environ["JAVA_HOME"] = str(jdk4py.JAVA_HOME)
        except ImportError:
            pass  # fall back to a Java already installed on the computer
        orekit_jpype.initVM()
    if load_data:
        _load_data()


_data_loaded = False


def _load_data() -> None:
    global _data_loaded
    if _data_loaded:
        return
    try:
        import orekitdata  # noqa: F401
    except ImportError as err:
        raise RuntimeError(
            "Orekit data is missing. Run: pip install "
            "git+https://gitlab.orekit.org/orekit/orekit-data.git"
        ) from err
    from orekit_jpype.pyhelpers import setup_orekit_data

    setup_orekit_data(from_pip_library=True)
    _data_loaded = True
