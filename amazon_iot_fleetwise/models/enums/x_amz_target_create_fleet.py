from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateFleet(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_FLEET = "IoTAutobahnControlPlane.CreateFleet"

    __str__ = str.__str__


XAmzTargetCreateFleetOrStr: TypeAlias = Annotated[
    XAmzTargetCreateFleet | str, open_enum_validator(XAmzTargetCreateFleet)
]
