from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class FleetSummary(SdkBaseModel):
    id: str
    """The unique ID of the fleet."""

    arn: str
    """The Amazon Resource Name (ARN) of the fleet."""

    description: Optional[str] = UNSET
    """A brief description of the fleet."""

    signal_catalog_arn: str = Field(alias="signalCatalogArn")
    """The ARN of the signal catalog associated with the fleet."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the fleet was created, in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModificationTime")
    """The time the fleet was last updated in seconds since epoch (January 1, 1970 at midnight UTC time)."""


class FleetSummaryDict(TypedDict):
    id: str
    arn: str
    description: NotRequired[str]
    signal_catalog_arn: str
    creation_time: RFC3339DateTime
    last_modification_time: NotRequired[RFC3339DateTime]
