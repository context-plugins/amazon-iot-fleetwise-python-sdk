from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomStruct(SdkBaseModel):
    fully_qualified_name: str = Field(alias="fullyQualifiedName")
    """The fully qualified name of the custom structure. For example, the fully qualified name of a custom structure
    might be ComplexDataTypes.VehicleDataTypes.SVMCamera."""

    description: Optional[str] = UNSET
    """A brief description of the custom structure."""

    deprecation_message: Optional[str] = Field(default=UNSET, alias="deprecationMessage")
    """The deprecation message for the node or the branch that was moved or deleted."""

    comment: Optional[str] = UNSET
    """A comment in addition to the description."""


class CustomStructDict(TypedDict):
    fully_qualified_name: str
    description: NotRequired[str]
    deprecation_message: NotRequired[str]
    comment: NotRequired[str]
