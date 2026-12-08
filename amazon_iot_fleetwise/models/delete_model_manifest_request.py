from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteModelManifestRequest(SdkBaseModel):
    name: str
    """The name of the model manifest to delete."""


class DeleteModelManifestRequestDict(TypedDict):
    name: str
