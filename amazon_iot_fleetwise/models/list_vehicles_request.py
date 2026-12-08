from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.list_response_scope_list_vehicles_request import ListResponseScopeListVehiclesRequestOrStr


class ListVehiclesRequest(SdkBaseModel):
    model_manifest_arn: Optional[str] = Field(default=UNSET, alias="modelManifestArn")
    """The Amazon Resource Name (ARN) of a vehicle model (model manifest). You can use this optional parameter to list
    only the vehicles created from a certain vehicle model."""

    attribute_names: Optional[list[str]] = Field(default=UNSET, alias="attributeNames")
    """The fully qualified names of the attributes. You can use this optional parameter to list the vehicles containing
    all the attributes in the request. For example, attributeNames could be "Vehicle.Body.Engine.Type, Vehicle.Color"
    and the corresponding attributeValues could be "1.3 L R2, Blue" . In this case, the API will filter vehicles with an
    attribute name Vehicle.Body.Engine.Type that contains a value of 1.3 L R2 AND an attribute name Vehicle.Color that
    contains a value of "Blue". A request must contain unique values for the attributeNames filter and the matching
    number of attributeValues fil"""

    attribute_values: Optional[list[str]] = Field(default=UNSET, alias="attributeValues")
    """Static information about a vehicle attribute value in string format. You can use this optional parameter in
    conjunction with attributeNames to list the vehicles containing all the attributeValues corresponding to the
    attributeNames filter. For example, attributeValues could be "1.3 L R2, Blue" and the corresponding attributeNames
    filter could be "Vehicle.Body.Engine.Type, Vehicle.Color". In this case, the API will filter vehicles with attribute
    name Vehicle.Body.Engine.Type that contains a value of 1.3 L R2 AND an attribute name Vehicle.Color that contains a
    value of "Blue". A request must con"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token for the next set of results. If the results of a search are large, only a portion of the
    results are returned, and a nextToken pagination token is returned in the response. To retrieve the next set of
    results, reissue the search request and include the returned token. When all results have been returned, the
    response does not contain a pagination token value."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return, between 1 and 100, inclusive."""

    list_response_scope: Optional[ListResponseScopeListVehiclesRequestOrStr] = Field(
        default=UNSET, alias="listResponseScope"
    )
    """When you set the listResponseScope parameter to METADATA_ONLY, the list response includes: vehicle name, Amazon
    Resource Name (ARN), creation time, and last modification time."""


class ListVehiclesRequestDict(TypedDict):
    model_manifest_arn: NotRequired[str]
    attribute_names: NotRequired[list[str]]
    attribute_values: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    list_response_scope: NotRequired[ListResponseScopeListVehiclesRequestOrStr]
