from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListStateTemplates(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_STATE_TEMPLATES = "IoTAutobahnControlPlane.ListStateTemplates"

    __str__ = str.__str__


XAmzTargetListStateTemplatesOrStr: TypeAlias = Annotated[
    XAmzTargetListStateTemplates | str, open_enum_validator(XAmzTargetListStateTemplates)
]
