from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The state of a campaign. The status can be one of the following: CREATING - Amazon Web Services IoT FleetWise is
    processing your request to create the campaign. WAITING_FOR_APPROVAL - After a campaign is created, it enters the
    WAITING_FOR_APPROVAL state. To allow Amazon Web Services IoT FleetWise to deploy the campaign to the target vehicle
    or fleet, use the API operation to approve the campaign. RUNNING - The campaign is active. SUSPENDED - The campaign
    is suspended. To resume the campaign, use the API operation."""

    CREATING = "CREATING"
    WAITING_FOR_APPROVAL = "WAITING_FOR_APPROVAL"
    RUNNING = "RUNNING"
    SUSPENDED = "SUSPENDED"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
