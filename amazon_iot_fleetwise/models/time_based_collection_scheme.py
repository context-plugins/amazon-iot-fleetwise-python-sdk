from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimeBasedCollectionScheme(SdkBaseModel):
    period_ms: int = Field(alias="periodMs")
    """The time period (in milliseconds) to decide how often to collect data. For example, if the time period is 60000,
    the Edge Agent software collects data once every minute."""


class TimeBasedCollectionSchemeDict(TypedDict):
    period_ms: int
