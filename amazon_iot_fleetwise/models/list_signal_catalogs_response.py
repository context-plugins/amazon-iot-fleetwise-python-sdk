from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .signal_catalog_summary import SignalCatalogSummary, SignalCatalogSummaryDict


class ListSignalCatalogsResponse(SdkBaseModel):
    summaries: Optional[list[SignalCatalogSummary]] = UNSET
    """A list of information about each signal catalog."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListSignalCatalogsResponseDict(TypedDict):
    summaries: NotRequired[list[SignalCatalogSummaryDict]]
    next_token: NotRequired[str]
