from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateStateTemplateResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the state template."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the state template."""

    id: Optional[str] = UNSET
    """The unique ID of the state template."""


class UpdateStateTemplateResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    id: NotRequired[str]
