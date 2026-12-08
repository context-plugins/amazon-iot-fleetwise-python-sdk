from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .can_interface import CanInterface, CanInterfaceDict
from .custom_decoding_interface import CustomDecodingInterface, CustomDecodingInterfaceDict
from .enums.type_network_interface import TypeNetworkInterfaceOrStr
from .obd_interface import ObdInterface, ObdInterfaceDict
from .vehicle_middleware import VehicleMiddleware, VehicleMiddlewareDict


class NetworkInterface(SdkBaseModel):
    interface_id: str = Field(alias="interfaceId")
    """The ID of the network interface."""

    type_: TypeNetworkInterfaceOrStr = Field(alias="type")
    """The network protocol for the vehicle. For example, CAN_SIGNAL specifies a protocol that defines how data is
    communicated between electronic control units (ECUs). OBD_SIGNAL specifies a protocol that defines how
    self-diagnostic data is communicated between ECUs."""

    can_interface: Optional[CanInterface] = Field(default=UNSET, alias="canInterface")
    obd_interface: Optional[ObdInterface] = Field(default=UNSET, alias="obdInterface")
    vehicle_middleware: Optional[VehicleMiddleware] = Field(default=UNSET, alias="vehicleMiddleware")
    custom_decoding_interface: Optional[CustomDecodingInterface] = Field(default=UNSET, alias="customDecodingInterface")


class NetworkInterfaceDict(TypedDict):
    interface_id: str
    type_: TypeNetworkInterfaceOrStr
    can_interface: NotRequired[CanInterfaceDict]
    obd_interface: NotRequired[ObdInterfaceDict]
    vehicle_middleware: NotRequired[VehicleMiddlewareDict]
    custom_decoding_interface: NotRequired[CustomDecodingInterfaceDict]
