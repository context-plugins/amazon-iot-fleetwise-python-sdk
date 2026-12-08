from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSignalCatalogResponse(SdkBaseModel):
    name: str
    """The name of the deleted signal catalog."""

    arn: str
    """The Amazon Resource Name (ARN) of the deleted signal catalog."""


class DeleteSignalCatalogResponseDict(TypedDict):
    name: str
    arn: str
