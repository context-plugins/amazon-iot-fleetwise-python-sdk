from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SignalCatalogSummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the signal catalog."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the signal catalog."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time the signal catalog was created in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModificationTime")
    """The time the signal catalog was last updated in seconds since epoch (January 1, 1970 at midnight UTC time)."""


class SignalCatalogSummaryDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modification_time: NotRequired[RFC3339DateTime]
