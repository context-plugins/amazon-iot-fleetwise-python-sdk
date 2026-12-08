from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .node import Node, NodeDict
from .tag_model import TagModel, TagModelDict


class CreateSignalCatalogRequest(SdkBaseModel):
    name: str
    """The name of the signal catalog to create."""

    description: Optional[str] = UNSET
    """A brief description of the signal catalog."""

    nodes: Optional[list[Node]] = UNSET
    """A list of information about nodes, which are a general abstraction of signals. For more information, see the API
    data type."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the signal catalog."""


class CreateSignalCatalogRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    nodes: NotRequired[list[NodeDict]]
    tags: NotRequired[list[TagModelDict]]
