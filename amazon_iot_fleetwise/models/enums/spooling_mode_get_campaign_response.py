from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SpoolingModeGetCampaignResponse(str, Enum):
    """Whether to store collected data after a vehicle lost a connection with the cloud. After a connection is
    re-established, the data is automatically forwarded to Amazon Web Services IoT FleetWise."""

    OFF = "OFF"
    TO_DISK = "TO_DISK"

    __str__ = str.__str__


SpoolingModeGetCampaignResponseOrStr: TypeAlias = Annotated[
    SpoolingModeGetCampaignResponse | str, open_enum_validator(SpoolingModeGetCampaignResponse)
]
