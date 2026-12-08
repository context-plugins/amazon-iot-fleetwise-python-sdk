from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateSignalCatalogResponse(SdkBaseModel):
    name: str
    """The name of the updated signal catalog."""

    arn: str
    """The ARN of the updated signal catalog."""


class UpdateSignalCatalogResponseDict(TypedDict):
    name: str
    arn: str
