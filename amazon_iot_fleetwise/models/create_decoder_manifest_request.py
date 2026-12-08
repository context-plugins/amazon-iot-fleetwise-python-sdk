from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_for_unmapped_signals import DefaultForUnmappedSignalsOrStr
from .network_interface import NetworkInterface, NetworkInterfaceDict
from .signal_decoder import SignalDecoder, SignalDecoderDict
from .tag_model import TagModel, TagModelDict


class CreateDecoderManifestRequest(SdkBaseModel):
    name: str
    """The unique name of the decoder manifest to create."""

    description: Optional[str] = UNSET
    """A brief description of the decoder manifest."""

    model_manifest_arn: str = Field(alias="modelManifestArn")
    """The Amazon Resource Name (ARN) of the vehicle model (model manifest)."""

    signal_decoders: Optional[list[SignalDecoder]] = Field(default=UNSET, alias="signalDecoders")
    """A list of information about signal decoders."""

    network_interfaces: Optional[list[NetworkInterface]] = Field(default=UNSET, alias="networkInterfaces")
    """A list of information about available network interfaces."""

    default_for_unmapped_signals: Optional[DefaultForUnmappedSignalsOrStr] = Field(
        default=UNSET, alias="defaultForUnmappedSignals"
    )
    """Use default decoders for all unmapped signals in the model. You don't need to provide any detailed decoding
    information. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information,
    see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the decoder manifest."""


class CreateDecoderManifestRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    model_manifest_arn: str
    signal_decoders: NotRequired[list[SignalDecoderDict]]
    network_interfaces: NotRequired[list[NetworkInterfaceDict]]
    default_for_unmapped_signals: NotRequired[DefaultForUnmappedSignalsOrStr]
    tags: NotRequired[list[TagModelDict]]
