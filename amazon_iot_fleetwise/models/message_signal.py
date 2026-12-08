from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .structured_message import StructuredMessage, StructuredMessageDict


class MessageSignal(SdkBaseModel):
    topic_name: str = Field(alias="topicName")
    """The topic name for the message signal. It corresponds to topics in ROS 2."""

    structured_message: StructuredMessage = Field(alias="structuredMessage")
    """Exactly one member is set."""


class MessageSignalDict(TypedDict):
    topic_name: str
    structured_message: StructuredMessageDict
