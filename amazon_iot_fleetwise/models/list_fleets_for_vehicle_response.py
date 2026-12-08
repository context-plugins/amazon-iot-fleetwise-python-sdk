from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFleetsForVehicleResponse(SdkBaseModel):
    fleets: Optional[list[str]] = UNSET
    """A list of fleet IDs that the vehicle is associated with."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListFleetsForVehicleResponseDict(TypedDict):
    fleets: NotRequired[list[str]]
    next_token: NotRequired[str]
