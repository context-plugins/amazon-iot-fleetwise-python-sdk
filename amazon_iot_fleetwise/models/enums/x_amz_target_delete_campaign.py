from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCampaign(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_CAMPAIGN = "IoTAutobahnControlPlane.DeleteCampaign"

    __str__ = str.__str__


XAmzTargetDeleteCampaignOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCampaign | str, open_enum_validator(XAmzTargetDeleteCampaign)
]
