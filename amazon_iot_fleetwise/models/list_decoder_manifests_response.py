from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .decoder_manifest_summary import DecoderManifestSummary, DecoderManifestSummaryDict


class ListDecoderManifestsResponse(SdkBaseModel):
    summaries: Optional[list[DecoderManifestSummary]] = UNSET
    """A list of information about each decoder manifest."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListDecoderManifestsResponseDict(TypedDict):
    summaries: NotRequired[list[DecoderManifestSummaryDict]]
    next_token: NotRequired[str]
