from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .can_signal import CanSignal, CanSignalDict
from .custom_decoding_signal import CustomDecodingSignal, CustomDecodingSignalDict
from .enums.type import TypeOrStr
from .message_signal import MessageSignal, MessageSignalDict
from .obd_signal import ObdSignal, ObdSignalDict


class SignalDecoder(SdkBaseModel):
    fully_qualified_name: str = Field(alias="fullyQualifiedName")
    """The fully qualified name of a signal decoder as defined in a vehicle model."""

    type_: TypeOrStr = Field(alias="type")
    """The network protocol for the vehicle. For example, CAN_SIGNAL specifies a protocol that defines how data is
    communicated between electronic control units (ECUs). OBD_SIGNAL specifies a protocol that defines how
    self-diagnostic data is communicated between ECUs."""

    interface_id: str = Field(alias="interfaceId")
    """The ID of a network interface that specifies what network protocol a vehicle follows."""

    can_signal: Optional[CanSignal] = Field(default=UNSET, alias="canSignal")
    obd_signal: Optional[ObdSignal] = Field(default=UNSET, alias="obdSignal")
    message_signal: Optional[MessageSignal] = Field(default=UNSET, alias="messageSignal")
    custom_decoding_signal: Optional[CustomDecodingSignal] = Field(default=UNSET, alias="customDecodingSignal")


class SignalDecoderDict(TypedDict):
    fully_qualified_name: str
    type_: TypeOrStr
    interface_id: str
    can_signal: NotRequired[CanSignalDict]
    obd_signal: NotRequired[ObdSignalDict]
    message_signal: NotRequired[MessageSignalDict]
    custom_decoding_signal: NotRequired[CustomDecodingSignalDict]
