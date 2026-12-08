from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_interface import NetworkInterface, NetworkInterfaceDict


class ListDecoderManifestNetworkInterfacesResponse(SdkBaseModel):
    network_interfaces: Optional[list[NetworkInterface]] = Field(default=UNSET, alias="networkInterfaces")
    """A list of information about network interfaces."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListDecoderManifestNetworkInterfacesResponseDict(TypedDict):
    network_interfaces: NotRequired[list[NetworkInterfaceDict]]
    next_token: NotRequired[str]
