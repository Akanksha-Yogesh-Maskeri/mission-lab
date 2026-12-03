from missionlab import orekit_init
orekit_init.start()

from org.orekit.utils import Constants
print(Constants.WGS84_EARTH_MU)