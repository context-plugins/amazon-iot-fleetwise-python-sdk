from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateModelManifestRequest(SdkBaseModel):
    name: str
    """The name of the vehicle model to create."""

    description: Optional[str] = UNSET
    """A brief description of the vehicle model."""

    nodes: list[str]
    """A list of nodes, which are a general abstraction of signals."""

    signal_catalog_arn: str = Field(alias="signalCatalogArn")
    """The Amazon Resource Name (ARN) of a signal catalog."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the vehicle model."""


class CreateModelManifestRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    nodes: list[str]
    signal_catalog_arn: str
    tags: NotRequired[list[TagModelDict]]
