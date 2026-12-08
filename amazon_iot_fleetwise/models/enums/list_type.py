from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ListType(str, Enum):
    """The type of list of the structured message list definition."""

    FIXED_CAPACITY = "FIXED_CAPACITY"
    DYNAMIC_UNBOUNDED_CAPACITY = "DYNAMIC_UNBOUNDED_CAPACITY"
    DYNAMIC_BOUNDED_CAPACITY = "DYNAMIC_BOUNDED_CAPACITY"

    __str__ = str.__str__


ListTypeOrStr: TypeAlias = Annotated[ListType | str, open_enum_validator(ListType)]
