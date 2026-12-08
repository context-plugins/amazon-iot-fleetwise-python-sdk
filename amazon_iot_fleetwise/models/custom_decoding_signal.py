from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomDecodingSignal(SdkBaseModel):
    id: str
    """The ID of the signal."""


class CustomDecodingSignalDict(TypedDict):
    id: str
