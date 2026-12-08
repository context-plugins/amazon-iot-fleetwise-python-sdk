from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invalid_network_interface import InvalidNetworkInterface, InvalidNetworkInterfaceDict
from .invalid_signal_decoder import InvalidSignalDecoder, InvalidSignalDecoderDict


class DecoderManifestValidationExceptionError(SdkBaseModel):
    invalid_signals: Optional[list[InvalidSignalDecoder]] = Field(default=UNSET, alias="invalidSignals")
    """The request couldn't be completed because of invalid signals in the request."""

    invalid_network_interfaces: Optional[list[InvalidNetworkInterface]] = Field(
        default=UNSET, alias="invalidNetworkInterfaces"
    )
    """The request couldn't be completed because of invalid network interfaces in the request."""

    message: Optional[str] = UNSET


class DecoderManifestValidationExceptionErrorDict(TypedDict):
    invalid_signals: NotRequired[list[InvalidSignalDecoderDict]]
    invalid_network_interfaces: NotRequired[list[InvalidNetworkInterfaceDict]]
    message: NotRequired[str]
