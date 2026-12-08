from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteStateTemplateRequest(SdkBaseModel):
    identifier: str
    """The unique ID of the state template."""


class DeleteStateTemplateRequestDict(TypedDict):
    identifier: str
