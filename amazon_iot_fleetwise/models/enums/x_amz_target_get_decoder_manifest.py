from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDecoderManifest(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_DECODER_MANIFEST = "IoTAutobahnControlPlane.GetDecoderManifest"

    __str__ = str.__str__


XAmzTargetGetDecoderManifestOrStr: TypeAlias = Annotated[
    XAmzTargetGetDecoderManifest | str, open_enum_validator(XAmzTargetGetDecoderManifest)
]
