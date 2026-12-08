from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .periodic_state_template_update_strategy import (
    PeriodicStateTemplateUpdateStrategy,
    PeriodicStateTemplateUpdateStrategyDict,
)


class StateTemplateUpdateStrategy(SdkBaseModel):
    """Exactly one member is set."""

    periodic: Optional[PeriodicStateTemplateUpdateStrategy] = UNSET
    on_change: Optional[dict[str, Any]] = Field(default=UNSET, alias="onChange")


class StateTemplateUpdateStrategyDict(TypedDict):
    periodic: NotRequired[PeriodicStateTemplateUpdateStrategyDict]
    on_change: NotRequired[dict[str, Any]]
