from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateFleetRequest(SdkBaseModel):
    fleet_id: str = Field(alias="fleetId")
    """The ID of the fleet to update."""

    description: Optional[str] = UNSET
    """An updated description of the fleet."""


class UpdateFleetRequestDict(TypedDict):
    fleet_id: str
    description: NotRequired[str]
