from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVehicleRequest(SdkBaseModel):
    vehicle_name: str = Field(alias="vehicleName")
    """The ID of the vehicle to delete."""


class DeleteVehicleRequestDict(TypedDict):
    vehicle_name: str
