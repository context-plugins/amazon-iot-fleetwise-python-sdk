from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitStorageMaximumSize(str, Enum):
    """The data type of the data to store."""

    MB = "MB"
    GB = "GB"
    TB = "TB"

    __str__ = str.__str__


UnitStorageMaximumSizeOrStr: TypeAlias = Annotated[
    UnitStorageMaximumSize | str, open_enum_validator(UnitStorageMaximumSize)
]
