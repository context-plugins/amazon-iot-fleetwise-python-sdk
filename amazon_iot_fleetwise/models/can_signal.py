from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.signal_value_type import SignalValueTypeOrStr


class CanSignal(SdkBaseModel):
    message_id: int = Field(alias="messageId")
    """The ID of the message."""

    is_big_endian: str = Field(alias="isBigEndian")
    """Whether the byte ordering of a CAN message is big-endian."""

    is_signed: str = Field(alias="isSigned")
    """Determines whether the message is signed (true) or not (false). If it's signed, the message can represent both
    positive and negative numbers. The isSigned parameter only applies to the INTEGER raw signal type, and it doesn't
    affect the FLOATING_POINT raw signal type."""

    start_bit: int = Field(alias="startBit")
    """Indicates the beginning of the CAN signal. This should always be the least significant bit (LSB). This value
    might be different from the value in a DBC file. For little endian signals, startBit is the same value as in the DBC
    file. For big endian signals in a DBC file, the start bit is the most significant bit (MSB). You will have to
    calculate the LSB instead and pass it as the startBit."""

    offset: float
    """The offset used to calculate the signal value. Combined with factor, the calculation is value = raw_value *
    factor + offset."""

    factor: float
    """A multiplier used to decode the CAN message."""

    length: int
    """How many bytes of data are in the message."""

    name: Optional[str] = UNSET
    """The name of the signal."""

    signal_value_type: Optional[SignalValueTypeOrStr] = Field(default=UNSET, alias="signalValueType")
    """The value type of the signal. The default value is INTEGER."""


class CanSignalDict(TypedDict):
    message_id: int
    is_big_endian: str
    is_signed: str
    start_bit: int
    offset: float
    factor: float
    length: int
    name: NotRequired[str]
    signal_value_type: NotRequired[SignalValueTypeOrStr]
