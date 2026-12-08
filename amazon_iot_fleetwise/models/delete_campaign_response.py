from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCampaignResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the deleted campaign."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the deleted campaign. The ARN isn’t returned if a campaign doesn’t exist."""


class DeleteCampaignResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
