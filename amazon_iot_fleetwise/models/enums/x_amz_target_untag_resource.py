from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUntagResource(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_UNTAG_RESOURCE = "IoTAutobahnControlPlane.UntagResource"

    __str__ = str.__str__


XAmzTargetUntagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetUntagResource | str, open_enum_validator(XAmzTargetUntagResource)
]
