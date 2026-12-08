from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invalid_signal import InvalidSignal, InvalidSignalDict


class InvalidSignalsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    invalid_signals: Optional[list[InvalidSignal]] = Field(default=UNSET, alias="invalidSignals")
    """The signals which caused the exception."""


class InvalidSignalsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    invalid_signals: NotRequired[list[InvalidSignalDict]]
