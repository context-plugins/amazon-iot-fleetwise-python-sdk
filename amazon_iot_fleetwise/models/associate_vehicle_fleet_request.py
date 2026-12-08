from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateVehicleFleetRequest(SdkBaseModel):
    vehicle_name: str = Field(alias="vehicleName")
    """The unique ID of the vehicle to associate with the fleet."""

    fleet_id: str = Field(alias="fleetId")
    """The ID of a fleet."""


class AssociateVehicleFleetRequestDict(TypedDict):
    vehicle_name: str
    fleet_id: str
