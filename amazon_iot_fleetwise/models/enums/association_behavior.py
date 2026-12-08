from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssociationBehavior(str, Enum):
    """An option to create a new Amazon Web Services IoT thing when creating a vehicle, or to validate an existing thing
    as a vehicle."""

    CREATE_IOT_THING = "CreateIotThing"
    VALIDATE_IOT_THING_EXISTS = "ValidateIotThingExists"

    __str__ = str.__str__


AssociationBehaviorOrStr: TypeAlias = Annotated[AssociationBehavior | str, open_enum_validator(AssociationBehavior)]
