from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCampaign(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_CAMPAIGN = "IoTAutobahnControlPlane.CreateCampaign"

    __str__ = str.__str__


XAmzTargetCreateCampaignOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCampaign | str, open_enum_validator(XAmzTargetCreateCampaign)
]
