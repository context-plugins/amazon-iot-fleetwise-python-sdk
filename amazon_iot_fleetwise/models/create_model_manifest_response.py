from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateModelManifestResponse(SdkBaseModel):
    name: str
    """The name of the created vehicle model."""

    arn: str
    """The ARN of the created vehicle model."""


class CreateModelManifestResponseDict(TypedDict):
    name: str
    arn: str
