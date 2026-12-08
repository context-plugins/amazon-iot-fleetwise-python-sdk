from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .node import Node, NodeDict


class ListSignalCatalogNodesResponse(SdkBaseModel):
    nodes: Optional[list[Node]] = UNSET
    """A list of information about nodes."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results, or null if there are no more results."""


class ListSignalCatalogNodesResponseDict(TypedDict):
    nodes: NotRequired[list[NodeDict]]
    next_token: NotRequired[str]
