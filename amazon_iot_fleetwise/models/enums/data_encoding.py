from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataEncoding(str, Enum):
    """Indicates whether the property is binary data."""

    BINARY = "BINARY"
    TYPED = "TYPED"

    __str__ = str.__str__


DataEncodingOrStr: TypeAlias = Annotated[DataEncoding | str, open_enum_validator(DataEncoding)]
