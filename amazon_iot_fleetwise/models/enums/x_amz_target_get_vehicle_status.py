from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetVehicleStatus(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_VEHICLE_STATUS = "IoTAutobahnControlPlane.GetVehicleStatus"

    __str__ = str.__str__


XAmzTargetGetVehicleStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetVehicleStatus | str, open_enum_validator(XAmzTargetGetVehicleStatus)
]
