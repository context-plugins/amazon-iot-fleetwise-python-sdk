from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimeBasedSignalFetchConfig(SdkBaseModel):
    execution_frequency_ms: int = Field(alias="executionFrequencyMs")
    """The frequency with which the signal fetch will be executed."""


class TimeBasedSignalFetchConfigDict(TypedDict):
    execution_frequency_ms: int
