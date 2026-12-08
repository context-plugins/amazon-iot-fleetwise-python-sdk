from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_vehicle_status import StatusVehicleStatusOrStr


class VehicleStatus(SdkBaseModel):
    campaign_name: Optional[str] = Field(default=UNSET, alias="campaignName")
    """The name of a campaign."""

    vehicle_name: Optional[str] = Field(default=UNSET, alias="vehicleName")
    """The unique ID of the vehicle."""

    status: Optional[StatusVehicleStatusOrStr] = UNSET
    """The status of a campaign, which can be one of the following: CREATED - The campaign exists but is not yet
    approved. READY - The campaign is approved but has not been deployed to the vehicle. Data has not arrived at the
    vehicle yet. HEALTHY - The campaign is deployed to the vehicle. SUSPENDED - The campaign is suspended and data
    collection is paused. DELETING - The campaign is being removed from the vehicle. READY_FOR_CHECKIN - The campaign is
    approved and waiting for vehicle check-in before deployment."""


class VehicleStatusDict(TypedDict):
    campaign_name: NotRequired[str]
    vehicle_name: NotRequired[str]
    status: NotRequired[StatusVehicleStatusOrStr]
