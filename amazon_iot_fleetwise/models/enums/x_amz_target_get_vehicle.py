from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetVehicle(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_VEHICLE = "IoTAutobahnControlPlane.GetVehicle"

    __str__ = str.__str__


XAmzTargetGetVehicleOrStr: TypeAlias = Annotated[XAmzTargetGetVehicle | str, open_enum_validator(XAmzTargetGetVehicle)]
