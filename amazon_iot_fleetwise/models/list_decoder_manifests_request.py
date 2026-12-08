from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.list_response_scope_list_decoder_manifests_request import ListResponseScopeListDecoderManifestsRequestOrStr


class ListDecoderManifestsRequest(SdkBaseModel):
    model_manifest_arn: Optional[str] = Field(default=UNSET, alias="modelManifestArn")
    """The Amazon Resource Name (ARN) of a vehicle model (model manifest) associated with the decoder manifest."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token for the next set of results. If the results of a search are large, only a portion of the
    results are returned, and a nextToken pagination token is returned in the response. To retrieve the next set of
    results, reissue the search request and include the returned token. When all results have been returned, the
    response does not contain a pagination token value."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return, between 1 and 100, inclusive."""

    list_response_scope: Optional[ListResponseScopeListDecoderManifestsRequestOrStr] = Field(
        default=UNSET, alias="listResponseScope"
    )
    """When you set the listResponseScope parameter to METADATA_ONLY, the list response includes: decoder manifest name,
    Amazon Resource Name (ARN), creation time, and last modification time."""


class ListDecoderManifestsRequestDict(TypedDict):
    model_manifest_arn: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    list_response_scope: NotRequired[ListResponseScopeListDecoderManifestsRequestOrStr]
