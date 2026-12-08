from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ros2_primitive_message_definition import Ros2PrimitiveMessageDefinition, Ros2PrimitiveMessageDefinitionDict


class PrimitiveMessageDefinition(SdkBaseModel):
    """Exactly one member is set."""

    ros2_primitive_message_definition: Optional[Ros2PrimitiveMessageDefinition] = Field(
        default=UNSET, alias="ros2PrimitiveMessageDefinition"
    )


class PrimitiveMessageDefinitionDict(TypedDict):
    ros2_primitive_message_definition: NotRequired[Ros2PrimitiveMessageDefinitionDict]
