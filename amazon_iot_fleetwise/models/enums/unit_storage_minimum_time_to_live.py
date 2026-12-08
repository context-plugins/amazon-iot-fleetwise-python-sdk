from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitStorageMinimumTimeToLive(str, Enum):
    """The time increment type."""

    HOURS = "HOURS"
    DAYS = "DAYS"
    WEEKS = "WEEKS"

    __str__ = str.__str__


UnitStorageMinimumTimeToLiveOrStr: TypeAlias = Annotated[
    UnitStorageMinimumTimeToLive | str, open_enum_validator(UnitStorageMinimumTimeToLive)
]
