from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateVehicleError(SdkBaseModel):
    vehicle_name: Optional[str] = Field(default=UNSET, alias="vehicleName")
    """The ID of the vehicle with the error."""

    code: Optional[int] = UNSET
    """The relevant HTTP error code (400+)."""

    message: Optional[str] = UNSET
    """A message associated with the error."""


class UpdateVehicleErrorDict(TypedDict):
    vehicle_name: NotRequired[str]
    code: NotRequired[int]
    message: NotRequired[str]
