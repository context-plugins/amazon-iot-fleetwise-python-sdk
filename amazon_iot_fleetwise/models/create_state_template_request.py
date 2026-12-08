from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateStateTemplateRequest(SdkBaseModel):
    name: str
    """The name of the state template."""

    description: Optional[str] = UNSET
    """A brief description of the state template."""

    signal_catalog_arn: str = Field(alias="signalCatalogArn")
    """The ARN of the signal catalog associated with the state template."""

    state_template_properties: list[str] = Field(alias="stateTemplateProperties")
    """A list of signals from which data is collected. The state template properties contain the fully qualified names
    of the signals."""

    data_extra_dimensions: Optional[list[str]] = Field(default=UNSET, alias="dataExtraDimensions")
    """A list of vehicle attributes to associate with the payload published on the state template's MQTT topic. (See
    Processing last known state vehicle data using MQTT messaging). For example, if you add Vehicle.Attributes.Make and
    Vehicle.Attributes.Model attributes, Amazon Web Services IoT FleetWise will enrich the protobuf encoded payload with
    those attributes in the extraDimensions field."""

    metadata_extra_dimensions: Optional[list[str]] = Field(default=UNSET, alias="metadataExtraDimensions")
    """A list of vehicle attributes to associate with user properties of the messages published on the state template's
    MQTT topic. (See Processing last known state vehicle data using MQTT messaging). For example, if you add
    Vehicle.Attributes.Make and Vehicle.Attributes.Model attributes, Amazon Web Services IoT FleetWise will include
    these attributes as User Properties with the MQTT message. Default: An empty array"""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the state template."""


class CreateStateTemplateRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    signal_catalog_arn: str
    state_template_properties: list[str]
    data_extra_dimensions: NotRequired[list[str]]
    metadata_extra_dimensions: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
