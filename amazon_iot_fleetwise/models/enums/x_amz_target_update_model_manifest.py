from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateModelManifest(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_MODEL_MANIFEST = "IoTAutobahnControlPlane.UpdateModelManifest"

    __str__ = str.__str__


XAmzTargetUpdateModelManifestOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateModelManifest | str, open_enum_validator(XAmzTargetUpdateModelManifest)
]
