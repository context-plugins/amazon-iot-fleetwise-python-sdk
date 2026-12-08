from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetCampaignResponse(str, Enum):
    """The state of the campaign. The status can be one of: CREATING, WAITING_FOR_APPROVAL, RUNNING, and SUSPENDED."""

    CREATING = "CREATING"
    WAITING_FOR_APPROVAL = "WAITING_FOR_APPROVAL"
    RUNNING = "RUNNING"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


StatusGetCampaignResponseOrStr: TypeAlias = Annotated[
    StatusGetCampaignResponse | str, open_enum_validator(StatusGetCampaignResponse)
]
