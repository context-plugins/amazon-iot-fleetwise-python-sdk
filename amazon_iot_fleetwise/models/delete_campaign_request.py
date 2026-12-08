from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCampaignRequest(SdkBaseModel):
    name: str
    """The name of the campaign to delete."""


class DeleteCampaignRequestDict(TypedDict):
    name: str
