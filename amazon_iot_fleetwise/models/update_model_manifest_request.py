from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_draft import StatusDraftOrStr


class UpdateModelManifestRequest(SdkBaseModel):
    name: str
    """The name of the vehicle model to update."""

    description: Optional[str] = UNSET
    """A brief description of the vehicle model."""

    nodes_to_add: Optional[list[str]] = Field(default=UNSET, alias="nodesToAdd")
    """A list of fullyQualifiedName of nodes, which are a general abstraction of signals, to add to the vehicle
    model."""

    nodes_to_remove: Optional[list[str]] = Field(default=UNSET, alias="nodesToRemove")
    """A list of fullyQualifiedName of nodes, which are a general abstraction of signals, to remove from the vehicle
    model."""

    status: Optional[StatusDraftOrStr] = UNSET
    """The state of the vehicle model. If the status is ACTIVE, the vehicle model can't be edited. If the status is
    DRAFT, you can edit the vehicle model."""


class UpdateModelManifestRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    nodes_to_add: NotRequired[list[str]]
    nodes_to_remove: NotRequired[list[str]]
    status: NotRequired[StatusDraftOrStr]
