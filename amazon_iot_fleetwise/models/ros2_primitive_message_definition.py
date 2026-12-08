from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.primitive_type import PrimitiveTypeOrStr


class Ros2PrimitiveMessageDefinition(SdkBaseModel):
    primitive_type: PrimitiveTypeOrStr = Field(alias="primitiveType")
    """The primitive type (integer, floating point, boolean, etc.) for the ROS 2 primitive message definition."""

    offset: Optional[float] = UNSET
    """The offset used to calculate the signal value. Combined with scaling, the calculation is value = raw_value *
    scaling + offset."""

    scaling: Optional[float] = UNSET
    """A multiplier used to decode the message."""

    upper_bound: Optional[int] = Field(default=UNSET, alias="upperBound")
    """An optional attribute specifying the upper bound for STRING and WSTRING."""


class Ros2PrimitiveMessageDefinitionDict(TypedDict):
    primitive_type: PrimitiveTypeOrStr
    offset: NotRequired[float]
    scaling: NotRequired[float]
    upper_bound: NotRequired[int]
