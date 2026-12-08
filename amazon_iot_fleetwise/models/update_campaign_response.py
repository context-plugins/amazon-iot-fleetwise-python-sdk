from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_campaign_response import StatusUpdateCampaignResponseOrStr


class UpdateCampaignResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the campaign."""

    name: Optional[str] = UNSET
    """The name of the updated campaign."""

    status: Optional[StatusUpdateCampaignResponseOrStr] = UNSET
    """The state of a campaign. The status can be one of: CREATING - Amazon Web Services IoT FleetWise is processing
    your request to create the campaign. WAITING_FOR_APPROVAL - After you create a campaign, it enters this state. Use
    the API operation to approve the campaign for deployment to the target vehicle or fleet. RUNNING - The campaign is
    active. SUSPENDED - The campaign is suspended. To resume the campaign, use the API operation."""


class UpdateCampaignResponseDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusUpdateCampaignResponseOrStr]
