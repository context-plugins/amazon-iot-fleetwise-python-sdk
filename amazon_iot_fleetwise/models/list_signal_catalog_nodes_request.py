from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.signal_node_type import SignalNodeTypeOrStr


class ListSignalCatalogNodesRequest(SdkBaseModel):
    name: str
    """The name of the signal catalog to list information about."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token for the next set of results. If the results of a search are large, only a portion of the
    results are returned, and a nextToken pagination token is returned in the response. To retrieve the next set of
    results, reissue the search request and include the returned token. When all results have been returned, the
    response does not contain a pagination token value."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return, between 1 and 100, inclusive."""

    signal_node_type: Optional[SignalNodeTypeOrStr] = Field(default=UNSET, alias="signalNodeType")
    """The type of node in the signal catalog."""


class ListSignalCatalogNodesRequestDict(TypedDict):
    name: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    signal_node_type: NotRequired[SignalNodeTypeOrStr]
