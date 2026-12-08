from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class VehicleSummary(SdkBaseModel):
    vehicle_name: str = Field(alias="vehicleName")
    """The unique ID of the vehicle."""

    arn: str
    """The Amazon Resource Name (ARN) of the vehicle."""

    model_manifest_arn: str = Field(alias="modelManifestArn")
    """The ARN of a vehicle model (model manifest) associated with the vehicle."""

    decoder_manifest_arn: str = Field(alias="decoderManifestArn")
    """The ARN of a decoder manifest associated with the vehicle."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the vehicle was created in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: RFC3339DateTime = Field(alias="lastModificationTime")
    """The time the vehicle was last updated in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    attributes: Optional[dict[str, str]] = UNSET
    """Static information about a vehicle in a key-value pair. For example: "engineType" : "1.3 L R2"
    """


class VehicleSummaryDict(TypedDict):
    vehicle_name: str
    arn: str
    model_manifest_arn: str
    decoder_manifest_arn: str
    creation_time: RFC3339DateTime
    last_modification_time: RFC3339DateTime
    attributes: NotRequired[dict[str, str]]
