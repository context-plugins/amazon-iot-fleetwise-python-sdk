from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the parameter field with the validation error."""

    message: str
    """A message about the validation error."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
