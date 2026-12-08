from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .storage_maximum_size import StorageMaximumSize, StorageMaximumSizeDict
from .storage_minimum_time_to_live import StorageMinimumTimeToLive, StorageMinimumTimeToLiveDict


class DataPartitionStorageOptions(SdkBaseModel):
    maximum_size: StorageMaximumSize = Field(alias="maximumSize")
    storage_location: str = Field(alias="storageLocation")
    """The folder name for the data partition under the campaign storage folder."""

    minimum_time_to_live: StorageMinimumTimeToLive = Field(alias="minimumTimeToLive")


class DataPartitionStorageOptionsDict(TypedDict):
    maximum_size: StorageMaximumSizeDict
    storage_location: str
    minimum_time_to_live: StorageMinimumTimeToLiveDict
