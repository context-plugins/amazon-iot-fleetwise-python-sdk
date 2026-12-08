from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetImportDecoderManifest(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_IMPORT_DECODER_MANIFEST = "IoTAutobahnControlPlane.ImportDecoderManifest"

    __str__ = str.__str__


XAmzTargetImportDecoderManifestOrStr: TypeAlias = Annotated[
    XAmzTargetImportDecoderManifest | str, open_enum_validator(XAmzTargetImportDecoderManifest)
]
