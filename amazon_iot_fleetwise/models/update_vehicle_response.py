from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateVehicleResponse(SdkBaseModel):
    vehicle_name: Optional[str] = Field(default=UNSET, alias="vehicleName")
    """The ID of the updated vehicle."""

    arn: Optional[str] = UNSET
    """The ARN of the updated vehicle."""


class UpdateVehicleResponseDict(TypedDict):
    vehicle_name: NotRequired[str]
    arn: NotRequired[str]
