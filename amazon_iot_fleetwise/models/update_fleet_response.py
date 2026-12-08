from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateFleetResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the updated fleet."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the updated fleet."""


class UpdateFleetResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
