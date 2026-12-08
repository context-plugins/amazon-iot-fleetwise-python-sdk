from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetModelManifest(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_MODEL_MANIFEST = "IoTAutobahnControlPlane.GetModelManifest"

    __str__ = str.__str__


XAmzTargetGetModelManifestOrStr: TypeAlias = Annotated[
    XAmzTargetGetModelManifest | str, open_enum_validator(XAmzTargetGetModelManifest)
]
