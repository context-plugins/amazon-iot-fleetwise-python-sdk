from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vehicle_status import VehicleStatus, VehicleStatusDict


class GetVehicleStatusResponse(SdkBaseModel):
    campaigns: Optional[list[VehicleStatus]] = UNSET
    """Lists information about the state of the vehicle with deployed campaigns."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class GetVehicleStatusResponseDict(TypedDict):
    campaigns: NotRequired[list[VehicleStatusDict]]
    next_token: NotRequired[str]
