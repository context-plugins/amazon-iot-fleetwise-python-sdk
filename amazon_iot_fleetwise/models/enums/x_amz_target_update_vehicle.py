from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateVehicle(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_VEHICLE = "IoTAutobahnControlPlane.UpdateVehicle"

    __str__ = str.__str__


XAmzTargetUpdateVehicleOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateVehicle | str, open_enum_validator(XAmzTargetUpdateVehicle)
]
