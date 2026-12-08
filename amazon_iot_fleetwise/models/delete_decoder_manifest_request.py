from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDecoderManifestRequest(SdkBaseModel):
    name: str
    """The name of the decoder manifest to delete."""


class DeleteDecoderManifestRequestDict(TypedDict):
    name: str
