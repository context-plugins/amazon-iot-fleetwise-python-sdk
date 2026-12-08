from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.unit_storage_maximum_size import UnitStorageMaximumSizeOrStr


class StorageMaximumSize(SdkBaseModel):
    unit: UnitStorageMaximumSizeOrStr
    """The data type of the data to store."""

    value: int
    """The maximum amount of time to store data."""


class StorageMaximumSizeDict(TypedDict):
    unit: UnitStorageMaximumSizeOrStr
    value: int
