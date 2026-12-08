from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSignalCatalogs(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_SIGNAL_CATALOGS = "IoTAutobahnControlPlane.ListSignalCatalogs"

    __str__ = str.__str__


XAmzTargetListSignalCatalogsOrStr: TypeAlias = Annotated[
    XAmzTargetListSignalCatalogs | str, open_enum_validator(XAmzTargetListSignalCatalogs)
]
