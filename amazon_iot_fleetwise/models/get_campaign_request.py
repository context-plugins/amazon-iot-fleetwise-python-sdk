from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetCampaignRequest(SdkBaseModel):
    name: str
    """The name of the campaign to retrieve information about."""


class GetCampaignRequestDict(TypedDict):
    name: str
