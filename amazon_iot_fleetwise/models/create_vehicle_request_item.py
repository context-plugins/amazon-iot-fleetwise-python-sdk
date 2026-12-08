from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.association_behavior import AssociationBehaviorOrStr
from .state_template_association import StateTemplateAssociation, StateTemplateAssociationDict
from .tag_model import TagModel, TagModelDict


class CreateVehicleRequestItem(SdkBaseModel):
    vehicle_name: str = Field(alias="vehicleName")
    """The unique ID of the vehicle to create."""

    model_manifest_arn: str = Field(alias="modelManifestArn")
    """The ARN of the vehicle model (model manifest) to create the vehicle from."""

    decoder_manifest_arn: str = Field(alias="decoderManifestArn")
    """The Amazon Resource Name (ARN) of a decoder manifest associated with the vehicle to create."""

    attributes: Optional[dict[str, str]] = UNSET
    """Static information about a vehicle in a key-value pair. For example: "engine Type" : "v6"
    """

    association_behavior: Optional[AssociationBehaviorOrStr] = Field(default=UNSET, alias="associationBehavior")
    """An option to create a new Amazon Web Services IoT thing when creating a vehicle, or to validate an existing thing
    as a vehicle."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the vehicle."""

    state_templates: Optional[list[StateTemplateAssociation]] = Field(default=UNSET, alias="stateTemplates")
    """Associate state templates to track the state of the vehicle. State templates determine which signal updates the
    vehicle sends to the cloud."""


class CreateVehicleRequestItemDict(TypedDict):
    vehicle_name: str
    model_manifest_arn: str
    decoder_manifest_arn: str
    attributes: NotRequired[dict[str, str]]
    association_behavior: NotRequired[AssociationBehaviorOrStr]
    tags: NotRequired[list[TagModelDict]]
    state_templates: NotRequired[list[StateTemplateAssociationDict]]
