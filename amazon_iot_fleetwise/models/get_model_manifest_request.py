from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetModelManifestRequest(SdkBaseModel):
    name: str
    """The name of the vehicle model to retrieve information about."""


class GetModelManifestRequestDict(TypedDict):
    name: str
