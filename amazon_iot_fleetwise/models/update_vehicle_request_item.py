from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_update_mode import AttributeUpdateModeOrStr
from .state_template_association import StateTemplateAssociation, StateTemplateAssociationDict


class UpdateVehicleRequestItem(SdkBaseModel):
    vehicle_name: str = Field(alias="vehicleName")
    """The unique ID of the vehicle to update."""

    model_manifest_arn: Optional[str] = Field(default=UNSET, alias="modelManifestArn")
    """The ARN of the vehicle model (model manifest) associated with the vehicle to update."""

    decoder_manifest_arn: Optional[str] = Field(default=UNSET, alias="decoderManifestArn")
    """The ARN of the signal decoder manifest associated with the vehicle to update."""

    attributes: Optional[dict[str, str]] = UNSET
    """Static information about a vehicle in a key-value pair. For example: "engineType" : "1.3 L R2"
    """

    attribute_update_mode: Optional[AttributeUpdateModeOrStr] = Field(default=UNSET, alias="attributeUpdateMode")
    """The method the specified attributes will update the existing attributes on the vehicle. UseOverwite to replace
    the vehicle attributes with the specified attributes. Or use Merge to combine all attributes. This is required if
    attributes are present in the input."""

    state_templates_to_add: Optional[list[StateTemplateAssociation]] = Field(default=UNSET, alias="stateTemplatesToAdd")
    """Associate additional state templates to track the state of the vehicle. State templates determine which signal
    updates the vehicle sends to the cloud."""

    state_templates_to_remove: Optional[list[str]] = Field(default=UNSET, alias="stateTemplatesToRemove")
    """Remove existing state template associations from the vehicle."""

    state_templates_to_update: Optional[list[StateTemplateAssociation]] = Field(
        default=UNSET, alias="stateTemplatesToUpdate"
    )
    """Change the stateTemplateUpdateStrategy of state templates already associated with the vehicle."""


class UpdateVehicleRequestItemDict(TypedDict):
    vehicle_name: str
    model_manifest_arn: NotRequired[str]
    decoder_manifest_arn: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    attribute_update_mode: NotRequired[AttributeUpdateModeOrStr]
    state_templates_to_add: NotRequired[list[StateTemplateAssociationDict]]
    state_templates_to_remove: NotRequired[list[str]]
    state_templates_to_update: NotRequired[list[StateTemplateAssociationDict]]
