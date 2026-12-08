from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .primitive_message_definition import PrimitiveMessageDefinition, PrimitiveMessageDefinitionDict
from .structured_message_field_name_and_data_type_pair import (
    StructuredMessageFieldNameAndDataTypePair,
    StructuredMessageFieldNameAndDataTypePairDict,
)
from .structured_message_list_definition import StructuredMessageListDefinition, StructuredMessageListDefinitionDict


class StructuredMessage(SdkBaseModel):
    """Exactly one member is set."""

    primitive_message_definition: Optional[PrimitiveMessageDefinition] = Field(
        default=UNSET, alias="primitiveMessageDefinition"
    )
    """Exactly one member is set."""

    structured_message_list_definition: Optional[StructuredMessageListDefinition] = Field(
        default=UNSET, alias="structuredMessageListDefinition"
    )
    structured_message_definition: Optional[list[StructuredMessageFieldNameAndDataTypePair]] = Field(
        default=UNSET, alias="structuredMessageDefinition"
    )
    """Represents a struct type node of the complex data structure."""


class StructuredMessageDict(TypedDict):
    primitive_message_definition: NotRequired[PrimitiveMessageDefinitionDict]
    structured_message_list_definition: NotRequired[StructuredMessageListDefinitionDict]
    structured_message_definition: NotRequired[list[StructuredMessageFieldNameAndDataTypePairDict]]
