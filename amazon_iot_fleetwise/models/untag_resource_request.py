from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The ARN of the resource."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of the keys of the tags to be removed from the resource."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
