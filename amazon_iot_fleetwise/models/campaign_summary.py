from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class CampaignSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of a campaign."""

    name: Optional[str] = UNSET
    """The name of a campaign."""

    description: Optional[str] = UNSET
    """The description of the campaign."""

    signal_catalog_arn: Optional[str] = Field(default=UNSET, alias="signalCatalogArn")
    """The ARN of the signal catalog associated with the campaign."""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The ARN of a vehicle or fleet to which the campaign is deployed."""

    status: Optional[StatusOrStr] = UNSET
    """The state of a campaign. The status can be one of the following: CREATING - Amazon Web Services IoT FleetWise is
    processing your request to create the campaign. WAITING_FOR_APPROVAL - After a campaign is created, it enters the
    WAITING_FOR_APPROVAL state. To allow Amazon Web Services IoT FleetWise to deploy the campaign to the target vehicle
    or fleet, use the API operation to approve the campaign. RUNNING - The campaign is active. SUSPENDED - The campaign
    is suspended. To resume the campaign, use the API operation."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the campaign was created."""

    last_modification_time: RFC3339DateTime = Field(alias="lastModificationTime")
    """The last time the campaign was modified."""


class CampaignSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    signal_catalog_arn: NotRequired[str]
    target_arn: NotRequired[str]
    status: NotRequired[StatusOrStr]
    creation_time: RFC3339DateTime
    last_modification_time: RFC3339DateTime
