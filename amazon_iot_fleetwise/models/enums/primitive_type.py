from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrimitiveType(str, Enum):
    """The primitive type (integer, floating point, boolean, etc.) for the ROS 2 primitive message definition."""

    BOOL = "BOOL"
    BYTE = "BYTE"
    CHAR = "CHAR"
    FLOAT32 = "FLOAT32"
    FLOAT64 = "FLOAT64"
    INT8 = "INT8"
    UINT8 = "UINT8"
    INT16 = "INT16"
    UINT16 = "UINT16"
    INT32 = "INT32"
    UINT32 = "UINT32"
    INT64 = "INT64"
    UINT64 = "UINT64"
    STRING = "STRING"
    WSTRING = "WSTRING"

    __str__ = str.__str__


PrimitiveTypeOrStr: TypeAlias = Annotated[PrimitiveType | str, open_enum_validator(PrimitiveType)]
