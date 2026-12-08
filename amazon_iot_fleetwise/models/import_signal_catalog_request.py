from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .formatted_vss import FormattedVss, FormattedVssDict
from .tag_model import TagModel, TagModelDict


class ImportSignalCatalogRequest(SdkBaseModel):
    name: str
    """The name of the signal catalog to import."""

    description: Optional[str] = UNSET
    """A brief description of the signal catalog."""

    vss: Optional[FormattedVss] = UNSET
    """Exactly one member is set."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the signal catalog."""


class ImportSignalCatalogRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    vss: NotRequired[FormattedVssDict]
    tags: NotRequired[list[TagModelDict]]
