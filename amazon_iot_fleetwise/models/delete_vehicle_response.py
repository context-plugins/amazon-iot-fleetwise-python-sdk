from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVehicleResponse(SdkBaseModel):
    vehicle_name: str = Field(alias="vehicleName")
    """The ID of the deleted vehicle."""

    arn: str
    """The Amazon Resource Name (ARN) of the deleted vehicle."""


class DeleteVehicleResponseDict(TypedDict):
    vehicle_name: str
    arn: str
