from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .collection_scheme import CollectionScheme, CollectionSchemeDict
from .data_destination_config import DataDestinationConfig, DataDestinationConfigDict
from .data_partition import DataPartition, DataPartitionDict
from .enums.compression_get_campaign_response import CompressionGetCampaignResponseOrStr
from .enums.diagnostics_mode_get_campaign_response import DiagnosticsModeGetCampaignResponseOrStr
from .enums.spooling_mode_get_campaign_response import SpoolingModeGetCampaignResponseOrStr
from .enums.status_get_campaign_response import StatusGetCampaignResponseOrStr
from .signal_fetch_information import SignalFetchInformation, SignalFetchInformationDict
from .signal_information import SignalInformation, SignalInformationDict


class GetCampaignResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the campaign."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the campaign."""

    description: Optional[str] = UNSET
    """The description of the campaign."""

    signal_catalog_arn: Optional[str] = Field(default=UNSET, alias="signalCatalogArn")
    """The ARN of a signal catalog."""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The ARN of the vehicle or the fleet targeted by the campaign."""

    status: Optional[StatusGetCampaignResponseOrStr] = UNSET
    """The state of the campaign. The status can be one of: CREATING, WAITING_FOR_APPROVAL, RUNNING, and SUSPENDED."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time, in milliseconds, to deliver a campaign after it was approved."""

    expiry_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiryTime")
    """The time the campaign expires, in seconds since epoch (January 1, 1970 at midnight UTC time). Vehicle data won't
    be collected after the campaign expires."""

    post_trigger_collection_duration: Optional[int] = Field(default=UNSET, alias="postTriggerCollectionDuration")
    """How long (in seconds) to collect raw data after a triggering event initiates the collection."""

    diagnostics_mode: Optional[DiagnosticsModeGetCampaignResponseOrStr] = Field(default=UNSET, alias="diagnosticsMode")
    """Option for a vehicle to send diagnostic trouble codes to Amazon Web Services IoT FleetWise."""

    spooling_mode: Optional[SpoolingModeGetCampaignResponseOrStr] = Field(default=UNSET, alias="spoolingMode")
    """Whether to store collected data after a vehicle lost a connection with the cloud. After a connection is
    re-established, the data is automatically forwarded to Amazon Web Services IoT FleetWise."""

    compression: Optional[CompressionGetCampaignResponseOrStr] = UNSET
    """Whether to compress signals before transmitting data to Amazon Web Services IoT FleetWise. If OFF is specified,
    the signals aren't compressed. If it's not specified, SNAPPY is used."""

    priority: Optional[int] = UNSET
    """A number indicating the priority of one campaign over another campaign for a certain vehicle or fleet. A campaign
    with the lowest value is deployed to vehicles before any other campaigns."""

    signals_to_collect: Optional[list[SignalInformation]] = Field(default=UNSET, alias="signalsToCollect")
    """Information about a list of signals to collect data on."""

    collection_scheme: Optional[CollectionScheme] = Field(default=UNSET, alias="collectionScheme")
    """Exactly one member is set."""

    data_extra_dimensions: Optional[list[str]] = Field(default=UNSET, alias="dataExtraDimensions")
    """A list of vehicle attributes associated with the campaign."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time the campaign was created in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModificationTime")
    """The last time the campaign was modified."""

    data_destination_configs: Optional[list[DataDestinationConfig]] = Field(
        default=UNSET, alias="dataDestinationConfigs"
    )
    """The destination where the campaign sends data. You can send data to an MQTT topic, or store it in Amazon S3 or
    Amazon Timestream. MQTT is the publish/subscribe messaging protocol used by Amazon Web Services IoT to communicate
    with your devices. Amazon S3 optimizes the cost of data storage and provides additional mechanisms to use vehicle
    data, such as data lakes, centralized data storage, data processing pipelines, and analytics. You can use Amazon
    Timestream to access and analyze time series data, and Timestream to query vehicle data so that you can identify
    trends and patterns."""

    data_partitions: Optional[list[DataPartition]] = Field(default=UNSET, alias="dataPartitions")
    """The data partitions associated with the signals collected from the vehicle."""

    signals_to_fetch: Optional[list[SignalFetchInformation]] = Field(default=UNSET, alias="signalsToFetch")
    """Information about a list of signals to fetch data from."""


class GetCampaignResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    signal_catalog_arn: NotRequired[str]
    target_arn: NotRequired[str]
    status: NotRequired[StatusGetCampaignResponseOrStr]
    start_time: NotRequired[RFC3339DateTime]
    expiry_time: NotRequired[RFC3339DateTime]
    post_trigger_collection_duration: NotRequired[int]
    diagnostics_mode: NotRequired[DiagnosticsModeGetCampaignResponseOrStr]
    spooling_mode: NotRequired[SpoolingModeGetCampaignResponseOrStr]
    compression: NotRequired[CompressionGetCampaignResponseOrStr]
    priority: NotRequired[int]
    signals_to_collect: NotRequired[list[SignalInformationDict]]
    collection_scheme: NotRequired[CollectionSchemeDict]
    data_extra_dimensions: NotRequired[list[str]]
    creation_time: NotRequired[RFC3339DateTime]
    last_modification_time: NotRequired[RFC3339DateTime]
    data_destination_configs: NotRequired[list[DataDestinationConfigDict]]
    data_partitions: NotRequired[list[DataPartitionDict]]
    signals_to_fetch: NotRequired[list[SignalFetchInformationDict]]
