from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidSignal(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the signal that isn't valid."""

    reason: Optional[str] = UNSET
    """A message about why the signal isn't valid."""


class InvalidSignalDict(TypedDict):
    name: NotRequired[str]
    reason: NotRequired[str]
