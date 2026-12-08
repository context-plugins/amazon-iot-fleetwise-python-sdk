from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_BATCH_CREATE_VEHICLE = "IoTAutobahnControlPlane.BatchCreateVehicle"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
