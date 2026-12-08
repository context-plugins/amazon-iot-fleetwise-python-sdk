from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_summary import FleetSummary, FleetSummaryDict


class ListFleetsResponse(SdkBaseModel):
    fleet_summaries: Optional[list[FleetSummary]] = Field(default=UNSET, alias="fleetSummaries")
    """A list of information for each fleet."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListFleetsResponseDict(TypedDict):
    fleet_summaries: NotRequired[list[FleetSummaryDict]]
    next_token: NotRequired[str]
