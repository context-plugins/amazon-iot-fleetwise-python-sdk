from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateFleetResponse(SdkBaseModel):
    id: str
    """The ID of the created fleet."""

    arn: str
    """The ARN of the created fleet."""


class CreateFleetResponseDict(TypedDict):
    id: str
    arn: str
