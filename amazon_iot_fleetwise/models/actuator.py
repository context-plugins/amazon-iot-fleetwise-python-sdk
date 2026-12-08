from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_type import DataTypeOrStr


class Actuator(SdkBaseModel):
    fully_qualified_name: str = Field(alias="fullyQualifiedName")
    """The fully qualified name of the actuator. For example, the fully qualified name of an actuator might be
    Vehicle.Front.Left.Door.Lock."""

    data_type: DataTypeOrStr = Field(alias="dataType")
    """The specified data type of the actuator."""

    description: Optional[str] = UNSET
    """A brief description of the actuator."""

    unit: Optional[str] = UNSET
    """The scientific unit for the actuator."""

    allowed_values: Optional[list[str]] = Field(default=UNSET, alias="allowedValues")
    """A list of possible values an actuator can take."""

    min: Optional[float] = UNSET
    """The specified possible minimum value of an actuator."""

    max: Optional[float] = UNSET
    """The specified possible maximum value of an actuator."""

    assigned_value: Optional[str] = Field(default=UNSET, alias="assignedValue")
    """A specified value for the actuator."""

    deprecation_message: Optional[str] = Field(default=UNSET, alias="deprecationMessage")
    """The deprecation message for the node or the branch that was moved or deleted."""

    comment: Optional[str] = UNSET
    """A comment in addition to the description."""

    struct_fully_qualified_name: Optional[str] = Field(default=UNSET, alias="structFullyQualifiedName")
    """The fully qualified name of the struct node for the actuator if the data type of the actuator is Struct or
    StructArray. For example, the struct fully qualified name of an actuator might be Vehicle.Door.LockStruct."""


class ActuatorDict(TypedDict):
    fully_qualified_name: str
    data_type: DataTypeOrStr
    description: NotRequired[str]
    unit: NotRequired[str]
    allowed_values: NotRequired[list[str]]
    min: NotRequired[float]
    max: NotRequired[float]
    assigned_value: NotRequired[str]
    deprecation_message: NotRequired[str]
    comment: NotRequired[str]
    struct_fully_qualified_name: NotRequired[str]
