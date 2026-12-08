from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_vehicle_error import UpdateVehicleError, UpdateVehicleErrorDict
from .update_vehicle_response_item import UpdateVehicleResponseItem, UpdateVehicleResponseItemDict


class BatchUpdateVehicleResponse(SdkBaseModel):
    vehicles: Optional[list[UpdateVehicleResponseItem]] = UNSET
    """A list of information about the batch of updated vehicles. This list contains only unique IDs for the vehicles
    that were updated."""

    errors: Optional[list[UpdateVehicleError]] = UNSET
    """A list of information about errors returned while updating a batch of vehicles, or, if there aren't any errors,
    an empty list."""


class BatchUpdateVehicleResponseDict(TypedDict):
    vehicles: NotRequired[list[UpdateVehicleResponseItemDict]]
    errors: NotRequired[list[UpdateVehicleErrorDict]]
