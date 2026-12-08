from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCampaigns(str, Enum):
    IO_T_AUTOBAHN_CONTROL_PLANE_LIST_CAMPAIGNS = "IoTAutobahnControlPlane.ListCampaigns"

    __str__ = str.__str__


XAmzTargetListCampaignsOrStr: TypeAlias = Annotated[
    XAmzTargetListCampaigns | str, open_enum_validator(XAmzTargetListCampaigns)
]
