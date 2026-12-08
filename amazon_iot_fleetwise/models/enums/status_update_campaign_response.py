from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateCampaignResponse(str, Enum):
    """The state of a campaign. The status can be one of: CREATING - Amazon Web Services IoT FleetWise is processing
    your request to create the campaign. WAITING_FOR_APPROVAL - After you create a campaign, it enters this state. Use
    the API operation to approve the campaign for deployment to the target vehicle or fleet. RUNNING - The campaign is
    active. SUSPENDED - The campaign is suspended. To resume the campaign, use the API operation."""

    CREATING = "CREATING"
    WAITING_FOR_APPROVAL = "WAITING_FOR_APPROVAL"
    RUNNING = "RUNNING"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


StatusUpdateCampaignResponseOrStr: TypeAlias = Annotated[
    StatusUpdateCampaignResponse | str, open_enum_validator(StatusUpdateCampaignResponse)
]
