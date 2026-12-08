from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.list_type import ListTypeOrStr

if TYPE_CHECKING:
    from .structured_message import StructuredMessage, StructuredMessageDict


class StructuredMessageListDefinition(SdkBaseModel):
    name: str
    """The name of the structured message list definition."""

    member_type: StructuredMessage = Field(alias="memberType")
    """Exactly one member is set."""

    list_type: ListTypeOrStr = Field(alias="listType")
    """The type of list of the structured message list definition."""

    capacity: Optional[int] = UNSET
    """The capacity of the structured message list definition when the list type is FIXED_CAPACITY or
    DYNAMIC_BOUNDED_CAPACITY."""


class StructuredMessageListDefinitionDict(TypedDict):
    name: str
    member_type: StructuredMessageDict
    list_type: ListTypeOrStr
    capacity: NotRequired[int]
