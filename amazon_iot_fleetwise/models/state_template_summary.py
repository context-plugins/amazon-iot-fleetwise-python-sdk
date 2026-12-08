from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class StateTemplateSummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the state template."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the state template."""

    signal_catalog_arn: Optional[str] = Field(default=UNSET, alias="signalCatalogArn")
    """The Amazon Resource Name (ARN) of the signal catalog associated with the state template."""

    description: Optional[str] = UNSET
    """A brief description of the state template."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time the state template was created, in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModificationTime")
    """The time the state template was last updated, in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    id: Optional[str] = UNSET
    """The unique ID of the state template."""


class StateTemplateSummaryDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    signal_catalog_arn: NotRequired[str]
    description: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modification_time: NotRequired[RFC3339DateTime]
    id: NotRequired[str]
