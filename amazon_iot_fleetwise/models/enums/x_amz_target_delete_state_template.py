from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteStateTemplate(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_STATE_TEMPLATE = "IoTAutobahnControlPlane.DeleteStateTemplate"

    __str__ = str.__str__


XAmzTargetDeleteStateTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteStateTemplate | str, open_enum_validator(XAmzTargetDeleteStateTemplate)
]
