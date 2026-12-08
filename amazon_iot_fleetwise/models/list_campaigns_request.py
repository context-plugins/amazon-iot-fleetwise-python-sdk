from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.list_response_scope import ListResponseScopeOrStr


class ListCampaignsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token for the next set of results. If the results of a search are large, only a portion of the
    results are returned, and a nextToken pagination token is returned in the response. To retrieve the next set of
    results, reissue the search request and include the returned token. When all results have been returned, the
    response does not contain a pagination token value."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return, between 1 and 100, inclusive."""

    status: Optional[str] = UNSET
    """An optional parameter to filter the results by the status of each created campaign in your account. The status
    can be one of: CREATING, WAITING_FOR_APPROVAL, RUNNING, or SUSPENDED."""

    list_response_scope: Optional[ListResponseScopeOrStr] = Field(default=UNSET, alias="listResponseScope")
    """When you set the listResponseScope parameter to METADATA_ONLY, the list response includes: campaign name, Amazon
    Resource Name (ARN), creation time, and last modification time."""


class ListCampaignsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    status: NotRequired[str]
    list_response_scope: NotRequired[ListResponseScopeOrStr]
