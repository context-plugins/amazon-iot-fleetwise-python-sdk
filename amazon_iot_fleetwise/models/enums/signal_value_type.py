from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SignalValueType(str, Enum):
    """The value type of the signal. The default value is INTEGER."""

    INTEGER = "INTEGER"
    FLOATING_POINT = "FLOATING_POINT"

    __str__ = str.__str__


SignalValueTypeOrStr: TypeAlias = Annotated[SignalValueType | str, open_enum_validator(SignalValueType)]
