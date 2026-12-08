from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFleet(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_FLEET = "IoTAutobahnControlPlane.DeleteFleet"

    __str__ = str.__str__


XAmzTargetDeleteFleetOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteFleet | str, open_enum_validator(XAmzTargetDeleteFleet)
]
