from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel

if TYPE_CHECKING:
    from .structured_message import StructuredMessage, StructuredMessageDict


class StructuredMessageFieldNameAndDataTypePair(SdkBaseModel):
    field_name: str = Field(alias="fieldName")
    """The field name of the structured message. It determines how a data value is referenced in the target language."""

    data_type: StructuredMessage = Field(alias="dataType")
    """Exactly one member is set."""


class StructuredMessageFieldNameAndDataTypePairDict(TypedDict):
    field_name: str
    data_type: StructuredMessageDict
