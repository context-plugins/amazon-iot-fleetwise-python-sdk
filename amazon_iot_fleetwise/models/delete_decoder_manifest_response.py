from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDecoderManifestResponse(SdkBaseModel):
    name: str
    """The name of the deleted decoder manifest."""

    arn: str
    """The Amazon Resource Name (ARN) of the deleted decoder manifest."""


class DeleteDecoderManifestResponseDict(TypedDict):
    name: str
    arn: str
