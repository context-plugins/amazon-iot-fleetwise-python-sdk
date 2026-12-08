from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetFleet(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_FLEET = "IoTAutobahnControlPlane.GetFleet"

    __str__ = str.__str__


XAmzTargetGetFleetOrStr: TypeAlias = Annotated[XAmzTargetGetFleet | str, open_enum_validator(XAmzTargetGetFleet)]
