from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListVehiclesInFleet(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_VEHICLES_IN_FLEET = "IoTAutobahnControlPlane.ListVehiclesInFleet"

    __str__ = str.__str__


XAmzTargetListVehiclesInFleetOrStr: TypeAlias = Annotated[
    XAmzTargetListVehiclesInFleet | str, open_enum_validator(XAmzTargetListVehiclesInFleet)
]
