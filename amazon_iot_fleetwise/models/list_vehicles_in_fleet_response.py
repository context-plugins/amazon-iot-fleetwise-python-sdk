from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListVehiclesInFleetResponse(SdkBaseModel):
    vehicles: Optional[list[str]] = UNSET
    """A list of vehicles associated with the fleet."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListVehiclesInFleetResponseDict(TypedDict):
    vehicles: NotRequired[list[str]]
    next_token: NotRequired[str]
