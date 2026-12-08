from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCampaign(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_CAMPAIGN = "IoTAutobahnControlPlane.UpdateCampaign"

    __str__ = str.__str__


XAmzTargetUpdateCampaignOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCampaign | str, open_enum_validator(XAmzTargetUpdateCampaign)
]
