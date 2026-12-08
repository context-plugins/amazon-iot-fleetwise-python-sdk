from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_active import StatusActiveOrStr


class DecoderManifestSummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the decoder manifest."""

    arn: Optional[str] = UNSET
    """The ARN of a vehicle model (model manifest) associated with the decoder manifest."""

    model_manifest_arn: Optional[str] = Field(default=UNSET, alias="modelManifestArn")
    """The ARN of a vehicle model (model manifest) associated with the decoder manifest."""

    description: Optional[str] = UNSET
    """A brief description of the decoder manifest."""

    status: Optional[StatusActiveOrStr] = UNSET
    """The state of the decoder manifest. If the status is ACTIVE, the decoder manifest can't be edited. If the status
    is marked DRAFT, you can edit the decoder manifest."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the decoder manifest was created in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: RFC3339DateTime = Field(alias="lastModificationTime")
    """The time the decoder manifest was last updated in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    message: Optional[str] = UNSET
    """The detailed message for the decoder manifest. When a decoder manifest is in an INVALID status, the message
    contains detailed reason and help information."""


class DecoderManifestSummaryDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    model_manifest_arn: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusActiveOrStr]
    creation_time: RFC3339DateTime
    last_modification_time: RFC3339DateTime
    message: NotRequired[str]
