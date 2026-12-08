from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.unit import UnitOrStr


class TimePeriod(SdkBaseModel):
    unit: UnitOrStr
    """A unit of time."""

    value: int
    """A number of time units."""


class TimePeriodDict(TypedDict):
    unit: UnitOrStr
    value: int
