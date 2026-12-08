from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsIoTFleetWiseStateTemplateApi(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_STATE_TEMPLATE = "IoTAutobahnControlPlane.CreateStateTemplate"

    __str__ = str.__str__


XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsIoTFleetWiseStateTemplateApi | str, open_enum_validator(XAmzTargetAwsIoTFleetWiseStateTemplateApi)
]
