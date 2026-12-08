from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetFleetRequest(SdkBaseModel):
    fleet_id: str = Field(alias="fleetId")
    """The ID of the fleet to retrieve information about."""


class GetFleetRequestDict(TypedDict):
    fleet_id: str
