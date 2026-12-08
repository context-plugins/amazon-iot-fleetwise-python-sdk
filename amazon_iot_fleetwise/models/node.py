from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .actuator import Actuator, ActuatorDict
from .attribute import Attribute, AttributeDict
from .branch import Branch, BranchDict
from .custom_property import CustomProperty, CustomPropertyDict
from .custom_struct import CustomStruct, CustomStructDict
from .sensor import Sensor, SensorDict


class Node(SdkBaseModel):
    """Exactly one member is set."""

    branch: Optional[Branch] = UNSET
    sensor: Optional[Sensor] = UNSET
    actuator: Optional[Actuator] = UNSET
    attribute: Optional[Attribute] = UNSET
    struct: Optional[CustomStruct] = UNSET
    property: Optional[CustomProperty] = UNSET


class NodeDict(TypedDict):
    branch: NotRequired[BranchDict]
    sensor: NotRequired[SensorDict]
    actuator: NotRequired[ActuatorDict]
    attribute: NotRequired[AttributeDict]
    struct: NotRequired[CustomStructDict]
    property: NotRequired[CustomPropertyDict]
