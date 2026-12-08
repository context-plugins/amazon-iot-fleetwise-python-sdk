from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr


class UpdateCampaignRequest(SdkBaseModel):
    name: str
    """The name of the campaign to update."""

    description: Optional[str] = UNSET
    """The description of the campaign."""

    data_extra_dimensions: Optional[list[str]] = Field(default=UNSET, alias="dataExtraDimensions")
    """A list of vehicle attributes to associate with a signal. Default: An empty array"""

    action: ActionOrStr
    """Specifies how to update a campaign. The action can be one of the following: APPROVE - To approve delivering a
    data collection scheme to vehicles. SUSPEND - To suspend collecting signal data. The campaign is deleted from
    vehicles and all vehicles in the suspended campaign will stop sending data. RESUME - To reactivate the SUSPEND
    campaign. The campaign is redeployed to all vehicles and the vehicles will resume sending data. UPDATE - To update a
    campaign."""


class UpdateCampaignRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    data_extra_dimensions: NotRequired[list[str]]
    action: ActionOrStr
