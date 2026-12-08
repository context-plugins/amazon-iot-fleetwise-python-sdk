from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssociationBehaviorCreateVehicleRequest(str, Enum):
    """An option to create a new Amazon Web Services IoT thing when creating a vehicle, or to validate an existing
    Amazon Web Services IoT thing as a vehicle. Default:"""

    CREATE_IOT_THING = "CreateIotThing"
    VALIDATE_IOT_THING_EXISTS = "ValidateIotThingExists"

    __str__ = str.__str__


AssociationBehaviorCreateVehicleRequestOrStr: TypeAlias = Annotated[
    AssociationBehaviorCreateVehicleRequest | str, open_enum_validator(AssociationBehaviorCreateVehicleRequest)
]
