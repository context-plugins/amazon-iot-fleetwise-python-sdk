from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetStateTemplate(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_STATE_TEMPLATE = "IoTAutobahnControlPlane.GetStateTemplate"

    __str__ = str.__str__


XAmzTargetGetStateTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetGetStateTemplate | str, open_enum_validator(XAmzTargetGetStateTemplate)
]
