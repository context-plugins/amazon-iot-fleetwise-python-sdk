from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .state_template_association import StateTemplateAssociation, StateTemplateAssociationDict


class GetVehicleResponse(SdkBaseModel):
    vehicle_name: Optional[str] = Field(default=UNSET, alias="vehicleName")
    """The ID of the vehicle."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the vehicle to retrieve information about."""

    model_manifest_arn: Optional[str] = Field(default=UNSET, alias="modelManifestArn")
    """The ARN of a vehicle model (model manifest) associated with the vehicle."""

    decoder_manifest_arn: Optional[str] = Field(default=UNSET, alias="decoderManifestArn")
    """The ARN of a decoder manifest associated with the vehicle."""

    attributes: Optional[dict[str, str]] = UNSET
    """Static information about a vehicle in a key-value pair. For example: "engineType" : "1.3 L R2"
    """

    state_templates: Optional[list[StateTemplateAssociation]] = Field(default=UNSET, alias="stateTemplates")
    """State templates associated with the vehicle."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time the vehicle was created in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModificationTime")
    """The time the vehicle was last updated in seconds since epoch (January 1, 1970 at midnight UTC time)."""


class GetVehicleResponseDict(TypedDict):
    vehicle_name: NotRequired[str]
    arn: NotRequired[str]
    model_manifest_arn: NotRequired[str]
    decoder_manifest_arn: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    state_templates: NotRequired[list[StateTemplateAssociationDict]]
    creation_time: NotRequired[RFC3339DateTime]
    last_modification_time: NotRequired[RFC3339DateTime]
