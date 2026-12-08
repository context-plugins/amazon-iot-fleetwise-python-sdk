from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListVehicles(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_VEHICLES = "IoTAutobahnControlPlane.ListVehicles"

    __str__ = str.__str__


XAmzTargetListVehiclesOrStr: TypeAlias = Annotated[
    XAmzTargetListVehicles | str, open_enum_validator(XAmzTargetListVehicles)
]
