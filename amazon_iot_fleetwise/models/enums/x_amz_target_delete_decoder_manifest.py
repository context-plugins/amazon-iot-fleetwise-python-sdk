from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDecoderManifest(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_DECODER_MANIFEST = "IoTAutobahnControlPlane.DeleteDecoderManifest"

    __str__ = str.__str__


XAmzTargetDeleteDecoderManifestOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDecoderManifest | str, open_enum_validator(XAmzTargetDeleteDecoderManifest)
]
