from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .signal_decoder import SignalDecoder, SignalDecoderDict


class ListDecoderManifestSignalsResponse(SdkBaseModel):
    signal_decoders: Optional[list[SignalDecoder]] = Field(default=UNSET, alias="signalDecoders")
    """Information about a list of signals to decode."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListDecoderManifestSignalsResponseDict(TypedDict):
    signal_decoders: NotRequired[list[SignalDecoderDict]]
    next_token: NotRequired[str]
