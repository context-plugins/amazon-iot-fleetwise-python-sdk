from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomDecodingInterface(SdkBaseModel):
    name: str
    """The name of the interface."""


class CustomDecodingInterfaceDict(TypedDict):
    name: str
