from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVehicleStatus(str, Enum):
    """The status of a campaign, which can be one of the following: CREATED - The campaign exists but is not yet
    approved. READY - The campaign is approved but has not been deployed to the vehicle. Data has not arrived at the
    vehicle yet. HEALTHY - The campaign is deployed to the vehicle. SUSPENDED - The campaign is suspended and data
    collection is paused. DELETING - The campaign is being removed from the vehicle. READY_FOR_CHECKIN - The campaign is
    approved and waiting for vehicle check-in before deployment."""

    CREATED = "CREATED"
    READY = "READY"
    HEALTHY = "HEALTHY"
    SUSPENDED = "SUSPENDED"
    DELETING = "DELETING"
    READY_FOR_CHECKIN = "READY_FOR_CHECKIN"

    __str__ = str.__str__


StatusVehicleStatusOrStr: TypeAlias = Annotated[StatusVehicleStatus | str, open_enum_validator(StatusVehicleStatus)]
