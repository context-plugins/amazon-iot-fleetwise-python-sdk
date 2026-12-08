from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataPartitionUploadOptions(SdkBaseModel):
    expression: str
    """The logical expression used to recognize what data to collect. For example,
    $variable.``Vehicle.OutsideAirTemperature`` &gt;= 105.0."""

    condition_language_version: Optional[int] = Field(default=UNSET, alias="conditionLanguageVersion")
    """The version of the condition language. Defaults to the most recent condition language version."""


class DataPartitionUploadOptionsDict(TypedDict):
    expression: str
    condition_language_version: NotRequired[int]
