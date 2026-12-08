from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSignalCatalog(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_SIGNAL_CATALOG = "IoTAutobahnControlPlane.GetSignalCatalog"

    __str__ = str.__str__


XAmzTargetGetSignalCatalogOrStr: TypeAlias = Annotated[
    XAmzTargetGetSignalCatalog | str, open_enum_validator(XAmzTargetGetSignalCatalog)
]
