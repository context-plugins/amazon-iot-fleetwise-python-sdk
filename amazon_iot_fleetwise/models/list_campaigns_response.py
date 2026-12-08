from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .campaign_summary import CampaignSummary, CampaignSummaryDict


class ListCampaignsResponse(SdkBaseModel):
    campaign_summaries: Optional[list[CampaignSummary]] = Field(default=UNSET, alias="campaignSummaries")
    """A summary of information about each campaign."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListCampaignsResponseDict(TypedDict):
    campaign_summaries: NotRequired[list[CampaignSummaryDict]]
    next_token: NotRequired[str]
