from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFleetsForVehicle(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_FLEETS_FOR_VEHICLE = "IoTAutobahnControlPlane.ListFleetsForVehicle"

    __str__ = str.__str__


XAmzTargetListFleetsForVehicleOrStr: TypeAlias = Annotated[
    XAmzTargetListFleetsForVehicle | str, open_enum_validator(XAmzTargetListFleetsForVehicle)
]
