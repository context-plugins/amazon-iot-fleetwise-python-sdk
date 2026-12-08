from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.unit_storage_minimum_time_to_live import UnitStorageMinimumTimeToLiveOrStr


class StorageMinimumTimeToLive(SdkBaseModel):
    unit: UnitStorageMinimumTimeToLiveOrStr
    """The time increment type."""

    value: int
    """The minimum amount of time to store the data."""


class StorageMinimumTimeToLiveDict(TypedDict):
    unit: UnitStorageMinimumTimeToLiveOrStr
    value: int
