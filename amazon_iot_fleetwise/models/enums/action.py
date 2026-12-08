from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """Specifies how to update a campaign. The action can be one of the following: APPROVE - To approve delivering a
    data collection scheme to vehicles. SUSPEND - To suspend collecting signal data. The campaign is deleted from
    vehicles and all vehicles in the suspended campaign will stop sending data. RESUME - To reactivate the SUSPEND
    campaign. The campaign is redeployed to all vehicles and the vehicles will resume sending data. UPDATE - To update a
    campaign."""

    APPROVE = "APPROVE"
    SUSPEND = "SUSPEND"
    RESUME = "RESUME"
    UPDATE = "UPDATE"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
