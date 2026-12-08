from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CanDbcDefinition(SdkBaseModel):
    network_interface: str = Field(alias="networkInterface")
    """Contains information about a network interface."""

    can_dbc_files: list[str] = Field(alias="canDbcFiles")
    """A list of DBC files. You can upload only one DBC file for each network interface and specify up to five
    (inclusive) files in the list. The DBC file can be a maximum size of 200 MB."""

    signals_map: Optional[dict[str, str]] = Field(default=UNSET, alias="signalsMap")
    """Pairs every signal specified in your vehicle model with a signal decoder."""


class CanDbcDefinitionDict(TypedDict):
    network_interface: str
    can_dbc_files: list[str]
    signals_map: NotRequired[dict[str, str]]
