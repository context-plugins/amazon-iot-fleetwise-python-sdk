from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateSignalCatalog(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_SIGNAL_CATALOG = "IoTAutobahnControlPlane.UpdateSignalCatalog"

    __str__ = str.__str__


XAmzTargetUpdateSignalCatalogOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateSignalCatalog | str, open_enum_validator(XAmzTargetUpdateSignalCatalog)
]
