from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteFleetResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the deleted fleet."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the deleted fleet."""


class DeleteFleetResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
