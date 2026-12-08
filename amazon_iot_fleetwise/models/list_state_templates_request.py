from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.list_response_scope_aws_io_t_fleet_wise_state_template_api import (
    ListResponseScopeAwsIoTFleetWiseStateTemplateApiOrStr,
)


class ListStateTemplatesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return, between 1 and 100, inclusive."""

    list_response_scope: Optional[ListResponseScopeAwsIoTFleetWiseStateTemplateApiOrStr] = Field(
        default=UNSET, alias="listResponseScope"
    )
    """When you set the listResponseScope parameter to METADATA_ONLY, the list response includes: state template ID,
    Amazon Resource Name (ARN), creation time, and last modification time."""


class ListStateTemplatesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    list_response_scope: NotRequired[ListResponseScopeAwsIoTFleetWiseStateTemplateApiOrStr]
