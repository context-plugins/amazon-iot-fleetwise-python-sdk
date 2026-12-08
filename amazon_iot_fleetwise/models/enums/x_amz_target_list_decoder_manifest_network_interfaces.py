from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDecoderManifestNetworkInterfaces(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_DECODER_MANIFEST_NETWORK_INTERFACES = "IoTAutobahnControlPlane.ListDecoderManifestNetworkInterfaces"

    __str__ = str.__str__


XAmzTargetListDecoderManifestNetworkInterfacesOrStr: TypeAlias = Annotated[
    XAmzTargetListDecoderManifestNetworkInterfaces | str,
    open_enum_validator(XAmzTargetListDecoderManifestNetworkInterfaces),
]
