from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NodeCounts(SdkBaseModel):
    total_nodes: Optional[int] = Field(default=UNSET, alias="totalNodes")
    """The total number of nodes in a vehicle network."""

    total_branches: Optional[int] = Field(default=UNSET, alias="totalBranches")
    """The total number of nodes in a vehicle network that represent branches."""

    total_sensors: Optional[int] = Field(default=UNSET, alias="totalSensors")
    """The total number of nodes in a vehicle network that represent sensors."""

    total_attributes: Optional[int] = Field(default=UNSET, alias="totalAttributes")
    """The total number of nodes in a vehicle network that represent attributes."""

    total_actuators: Optional[int] = Field(default=UNSET, alias="totalActuators")
    """The total number of nodes in a vehicle network that represent actuators."""

    total_structs: Optional[int] = Field(default=UNSET, alias="totalStructs")
    """The total structure for the node."""

    total_properties: Optional[int] = Field(default=UNSET, alias="totalProperties")
    """The total properties for the node."""


class NodeCountsDict(TypedDict):
    total_nodes: NotRequired[int]
    total_branches: NotRequired[int]
    total_sensors: NotRequired[int]
    total_attributes: NotRequired[int]
    total_actuators: NotRequired[int]
    total_structs: NotRequired[int]
    total_properties: NotRequired[int]
