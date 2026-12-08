from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeNetworkInterface(str, Enum):
    """The network protocol for the vehicle. For example, CAN_SIGNAL specifies a protocol that defines how data is
    communicated between electronic control units (ECUs). OBD_SIGNAL specifies a protocol that defines how
    self-diagnostic data is communicated between ECUs."""

    CAN_INTERFACE = "CAN_INTERFACE"
    OBD_INTERFACE = "OBD_INTERFACE"
    VEHICLE_MIDDLEWARE = "VEHICLE_MIDDLEWARE"
    CUSTOM_DECODING_INTERFACE = "CUSTOM_DECODING_INTERFACE"

    __str__ = str.__str__


TypeNetworkInterfaceOrStr: TypeAlias = Annotated[TypeNetworkInterface | str, open_enum_validator(TypeNetworkInterface)]
