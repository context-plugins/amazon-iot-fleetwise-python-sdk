from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetVehicleRequest(SdkBaseModel):
    vehicle_name: str = Field(alias="vehicleName")
    """The ID of the vehicle to retrieve information about."""


class GetVehicleRequestDict(TypedDict):
    vehicle_name: str
