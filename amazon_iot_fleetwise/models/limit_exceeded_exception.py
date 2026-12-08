from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LimitExceededException(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The identifier of the resource that was exceeded."""

    resource_type: str = Field(alias="resourceType")
    """The type of resource that was exceeded."""


class LimitExceededExceptionDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
