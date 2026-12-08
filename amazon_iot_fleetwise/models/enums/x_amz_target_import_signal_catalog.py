from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetImportSignalCatalog(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_IMPORT_SIGNAL_CATALOG = "IoTAutobahnControlPlane.ImportSignalCatalog"

    __str__ = str.__str__


XAmzTargetImportSignalCatalogOrStr: TypeAlias = Annotated[
    XAmzTargetImportSignalCatalog | str, open_enum_validator(XAmzTargetImportSignalCatalog)
]
