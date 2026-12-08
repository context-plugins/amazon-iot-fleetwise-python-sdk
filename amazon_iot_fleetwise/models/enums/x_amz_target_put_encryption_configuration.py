from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutEncryptionConfiguration(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_PUT_ENCRYPTION_CONFIGURATION = "IoTAutobahnControlPlane.PutEncryptionConfiguration"

    __str__ = str.__str__


XAmzTargetPutEncryptionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutEncryptionConfiguration | str, open_enum_validator(XAmzTargetPutEncryptionConfiguration)
]
