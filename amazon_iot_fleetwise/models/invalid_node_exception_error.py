from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .node import Node, NodeDict


class InvalidNodeExceptionError(SdkBaseModel):
    invalid_nodes: Optional[list[Node]] = Field(default=UNSET, alias="invalidNodes")
    """The specified node type isn't valid."""

    reason: Optional[str] = UNSET
    """The reason the node validation failed."""

    message: Optional[str] = UNSET


class InvalidNodeExceptionErrorDict(TypedDict):
    invalid_nodes: NotRequired[list[NodeDict]]
    reason: NotRequired[str]
    message: NotRequired[str]
