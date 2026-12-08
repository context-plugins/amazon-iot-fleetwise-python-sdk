from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteSignalCatalog(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_SIGNAL_CATALOG = "IoTAutobahnControlPlane.DeleteSignalCatalog"

    __str__ = str.__str__


XAmzTargetDeleteSignalCatalogOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteSignalCatalog | str, open_enum_validator(XAmzTargetDeleteSignalCatalog)
]
