from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchUpdateVehicle(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_BATCH_UPDATE_VEHICLE = "IoTAutobahnControlPlane.BatchUpdateVehicle"

    __str__ = str.__str__


XAmzTargetBatchUpdateVehicleOrStr: TypeAlias = Annotated[
    XAmzTargetBatchUpdateVehicle | str, open_enum_validator(XAmzTargetBatchUpdateVehicle)
]
