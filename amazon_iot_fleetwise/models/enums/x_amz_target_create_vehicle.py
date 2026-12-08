from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateVehicle(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_VEHICLE = "IoTAutobahnControlPlane.CreateVehicle"

    __str__ = str.__str__


XAmzTargetCreateVehicleOrStr: TypeAlias = Annotated[
    XAmzTargetCreateVehicle | str, open_enum_validator(XAmzTargetCreateVehicle)
]
