from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.trigger_mode_condition_based_signal_fetch_config import TriggerModeConditionBasedSignalFetchConfigOrStr


class ConditionBasedSignalFetchConfig(SdkBaseModel):
    condition_expression: str = Field(alias="conditionExpression")
    """The condition that must be satisfied to trigger a signal fetch."""

    trigger_mode: TriggerModeConditionBasedSignalFetchConfigOrStr = Field(alias="triggerMode")
    """Indicates the mode in which the signal fetch is triggered."""


class ConditionBasedSignalFetchConfigDict(TypedDict):
    condition_expression: str
    trigger_mode: TriggerModeConditionBasedSignalFetchConfigOrStr
