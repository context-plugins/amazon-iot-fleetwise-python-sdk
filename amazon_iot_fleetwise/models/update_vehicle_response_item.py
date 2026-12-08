from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateVehicleResponseItem(SdkBaseModel):
    vehicle_name: Optional[str] = Field(default=UNSET, alias="vehicleName")
    """The unique ID of the updated vehicle."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the updated vehicle."""


class UpdateVehicleResponseItemDict(TypedDict):
    vehicle_name: NotRequired[str]
    arn: NotRequired[str]
