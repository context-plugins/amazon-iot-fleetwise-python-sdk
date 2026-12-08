from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vehicle_summary import VehicleSummary, VehicleSummaryDict


class ListVehiclesResponse(SdkBaseModel):
    vehicle_summaries: Optional[list[VehicleSummary]] = Field(default=UNSET, alias="vehicleSummaries")
    """A list of vehicles and information about them."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListVehiclesResponseDict(TypedDict):
    vehicle_summaries: NotRequired[list[VehicleSummaryDict]]
    next_token: NotRequired[str]
