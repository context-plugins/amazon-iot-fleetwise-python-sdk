from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_based_signal_fetch_config import ConditionBasedSignalFetchConfig, ConditionBasedSignalFetchConfigDict
from .time_based_signal_fetch_config import TimeBasedSignalFetchConfig, TimeBasedSignalFetchConfigDict


class SignalFetchConfig(SdkBaseModel):
    """Exactly one member is set."""

    time_based: Optional[TimeBasedSignalFetchConfig] = Field(default=UNSET, alias="timeBased")
    condition_based: Optional[ConditionBasedSignalFetchConfig] = Field(default=UNSET, alias="conditionBased")


class SignalFetchConfigDict(TypedDict):
    time_based: NotRequired[TimeBasedSignalFetchConfigDict]
    condition_based: NotRequired[ConditionBasedSignalFetchConfigDict]
