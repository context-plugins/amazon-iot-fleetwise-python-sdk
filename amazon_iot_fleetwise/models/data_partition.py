from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_partition_storage_options import DataPartitionStorageOptions, DataPartitionStorageOptionsDict
from .data_partition_upload_options import DataPartitionUploadOptions, DataPartitionUploadOptionsDict


class DataPartition(SdkBaseModel):
    id: str
    """The ID of the data partition. The data partition ID must be unique within a campaign. You can establish a data
    partition as the default partition for a campaign by using default as the ID."""

    storage_options: DataPartitionStorageOptions = Field(alias="storageOptions")
    upload_options: Optional[DataPartitionUploadOptions] = Field(default=UNSET, alias="uploadOptions")


class DataPartitionDict(TypedDict):
    id: str
    storage_options: DataPartitionStorageOptionsDict
    upload_options: NotRequired[DataPartitionUploadOptionsDict]
