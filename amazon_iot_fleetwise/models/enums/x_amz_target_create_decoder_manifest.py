from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDecoderManifest(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_DECODER_MANIFEST = "IoTAutobahnControlPlane.CreateDecoderManifest"

    __str__ = str.__str__


XAmzTargetCreateDecoderManifestOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDecoderManifest | str, open_enum_validator(XAmzTargetCreateDecoderManifest)
]
