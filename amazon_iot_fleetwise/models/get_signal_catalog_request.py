from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSignalCatalogRequest(SdkBaseModel):
    name: str
    """The name of the signal catalog to retrieve information about."""


class GetSignalCatalogRequestDict(TypedDict):
    name: str
