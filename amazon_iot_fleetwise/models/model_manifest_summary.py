from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_draft import StatusDraftOrStr


class ModelManifestSummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the vehicle model."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the vehicle model."""

    signal_catalog_arn: Optional[str] = Field(default=UNSET, alias="signalCatalogArn")
    """The ARN of the signal catalog associated with the vehicle model."""

    description: Optional[str] = UNSET
    """A brief description of the vehicle model."""

    status: Optional[StatusDraftOrStr] = UNSET
    """The state of the vehicle model. If the status is ACTIVE, the vehicle model can't be edited. If the status is
    DRAFT, you can edit the vehicle model."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the vehicle model was created, in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: RFC3339DateTime = Field(alias="lastModificationTime")
    """The time the vehicle model was last updated, in seconds since epoch (January 1, 1970 at midnight UTC time)."""


class ModelManifestSummaryDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    signal_catalog_arn: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusDraftOrStr]
    creation_time: RFC3339DateTime
    last_modification_time: RFC3339DateTime
