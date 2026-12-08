from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteVehicle(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_VEHICLE = "IoTAutobahnControlPlane.DeleteVehicle"

    __str__ = str.__str__


XAmzTargetDeleteVehicleOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteVehicle | str, open_enum_validator(XAmzTargetDeleteVehicle)
]
