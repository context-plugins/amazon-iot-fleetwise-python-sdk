from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_type_attribute import DataTypeAttributeOrStr


class Attribute(SdkBaseModel):
    fully_qualified_name: str = Field(alias="fullyQualifiedName")
    """The fully qualified name of the attribute. For example, the fully qualified name of an attribute might be
    Vehicle.Body.Engine.Type."""

    data_type: DataTypeAttributeOrStr = Field(alias="dataType")
    """The specified data type of the attribute."""

    description: Optional[str] = UNSET
    """A brief description of the attribute."""

    unit: Optional[str] = UNSET
    """The scientific unit for the attribute."""

    allowed_values: Optional[list[str]] = Field(default=UNSET, alias="allowedValues")
    """A list of possible values an attribute can be assigned."""

    min: Optional[float] = UNSET
    """The specified possible minimum value of the attribute."""

    max: Optional[float] = UNSET
    """The specified possible maximum value of the attribute."""

    assigned_value: Optional[str] = Field(default=UNSET, alias="assignedValue")
    """A specified value for the attribute."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """The default value of the attribute."""

    deprecation_message: Optional[str] = Field(default=UNSET, alias="deprecationMessage")
    """The deprecation message for the node or the branch that was moved or deleted."""

    comment: Optional[str] = UNSET
    """A comment in addition to the description."""


class AttributeDict(TypedDict):
    fully_qualified_name: str
    data_type: DataTypeAttributeOrStr
    description: NotRequired[str]
    unit: NotRequired[str]
    allowed_values: NotRequired[list[str]]
    min: NotRequired[float]
    max: NotRequired[float]
    assigned_value: NotRequired[str]
    default_value: NotRequired[str]
    deprecation_message: NotRequired[str]
    comment: NotRequired[str]
