from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.signal_value_type import SignalValueTypeOrStr


class ObdSignal(SdkBaseModel):
    pid_response_length: int = Field(alias="pidResponseLength")
    """The length of the requested data."""

    service_mode: int = Field(alias="serviceMode")
    """The mode of operation (diagnostic service) in a message."""

    pid: int
    """The diagnostic code used to request data from a vehicle for this signal."""

    scaling: float
    """A multiplier used to decode the message."""

    offset: float
    """The offset used to calculate the signal value. Combined with scaling, the calculation is value = raw_value *
    scaling + offset."""

    start_byte: int = Field(alias="startByte")
    """Indicates the beginning of the message."""

    byte_length: int = Field(alias="byteLength")
    """The length of a message."""

    bit_right_shift: Optional[int] = Field(default=UNSET, alias="bitRightShift")
    """The number of positions to shift bits in the message."""

    bit_mask_length: Optional[int] = Field(default=UNSET, alias="bitMaskLength")
    """The number of bits to mask in a message."""

    is_signed: Optional[str] = Field(default=UNSET, alias="isSigned")
    """Determines whether the message is signed (true) or not (false). If it's signed, the message can represent both
    positive and negative numbers. The isSigned parameter only applies to the INTEGER raw signal type, and it doesn't
    affect the FLOATING_POINT raw signal type. The default value is false."""

    signal_value_type: Optional[SignalValueTypeOrStr] = Field(default=UNSET, alias="signalValueType")
    """The value type of the signal. The default value is INTEGER."""


class ObdSignalDict(TypedDict):
    pid_response_length: int
    service_mode: int
    pid: int
    scaling: float
    offset: float
    start_byte: int
    byte_length: int
    bit_right_shift: NotRequired[int]
    bit_mask_length: NotRequired[int]
    is_signed: NotRequired[str]
    signal_value_type: NotRequired[SignalValueTypeOrStr]
