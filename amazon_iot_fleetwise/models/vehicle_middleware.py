from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VehicleMiddleware(SdkBaseModel):
    name: str
    """The name of the vehicle middleware."""

    protocol_name: Literal["ROS_2"] = Field(default="ROS_2", alias="protocolName")
    """The protocol name of the vehicle middleware."""


class VehicleMiddlewareDict(TypedDict):
    name: str
    protocol_name: Literal["ROS_2"]
