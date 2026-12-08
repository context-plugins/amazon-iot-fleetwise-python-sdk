from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateVehicleError(SdkBaseModel):
    vehicle_name: Optional[str] = Field(default=UNSET, alias="vehicleName")
    """The ID of the vehicle with the error."""

    code: Optional[str] = UNSET
    """An HTTP error code."""

    message: Optional[str] = UNSET
    """A description of the HTTP error."""


class CreateVehicleErrorDict(TypedDict):
    vehicle_name: NotRequired[str]
    code: NotRequired[str]
    message: NotRequired[str]
