from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSignalCatalogNodes(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_SIGNAL_CATALOG_NODES = "IoTAutobahnControlPlane.ListSignalCatalogNodes"

    __str__ = str.__str__


XAmzTargetListSignalCatalogNodesOrStr: TypeAlias = Annotated[
    XAmzTargetListSignalCatalogNodes | str, open_enum_validator(XAmzTargetListSignalCatalogNodes)
]
