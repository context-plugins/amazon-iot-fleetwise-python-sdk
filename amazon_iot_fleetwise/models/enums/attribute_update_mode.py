from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeUpdateMode(str, Enum):
    """The method the specified attributes will update the existing attributes on the vehicle. UseOverwite to replace
    the vehicle attributes with the specified attributes. Or use Merge to combine all attributes. This is required if
    attributes are present in the input."""

    OVERWRITE = "Overwrite"
    MERGE = "Merge"

    __str__ = str.__str__


AttributeUpdateModeOrStr: TypeAlias = Annotated[AttributeUpdateMode | str, open_enum_validator(AttributeUpdateMode)]
