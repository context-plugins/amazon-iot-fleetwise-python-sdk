from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImportDecoderManifestResponse(SdkBaseModel):
    name: str
    """The name of the imported decoder manifest."""

    arn: str
    """The Amazon Resource Name (ARN) of the decoder manifest that was imported."""


class ImportDecoderManifestResponseDict(TypedDict):
    name: str
    arn: str
