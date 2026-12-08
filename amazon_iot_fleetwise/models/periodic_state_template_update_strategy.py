from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .time_period import TimePeriod, TimePeriodDict


class PeriodicStateTemplateUpdateStrategy(SdkBaseModel):
    state_template_update_rate: TimePeriod = Field(alias="stateTemplateUpdateRate")


class PeriodicStateTemplateUpdateStrategyDict(TypedDict):
    state_template_update_rate: TimePeriodDict
