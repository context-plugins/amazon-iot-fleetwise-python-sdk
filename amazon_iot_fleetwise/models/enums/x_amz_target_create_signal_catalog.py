from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateSignalCatalog(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_SIGNAL_CATALOG = "IoTAutobahnControlPlane.CreateSignalCatalog"

    __str__ = str.__str__


XAmzTargetCreateSignalCatalogOrStr: TypeAlias = Annotated[
    XAmzTargetCreateSignalCatalog | str, open_enum_validator(XAmzTargetCreateSignalCatalog)
]
