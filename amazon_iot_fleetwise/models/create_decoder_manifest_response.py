from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateDecoderManifestResponse(SdkBaseModel):
    name: str
    """The name of the created decoder manifest."""

    arn: str
    """The ARN of the created decoder manifest."""


class CreateDecoderManifestResponseDict(TypedDict):
    name: str
    arn: str
