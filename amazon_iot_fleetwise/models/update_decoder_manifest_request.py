from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_for_unmapped_signals import DefaultForUnmappedSignalsOrStr
from .enums.status_update_decoder_manifest_request import StatusUpdateDecoderManifestRequestOrStr
from .network_interface import NetworkInterface, NetworkInterfaceDict
from .signal_decoder import SignalDecoder, SignalDecoderDict


class UpdateDecoderManifestRequest(SdkBaseModel):
    name: str
    """The name of the decoder manifest to update."""

    description: Optional[str] = UNSET
    """A brief description of the decoder manifest to update."""

    signal_decoders_to_add: Optional[list[SignalDecoder]] = Field(default=UNSET, alias="signalDecodersToAdd")
    """A list of information about decoding additional signals to add to the decoder manifest."""

    signal_decoders_to_update: Optional[list[SignalDecoder]] = Field(default=UNSET, alias="signalDecodersToUpdate")
    """A list of updated information about decoding signals to update in the decoder manifest."""

    signal_decoders_to_remove: Optional[list[str]] = Field(default=UNSET, alias="signalDecodersToRemove")
    """A list of signal decoders to remove from the decoder manifest."""

    network_interfaces_to_add: Optional[list[NetworkInterface]] = Field(default=UNSET, alias="networkInterfacesToAdd")
    """A list of information about the network interfaces to add to the decoder manifest."""

    network_interfaces_to_update: Optional[list[NetworkInterface]] = Field(
        default=UNSET, alias="networkInterfacesToUpdate"
    )
    """A list of information about the network interfaces to update in the decoder manifest."""

    network_interfaces_to_remove: Optional[list[str]] = Field(default=UNSET, alias="networkInterfacesToRemove")
    """A list of network interfaces to remove from the decoder manifest."""

    status: Optional[StatusUpdateDecoderManifestRequestOrStr] = UNSET
    """The state of the decoder manifest. If the status is ACTIVE, the decoder manifest can't be edited. If the status
    is DRAFT, you can edit the decoder manifest."""

    default_for_unmapped_signals: Optional[DefaultForUnmappedSignalsOrStr] = Field(
        default=UNSET, alias="defaultForUnmappedSignals"
    )
    """Use default decoders for all unmapped signals in the model. You don't need to provide any detailed decoding
    information. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information,
    see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide."""


class UpdateDecoderManifestRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    signal_decoders_to_add: NotRequired[list[SignalDecoderDict]]
    signal_decoders_to_update: NotRequired[list[SignalDecoderDict]]
    signal_decoders_to_remove: NotRequired[list[str]]
    network_interfaces_to_add: NotRequired[list[NetworkInterfaceDict]]
    network_interfaces_to_update: NotRequired[list[NetworkInterfaceDict]]
    network_interfaces_to_remove: NotRequired[list[str]]
    status: NotRequired[StatusUpdateDecoderManifestRequestOrStr]
    default_for_unmapped_signals: NotRequired[DefaultForUnmappedSignalsOrStr]
