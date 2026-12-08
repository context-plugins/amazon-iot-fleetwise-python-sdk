from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_encoding import DataEncodingOrStr
from .enums.data_type_custom_property import DataTypeCustomPropertyOrStr


class CustomProperty(SdkBaseModel):
    fully_qualified_name: str = Field(alias="fullyQualifiedName")
    """The fully qualified name of the custom property. For example, the fully qualified name of a custom property might
    be ComplexDataTypes.VehicleDataTypes.SVMCamera.FPS."""

    data_type: DataTypeCustomPropertyOrStr = Field(alias="dataType")
    """The data type for the custom property."""

    data_encoding: Optional[DataEncodingOrStr] = Field(default=UNSET, alias="dataEncoding")
    """Indicates whether the property is binary data."""

    description: Optional[str] = UNSET
    """A brief description of the custom property."""

    deprecation_message: Optional[str] = Field(default=UNSET, alias="deprecationMessage")
    """The deprecation message for the node or the branch that was moved or deleted."""

    comment: Optional[str] = UNSET
    """A comment in addition to the description."""

    struct_fully_qualified_name: Optional[str] = Field(default=UNSET, alias="structFullyQualifiedName")
    """The fully qualified name of the struct node for the custom property if the data type of the custom property is
    Struct or StructArray."""


class CustomPropertyDict(TypedDict):
    fully_qualified_name: str
    data_type: DataTypeCustomPropertyOrStr
    data_encoding: NotRequired[DataEncodingOrStr]
    description: NotRequired[str]
    deprecation_message: NotRequired[str]
    comment: NotRequired[str]
    struct_fully_qualified_name: NotRequired[str]
