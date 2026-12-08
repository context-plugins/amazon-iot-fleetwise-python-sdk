from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CanInterface(SdkBaseModel):
    name: str
    """The unique name of the interface."""

    protocol_name: Optional[str] = Field(default=UNSET, alias="protocolName")
    """The name of the communication protocol for the interface."""

    protocol_version: Optional[str] = Field(default=UNSET, alias="protocolVersion")
    """The version of the communication protocol for the interface."""


class CanInterfaceDict(TypedDict):
    name: str
    protocol_name: NotRequired[str]
    protocol_version: NotRequired[str]
