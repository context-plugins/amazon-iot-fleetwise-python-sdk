from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutLoggingOptions(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_PUT_LOGGING_OPTIONS = "IoTAutobahnControlPlane.PutLoggingOptions"

    __str__ = str.__str__


XAmzTargetPutLoggingOptionsOrStr: TypeAlias = Annotated[
    XAmzTargetPutLoggingOptions | str, open_enum_validator(XAmzTargetPutLoggingOptions)
]
