from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The tag's key."""

    value: str = Field(alias="Value")
    """The tag's value."""


class TagModelDict(TypedDict):
    key: str
    value: str
