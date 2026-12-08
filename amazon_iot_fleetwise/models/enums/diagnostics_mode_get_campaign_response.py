from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DiagnosticsModeGetCampaignResponse(str, Enum):
    """Option for a vehicle to send diagnostic trouble codes to Amazon Web Services IoT FleetWise."""

    OFF = "OFF"
    SEND_ACTIVE_DTCS = "SEND_ACTIVE_DTCS"

    __str__ = str.__str__


DiagnosticsModeGetCampaignResponseOrStr: TypeAlias = Annotated[
    DiagnosticsModeGetCampaignResponse | str, open_enum_validator(DiagnosticsModeGetCampaignResponse)
]
