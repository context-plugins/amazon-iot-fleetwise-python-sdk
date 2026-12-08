from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetStateTemplateResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the state template."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the state template."""

    description: Optional[str] = UNSET
    """A brief description of the state template."""

    signal_catalog_arn: Optional[str] = Field(default=UNSET, alias="signalCatalogArn")
    """The ARN of the signal catalog associated with the state template."""

    state_template_properties: Optional[list[str]] = Field(default=UNSET, alias="stateTemplateProperties")
    """A list of signals from which data is collected. The state template properties contain the fully qualified names
    of the signals."""

    data_extra_dimensions: Optional[list[str]] = Field(default=UNSET, alias="dataExtraDimensions")
    """A list of vehicle attributes associated with the payload published on the state template's MQTT topic. Default:
    An empty array"""

    metadata_extra_dimensions: Optional[list[str]] = Field(default=UNSET, alias="metadataExtraDimensions")
    """A list of vehicle attributes to associate with user properties of the messages published on the state template's
    MQTT topic. Default: An empty array"""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time the state template was created in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModificationTime")
    """The time the state template was last updated in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    id: Optional[str] = UNSET
    """The unique ID of the state template."""


class GetStateTemplateResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    signal_catalog_arn: NotRequired[str]
    state_template_properties: NotRequired[list[str]]
    data_extra_dimensions: NotRequired[list[str]]
    metadata_extra_dimensions: NotRequired[list[str]]
    creation_time: NotRequired[RFC3339DateTime]
    last_modification_time: NotRequired[RFC3339DateTime]
    id: NotRequired[str]
