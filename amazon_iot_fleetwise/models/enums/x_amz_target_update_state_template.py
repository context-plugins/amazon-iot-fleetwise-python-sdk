from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateStateTemplate(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_STATE_TEMPLATE = "IoTAutobahnControlPlane.UpdateStateTemplate"

    __str__ = str.__str__


XAmzTargetUpdateStateTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateStateTemplate | str, open_enum_validator(XAmzTargetUpdateStateTemplate)
]
