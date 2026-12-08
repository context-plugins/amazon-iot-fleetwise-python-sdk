from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSignalCatalogRequest(SdkBaseModel):
    name: str
    """The name of the signal catalog to delete."""


class DeleteSignalCatalogRequestDict(TypedDict):
    name: str
