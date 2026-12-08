from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trigger_mode import TriggerModeOrStr


class ConditionBasedCollectionScheme(SdkBaseModel):
    expression: str
    """The logical expression used to recognize what data to collect. For example,
    $variable.``Vehicle.OutsideAirTemperature`` &gt;= 105.0."""

    minimum_trigger_interval_ms: Optional[int] = Field(default=UNSET, alias="minimumTriggerIntervalMs")
    """The minimum duration of time between two triggering events to collect data, in milliseconds. If a signal changes
    often, you might want to collect data at a slower rate."""

    trigger_mode: Optional[TriggerModeOrStr] = Field(default=UNSET, alias="triggerMode")
    """Whether to collect data for all triggering events (ALWAYS). Specify (RISING_EDGE), or specify only when the
    condition first evaluates to false. For example, triggering on "AirbagDeployed"; Users aren't interested on
    triggering when the airbag is already exploded; they only care about the change from not deployed =&gt; deployed."""

    condition_language_version: Optional[int] = Field(default=UNSET, alias="conditionLanguageVersion")
    """Specifies the version of the conditional expression language."""


class ConditionBasedCollectionSchemeDict(TypedDict):
    expression: str
    minimum_trigger_interval_ms: NotRequired[int]
    trigger_mode: NotRequired[TriggerModeOrStr]
    condition_language_version: NotRequired[int]
