from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The network protocol for the vehicle. For example, CAN_SIGNAL specifies a protocol that defines how data is
    communicated between electronic control units (ECUs). OBD_SIGNAL specifies a protocol that defines how
    self-diagnostic data is communicated between ECUs."""

    CAN_SIGNAL = "CAN_SIGNAL"
    OBD_SIGNAL = "OBD_SIGNAL"
    MESSAGE_SIGNAL = "MESSAGE_SIGNAL"
    CUSTOM_DECODING_SIGNAL = "CUSTOM_DECODING_SIGNAL"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
