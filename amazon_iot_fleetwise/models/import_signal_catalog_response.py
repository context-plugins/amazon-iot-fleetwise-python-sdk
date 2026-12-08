from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImportSignalCatalogResponse(SdkBaseModel):
    name: str
    """The name of the imported signal catalog."""

    arn: str
    """The Amazon Resource Name (ARN) of the imported signal catalog."""


class ImportSignalCatalogResponseDict(TypedDict):
    name: str
    arn: str
