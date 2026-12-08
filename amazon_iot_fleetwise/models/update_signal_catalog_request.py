from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .node import Node, NodeDict


class UpdateSignalCatalogRequest(SdkBaseModel):
    name: str
    """The name of the signal catalog to update."""

    description: Optional[str] = UNSET
    """A brief description of the signal catalog to update."""

    nodes_to_add: Optional[list[Node]] = Field(default=UNSET, alias="nodesToAdd")
    """A list of information about nodes to add to the signal catalog."""

    nodes_to_update: Optional[list[Node]] = Field(default=UNSET, alias="nodesToUpdate")
    """A list of information about nodes to update in the signal catalog."""

    nodes_to_remove: Optional[list[str]] = Field(default=UNSET, alias="nodesToRemove")
    """A list of fullyQualifiedName of nodes to remove from the signal catalog."""


class UpdateSignalCatalogRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    nodes_to_add: NotRequired[list[NodeDict]]
    nodes_to_update: NotRequired[list[NodeDict]]
    nodes_to_remove: NotRequired[list[str]]
