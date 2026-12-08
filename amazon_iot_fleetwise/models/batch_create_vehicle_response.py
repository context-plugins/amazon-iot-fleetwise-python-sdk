from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_vehicle_error import CreateVehicleError, CreateVehicleErrorDict
from .create_vehicle_response_item import CreateVehicleResponseItem, CreateVehicleResponseItemDict


class BatchCreateVehicleResponse(SdkBaseModel):
    vehicles: Optional[list[CreateVehicleResponseItem]] = UNSET
    """A list of information about a batch of created vehicles. For more information, see the API data type."""

    errors: Optional[list[CreateVehicleError]] = UNSET
    """A list of information about creation errors, or an empty list if there aren't any errors."""


class BatchCreateVehicleResponseDict(TypedDict):
    vehicles: NotRequired[list[CreateVehicleResponseItemDict]]
    errors: NotRequired[list[CreateVehicleErrorDict]]
