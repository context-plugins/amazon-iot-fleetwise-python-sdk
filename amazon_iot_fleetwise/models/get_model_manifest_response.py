from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_model_manifest_response import StatusGetModelManifestResponseOrStr


class GetModelManifestResponse(SdkBaseModel):
    name: str
    """The name of the vehicle model."""

    arn: str
    """The Amazon Resource Name (ARN) of the vehicle model."""

    description: Optional[str] = UNSET
    """A brief description of the vehicle model."""

    signal_catalog_arn: Optional[str] = Field(default=UNSET, alias="signalCatalogArn")
    """The ARN of the signal catalog associated with the vehicle model."""

    status: Optional[StatusGetModelManifestResponseOrStr] = UNSET
    """The state of the vehicle model. If the status is ACTIVE, the vehicle model can't be edited. You can edit the
    vehicle model if the status is marked DRAFT."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the vehicle model was created, in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: RFC3339DateTime = Field(alias="lastModificationTime")
    """The last time the vehicle model was modified."""


class GetModelManifestResponseDict(TypedDict):
    name: str
    arn: str
    description: NotRequired[str]
    signal_catalog_arn: NotRequired[str]
    status: NotRequired[StatusGetModelManifestResponseOrStr]
    creation_time: RFC3339DateTime
    last_modification_time: RFC3339DateTime
