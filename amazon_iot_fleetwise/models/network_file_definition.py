from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .can_dbc_definition import CanDbcDefinition, CanDbcDefinitionDict


class NetworkFileDefinition(SdkBaseModel):
    """Exactly one member is set."""

    can_dbc: Optional[CanDbcDefinition] = Field(default=UNSET, alias="canDbc")


class NetworkFileDefinitionDict(TypedDict):
    can_dbc: NotRequired[CanDbcDefinitionDict]
