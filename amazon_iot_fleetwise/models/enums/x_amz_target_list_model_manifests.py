from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListModelManifests(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_MODEL_MANIFESTS = "IoTAutobahnControlPlane.ListModelManifests"

    __str__ = str.__str__


XAmzTargetListModelManifestsOrStr: TypeAlias = Annotated[
    XAmzTargetListModelManifests | str, open_enum_validator(XAmzTargetListModelManifests)
]
