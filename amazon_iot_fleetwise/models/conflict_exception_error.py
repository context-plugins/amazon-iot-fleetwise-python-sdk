from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConflictExceptionError(SdkBaseModel):
    message: str
    resource: str
    """The resource on which there are conflicting operations."""

    resource_type: str = Field(alias="resourceType")
    """The type of resource on which there are conflicting operations.."""


class ConflictExceptionErrorDict(TypedDict):
    message: str
    resource: str
    resource_type: str
