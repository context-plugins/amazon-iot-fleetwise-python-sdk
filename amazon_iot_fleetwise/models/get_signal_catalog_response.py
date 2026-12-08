from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .node_counts import NodeCounts, NodeCountsDict


class GetSignalCatalogResponse(SdkBaseModel):
    name: str
    """The name of the signal catalog."""

    arn: str
    """The Amazon Resource Name (ARN) of the signal catalog."""

    description: Optional[str] = UNSET
    """A brief description of the signal catalog."""

    node_counts: Optional[NodeCounts] = Field(default=UNSET, alias="nodeCounts")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the signal catalog was created in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: RFC3339DateTime = Field(alias="lastModificationTime")
    """The last time the signal catalog was modified."""


class GetSignalCatalogResponseDict(TypedDict):
    name: str
    arn: str
    description: NotRequired[str]
    node_counts: NotRequired[NodeCountsDict]
    creation_time: RFC3339DateTime
    last_modification_time: RFC3339DateTime
