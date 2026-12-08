from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateModelManifestResponse(SdkBaseModel):
    name: str
    """The name of the updated vehicle model."""

    arn: str
    """The Amazon Resource Name (ARN) of the updated vehicle model."""


class UpdateModelManifestResponseDict(TypedDict):
    name: str
    arn: str
