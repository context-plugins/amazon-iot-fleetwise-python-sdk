from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCampaignResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the created campaign."""

    arn: Optional[str] = UNSET
    """The ARN of the created campaign."""


class CreateCampaignResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
