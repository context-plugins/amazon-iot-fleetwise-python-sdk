from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FormattedVss(SdkBaseModel):
    """Exactly one member is set."""

    vss_json: Optional[str] = Field(default=UNSET, alias="vssJson")
    """Provides the VSS in JSON format."""


class FormattedVssDict(TypedDict):
    vss_json: NotRequired[str]
