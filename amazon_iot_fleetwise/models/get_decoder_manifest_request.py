from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDecoderManifestRequest(SdkBaseModel):
    name: str
    """The name of the decoder manifest to retrieve information about."""


class GetDecoderManifestRequestDict(TypedDict):
    name: str
