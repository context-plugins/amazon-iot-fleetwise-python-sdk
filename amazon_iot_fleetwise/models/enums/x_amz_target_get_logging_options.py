from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLoggingOptions(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_LOGGING_OPTIONS = "IoTAutobahnControlPlane.GetLoggingOptions"

    __str__ = str.__str__


XAmzTargetGetLoggingOptionsOrStr: TypeAlias = Annotated[
    XAmzTargetGetLoggingOptions | str, open_enum_validator(XAmzTargetGetLoggingOptions)
]
