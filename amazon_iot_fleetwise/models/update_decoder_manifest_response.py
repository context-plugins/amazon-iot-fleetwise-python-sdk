from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateDecoderManifestResponse(SdkBaseModel):
    name: str
    """The name of the updated decoder manifest."""

    arn: str
    """The Amazon Resource Name (ARN) of the updated decoder manifest."""


class UpdateDecoderManifestResponseDict(TypedDict):
    name: str
    arn: str
