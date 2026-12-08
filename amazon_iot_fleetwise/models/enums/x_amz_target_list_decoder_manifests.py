from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDecoderManifests(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_DECODER_MANIFESTS = "IoTAutobahnControlPlane.ListDecoderManifests"

    __str__ = str.__str__


XAmzTargetListDecoderManifestsOrStr: TypeAlias = Annotated[
    XAmzTargetListDecoderManifests | str, open_enum_validator(XAmzTargetListDecoderManifests)
]
