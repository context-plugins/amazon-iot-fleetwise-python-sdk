from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateVehicleFleet(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_DISASSOCIATE_VEHICLE_FLEET = "IoTAutobahnControlPlane.DisassociateVehicleFleet"

    __str__ = str.__str__


XAmzTargetDisassociateVehicleFleetOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateVehicleFleet | str, open_enum_validator(XAmzTargetDisassociateVehicleFleet)
]
