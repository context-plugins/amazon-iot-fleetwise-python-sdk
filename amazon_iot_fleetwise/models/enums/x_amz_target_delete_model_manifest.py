from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteModelManifest(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_MODEL_MANIFEST = "IoTAutobahnControlPlane.DeleteModelManifest"

    __str__ = str.__str__


XAmzTargetDeleteModelManifestOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteModelManifest | str, open_enum_validator(XAmzTargetDeleteModelManifest)
]
