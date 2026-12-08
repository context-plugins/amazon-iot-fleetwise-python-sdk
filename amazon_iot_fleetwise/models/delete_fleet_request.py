from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFleetRequest(SdkBaseModel):
    fleet_id: str = Field(alias="fleetId")
    """The ID of the fleet to delete."""


class DeleteFleetRequestDict(TypedDict):
    fleet_id: str
