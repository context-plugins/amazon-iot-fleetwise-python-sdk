from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetVehicleStatusRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token for the next set of results. If the results of a search are large, only a portion of the
    results are returned, and a nextToken pagination token is returned in the response. To retrieve the next set of
    results, reissue the search request and include the returned token. When all results have been returned, the
    response does not contain a pagination token value. This parameter is only supported for resources of type
    CAMPAIGN."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return, between 1 and 100, inclusive. This parameter is only supported for
    resources of type CAMPAIGN."""

    vehicle_name: str = Field(alias="vehicleName")
    """The ID of the vehicle to retrieve information about."""


class GetVehicleStatusRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    vehicle_name: str
