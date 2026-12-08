from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateSignalCatalogResponse(SdkBaseModel):
    name: str
    """The name of the created signal catalog."""

    arn: str
    """The ARN of the created signal catalog."""


class CreateSignalCatalogResponseDict(TypedDict):
    name: str
    arn: str
