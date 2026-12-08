from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .state_template_update_strategy import StateTemplateUpdateStrategy, StateTemplateUpdateStrategyDict


class StateTemplateAssociation(SdkBaseModel):
    identifier: str
    """The unique ID of the state template."""

    state_template_update_strategy: StateTemplateUpdateStrategy = Field(alias="stateTemplateUpdateStrategy")
    """Exactly one member is set."""


class StateTemplateAssociationDict(TypedDict):
    identifier: str
    state_template_update_strategy: StateTemplateUpdateStrategyDict
