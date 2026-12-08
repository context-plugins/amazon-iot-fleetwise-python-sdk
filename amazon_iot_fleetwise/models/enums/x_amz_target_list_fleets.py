from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFleets(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_FLEETS = "IoTAutobahnControlPlane.ListFleets"

    __str__ = str.__str__


XAmzTargetListFleetsOrStr: TypeAlias = Annotated[XAmzTargetListFleets | str, open_enum_validator(XAmzTargetListFleets)]
