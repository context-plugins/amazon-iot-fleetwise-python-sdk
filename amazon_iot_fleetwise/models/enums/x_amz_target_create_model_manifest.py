from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateModelManifest(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_MODEL_MANIFEST = "IoTAutobahnControlPlane.CreateModelManifest"

    __str__ = str.__str__


XAmzTargetCreateModelManifestOrStr: TypeAlias = Annotated[
    XAmzTargetCreateModelManifest | str, open_enum_validator(XAmzTargetCreateModelManifest)
]
