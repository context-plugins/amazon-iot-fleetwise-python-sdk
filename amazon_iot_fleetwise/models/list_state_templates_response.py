from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .state_template_summary import StateTemplateSummary, StateTemplateSummaryDict


class ListStateTemplatesResponse(SdkBaseModel):
    summaries: Optional[list[StateTemplateSummary]] = UNSET
    """A list of information about each state template."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListStateTemplatesResponseDict(TypedDict):
    summaries: NotRequired[list[StateTemplateSummaryDict]]
    next_token: NotRequired[str]
