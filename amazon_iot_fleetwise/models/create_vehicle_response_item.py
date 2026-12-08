from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateVehicleResponseItem(SdkBaseModel):
    vehicle_name: Optional[str] = Field(default=UNSET, alias="vehicleName")
    """The unique ID of the vehicle to create."""

    arn: Optional[str] = UNSET
    """The ARN of the created vehicle."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The ARN of a created or validated Amazon Web Services IoT thing."""


class CreateVehicleResponseItemDict(TypedDict):
    vehicle_name: NotRequired[str]
    arn: NotRequired[str]
    thing_arn: NotRequired[str]
