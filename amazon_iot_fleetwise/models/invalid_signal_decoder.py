from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class InvalidSignalDecoder(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of a signal decoder that isn't valid."""

    reason: Optional[ReasonOrStr] = UNSET
    """A message about why the signal decoder isn't valid."""

    hint: Optional[str] = UNSET
    """The possible cause for the invalid signal decoder."""


class InvalidSignalDecoderDict(TypedDict):
    name: NotRequired[str]
    reason: NotRequired[ReasonOrStr]
    hint: NotRequired[str]
