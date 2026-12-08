from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ObdInterface(SdkBaseModel):
    name: str
    """The name of the interface."""

    request_message_id: int = Field(alias="requestMessageId")
    """The ID of the message requesting vehicle data."""

    obd_standard: Optional[str] = Field(default=UNSET, alias="obdStandard")
    """The standard OBD II PID."""

    pid_request_interval_seconds: Optional[int] = Field(default=UNSET, alias="pidRequestIntervalSeconds")
    """The maximum number message requests per second."""

    dtc_request_interval_seconds: Optional[int] = Field(default=UNSET, alias="dtcRequestIntervalSeconds")
    """The maximum number message requests per diagnostic trouble code per second."""

    use_extended_ids: Optional[str] = Field(default=UNSET, alias="useExtendedIds")
    """Whether to use extended IDs in the message."""

    has_transmission_ecu: Optional[str] = Field(default=UNSET, alias="hasTransmissionEcu")
    """Whether the vehicle has a transmission control module (TCM)."""


class ObdInterfaceDict(TypedDict):
    name: str
    request_message_id: int
    obd_standard: NotRequired[str]
    pid_request_interval_seconds: NotRequired[int]
    dtc_request_interval_seconds: NotRequired[int]
    use_extended_ids: NotRequired[str]
    has_transmission_ecu: NotRequired[str]
