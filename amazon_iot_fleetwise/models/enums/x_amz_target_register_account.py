from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterAccount(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_REGISTER_ACCOUNT = "IoTAutobahnControlPlane.RegisterAccount"

    __str__ = str.__str__


XAmzTargetRegisterAccountOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterAccount | str, open_enum_validator(XAmzTargetRegisterAccount)
]
