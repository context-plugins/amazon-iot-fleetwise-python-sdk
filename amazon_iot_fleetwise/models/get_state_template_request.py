from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetStateTemplateRequest(SdkBaseModel):
    identifier: str
    """The unique ID of the state template."""


class GetStateTemplateRequestDict(TypedDict):
    identifier: str
