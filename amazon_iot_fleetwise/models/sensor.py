from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_type_sensor import DataTypeSensorOrStr


class Sensor(SdkBaseModel):
    fully_qualified_name: str = Field(alias="fullyQualifiedName")
    """The fully qualified name of the sensor. For example, the fully qualified name of a sensor might be
    Vehicle.Body.Engine.Battery."""

    data_type: DataTypeSensorOrStr = Field(alias="dataType")
    """The specified data type of the sensor."""

    description: Optional[str] = UNSET
    """A brief description of a sensor."""

    unit: Optional[str] = UNSET
    """The scientific unit of measurement for data collected by the sensor."""

    allowed_values: Optional[list[str]] = Field(default=UNSET, alias="allowedValues")
    """A list of possible values a sensor can take."""

    min: Optional[float] = UNSET
    """The specified possible minimum value of the sensor."""

    max: Optional[float] = UNSET
    """The specified possible maximum value of the sensor."""

    deprecation_message: Optional[str] = Field(default=UNSET, alias="deprecationMessage")
    """The deprecation message for the node or the branch that was moved or deleted."""

    comment: Optional[str] = UNSET
    """A comment in addition to the description."""

    struct_fully_qualified_name: Optional[str] = Field(default=UNSET, alias="structFullyQualifiedName")
    """The fully qualified name of the struct node for a sensor if the data type of the actuator is Struct or
    StructArray. For example, the struct fully qualified name of a sensor might be Vehicle.ADAS.CameraStruct."""


class SensorDict(TypedDict):
    fully_qualified_name: str
    data_type: DataTypeSensorOrStr
    description: NotRequired[str]
    unit: NotRequired[str]
    allowed_values: NotRequired[list[str]]
    min: NotRequired[float]
    max: NotRequired[float]
    deprecation_message: NotRequired[str]
    comment: NotRequired[str]
    struct_fully_qualified_name: NotRequired[str]
