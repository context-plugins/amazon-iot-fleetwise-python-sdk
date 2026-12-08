from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_invalid_network_interface import ReasonInvalidNetworkInterfaceOrStr


class InvalidNetworkInterface(SdkBaseModel):
    interface_id: Optional[str] = Field(default=UNSET, alias="interfaceId")
    """The ID of the interface that isn't valid."""

    reason: Optional[ReasonInvalidNetworkInterfaceOrStr] = UNSET
    """A message about why the interface isn't valid."""


class InvalidNetworkInterfaceDict(TypedDict):
    interface_id: NotRequired[str]
    reason: NotRequired[ReasonInvalidNetworkInterfaceOrStr]
