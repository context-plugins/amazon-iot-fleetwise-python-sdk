from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateFleetRequest(SdkBaseModel):
    fleet_id: str = Field(alias="fleetId")
    """The unique ID of the fleet to create."""

    description: Optional[str] = UNSET
    """A brief description of the fleet to create."""

    signal_catalog_arn: str = Field(alias="signalCatalogArn")
    """The Amazon Resource Name (ARN) of a signal catalog."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the fleet."""


class CreateFleetRequestDict(TypedDict):
    fleet_id: str
    description: NotRequired[str]
    signal_catalog_arn: str
    tags: NotRequired[list[TagModelDict]]
