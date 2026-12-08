from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRegisterAccountStatus(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_REGISTER_ACCOUNT_STATUS = "IoTAutobahnControlPlane.GetRegisterAccountStatus"

    __str__ = str.__str__


XAmzTargetGetRegisterAccountStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetRegisterAccountStatus | str, open_enum_validator(XAmzTargetGetRegisterAccountStatus)
]
