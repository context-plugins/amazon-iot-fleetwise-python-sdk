from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDecoderManifestSignals(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_DECODER_MANIFEST_SIGNALS = "IoTAutobahnControlPlane.ListDecoderManifestSignals"

    __str__ = str.__str__


XAmzTargetListDecoderManifestSignalsOrStr: TypeAlias = Annotated[
    XAmzTargetListDecoderManifestSignals | str, open_enum_validator(XAmzTargetListDecoderManifestSignals)
]
