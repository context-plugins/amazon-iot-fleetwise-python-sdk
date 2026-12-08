from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateVehicleFleet(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_ASSOCIATE_VEHICLE_FLEET = "IoTAutobahnControlPlane.AssociateVehicleFleet"

    __str__ = str.__str__


XAmzTargetAssociateVehicleFleetOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateVehicleFleet | str, open_enum_validator(XAmzTargetAssociateVehicleFleet)
]
