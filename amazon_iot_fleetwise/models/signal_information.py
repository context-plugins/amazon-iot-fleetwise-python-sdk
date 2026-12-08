from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SignalInformation(SdkBaseModel):
    name: str
    """The name of the signal."""

    max_sample_count: Optional[int] = Field(default=UNSET, alias="maxSampleCount")
    """The maximum number of samples to collect."""

    minimum_sampling_interval_ms: Optional[int] = Field(default=UNSET, alias="minimumSamplingIntervalMs")
    """The minimum duration of time (in milliseconds) between two triggering events to collect data. If a signal changes
    often, you might want to collect data at a slower rate."""

    data_partition_id: Optional[str] = Field(default=UNSET, alias="dataPartitionId")
    """The ID of the data partition this signal is associated with. The ID must match one of the IDs provided in
    dataPartitions. This is accomplished either by specifying a particular data partition ID or by using default for an
    established default partition. You can establish a default partition in the DataPartition data type. If you upload a
    signal as a condition for a campaign's data partition, the same signal must be included in signalsToCollect. Access
    to certain Amazon Web Services IoT FleetWise features is currently gated. For more information, see Amazon Web
    Services Region and feature availa"""


class SignalInformationDict(TypedDict):
    name: str
    max_sample_count: NotRequired[int]
    minimum_sampling_interval_ms: NotRequired[int]
    data_partition_id: NotRequired[str]
