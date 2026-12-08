from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFleet(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_FLEET = "IoTAutobahnControlPlane.UpdateFleet"

    __str__ = str.__str__


XAmzTargetUpdateFleetOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFleet | str, open_enum_validator(XAmzTargetUpdateFleet)
]
