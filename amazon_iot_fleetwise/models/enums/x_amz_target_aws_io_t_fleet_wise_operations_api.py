from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsIoTFleetWiseOperationsApi(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_ENCRYPTION_CONFIGURATION = "IoTAutobahnControlPlane.GetEncryptionConfiguration"

    __str__ = str.__str__


XAmzTargetAwsIoTFleetWiseOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsIoTFleetWiseOperationsApi | str, open_enum_validator(XAmzTargetAwsIoTFleetWiseOperationsApi)
]
