from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListModelManifestNodes(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_MODEL_MANIFEST_NODES = "IoTAutobahnControlPlane.ListModelManifestNodes"

    __str__ = str.__str__


XAmzTargetListModelManifestNodesOrStr: TypeAlias = Annotated[
    XAmzTargetListModelManifestNodes | str, open_enum_validator(XAmzTargetListModelManifestNodes)
]
