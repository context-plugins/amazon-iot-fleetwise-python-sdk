from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_manifest_summary import ModelManifestSummary, ModelManifestSummaryDict


class ListModelManifestsResponse(SdkBaseModel):
    summaries: Optional[list[ModelManifestSummary]] = UNSET
    """A list of information about vehicle models."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListModelManifestsResponseDict(TypedDict):
    summaries: NotRequired[list[ModelManifestSummaryDict]]
    next_token: NotRequired[str]
