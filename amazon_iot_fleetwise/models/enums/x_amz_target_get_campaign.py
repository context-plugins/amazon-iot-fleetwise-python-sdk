from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCampaign(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_GET_CAMPAIGN = "IoTAutobahnControlPlane.GetCampaign"

    __str__ = str.__str__


XAmzTargetGetCampaignOrStr: TypeAlias = Annotated[
    XAmzTargetGetCampaign | str, open_enum_validator(XAmzTargetGetCampaign)
]
