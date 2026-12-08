from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteModelManifestResponse(SdkBaseModel):
    name: str
    """The name of the deleted model manifest."""

    arn: str
    """The Amazon Resource Name (ARN) of the deleted model manifest."""


class DeleteModelManifestResponseDict(TypedDict):
    name: str
    arn: str
