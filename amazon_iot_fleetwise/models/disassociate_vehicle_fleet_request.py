from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateVehicleFleetRequest(SdkBaseModel):
    vehicle_name: str = Field(alias="vehicleName")
    """The unique ID of the vehicle to disassociate from the fleet."""

    fleet_id: str = Field(alias="fleetId")
    """The unique ID of a fleet."""


class DisassociateVehicleFleetRequestDict(TypedDict):
    vehicle_name: str
    fleet_id: str
