from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SignalNodeType(str, Enum):
    """The type of node in the signal catalog."""

    SENSOR = "SENSOR"
    ACTUATOR = "ACTUATOR"
    ATTRIBUTE = "ATTRIBUTE"
    BRANCH = "BRANCH"
    CUSTOM_STRUCT = "CUSTOM_STRUCT"
    CUSTOM_PROPERTY = "CUSTOM_PROPERTY"

    __str__ = str.__str__


SignalNodeTypeOrStr: TypeAlias = Annotated[SignalNodeType | str, open_enum_validator(SignalNodeType)]
