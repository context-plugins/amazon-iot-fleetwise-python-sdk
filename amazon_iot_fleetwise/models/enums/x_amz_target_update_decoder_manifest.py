from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDecoderManifest(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_DECODER_MANIFEST = "IoTAutobahnControlPlane.UpdateDecoderManifest"

    __str__ = str.__str__


XAmzTargetUpdateDecoderManifestOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDecoderManifest | str, open_enum_validator(XAmzTargetUpdateDecoderManifest)
]
