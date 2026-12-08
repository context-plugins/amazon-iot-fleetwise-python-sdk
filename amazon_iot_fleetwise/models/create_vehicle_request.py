from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.association_behavior_create_vehicle_request import AssociationBehaviorCreateVehicleRequestOrStr
from .state_template_association import StateTemplateAssociation, StateTemplateAssociationDict
from .tag_model import TagModel, TagModelDict


class CreateVehicleRequest(SdkBaseModel):
    vehicle_name: str = Field(alias="vehicleName")
    """The unique ID of the vehicle to create."""

    model_manifest_arn: str = Field(alias="modelManifestArn")
    """The Amazon Resource Name ARN of a vehicle model."""

    decoder_manifest_arn: str = Field(alias="decoderManifestArn")
    """The ARN of a decoder manifest."""

    attributes: Optional[dict[str, str]] = UNSET
    """Static information about a vehicle in a key-value pair. For example: "engineType" : "1.3 L R2" To use attributes
    with Campaigns or State Templates, you must include them using the request parameters dataExtraDimensions and/or
    metadataExtraDimensions (for state templates only) when creating your campaign/state template."""

    association_behavior: Optional[AssociationBehaviorCreateVehicleRequestOrStr] = Field(
        default=UNSET, alias="associationBehavior"
    )
    """An option to create a new Amazon Web Services IoT thing when creating a vehicle, or to validate an existing
    Amazon Web Services IoT thing as a vehicle. Default:"""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the vehicle."""

    state_templates: Optional[list[StateTemplateAssociation]] = Field(default=UNSET, alias="stateTemplates")
    """Associate state templates with the vehicle. You can monitor the last known state of the vehicle in near real
    time."""


class CreateVehicleRequestDict(TypedDict):
    vehicle_name: str
    model_manifest_arn: str
    decoder_manifest_arn: str
    attributes: NotRequired[dict[str, str]]
    association_behavior: NotRequired[AssociationBehaviorCreateVehicleRequestOrStr]
    tags: NotRequired[list[TagModelDict]]
    state_templates: NotRequired[list[StateTemplateAssociationDict]]
