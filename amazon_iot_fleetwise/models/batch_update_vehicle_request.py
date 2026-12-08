from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_vehicle_request_item import UpdateVehicleRequestItem, UpdateVehicleRequestItemDict


class BatchUpdateVehicleRequest(SdkBaseModel):
    vehicles: list[UpdateVehicleRequestItem]
    """A list of information about the vehicles to update. For more information, see the API data type."""


class BatchUpdateVehicleRequestDict(TypedDict):
    vehicles: list[UpdateVehicleRequestItemDict]
