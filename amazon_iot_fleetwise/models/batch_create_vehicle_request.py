from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .create_vehicle_request_item import CreateVehicleRequestItem, CreateVehicleRequestItemDict


class BatchCreateVehicleRequest(SdkBaseModel):
    vehicles: list[CreateVehicleRequestItem]
    """A list of information about each vehicle to create. For more information, see the API data type."""


class BatchCreateVehicleRequestDict(TypedDict):
    vehicles: list[CreateVehicleRequestItemDict]
