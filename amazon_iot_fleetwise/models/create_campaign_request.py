from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .collection_scheme import CollectionScheme, CollectionSchemeDict
from .data_destination_config import DataDestinationConfig, DataDestinationConfigDict
from .data_partition import DataPartition, DataPartitionDict
from .enums.compression import CompressionOrStr
from .enums.diagnostics_mode import DiagnosticsModeOrStr
from .enums.spooling_mode import SpoolingModeOrStr
from .signal_fetch_information import SignalFetchInformation, SignalFetchInformationDict
from .signal_information import SignalInformation, SignalInformationDict
from .tag_model import TagModel, TagModelDict


class CreateCampaignRequest(SdkBaseModel):
    name: str
    """The name of the campaign to create."""

    description: Optional[str] = UNSET
    """An optional description of the campaign to help identify its purpose."""

    signal_catalog_arn: str = Field(alias="signalCatalogArn")
    """The Amazon Resource Name (ARN) of the signal catalog to associate with the campaign."""

    target_arn: str = Field(alias="targetArn")
    """The ARN of the vehicle or fleet to deploy a campaign to."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time, in milliseconds, to deliver a campaign after it was approved. If it's not specified, 0 is used.
    Default: 0"""

    expiry_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiryTime")
    """The time the campaign expires, in seconds since epoch (January 1, 1970 at midnight UTC time). Vehicle data isn't
    collected after the campaign expires. Default: 253402214400 (December 31, 9999, 00:00:00 UTC)"""

    post_trigger_collection_duration: Optional[int] = Field(default=UNSET, alias="postTriggerCollectionDuration")
    """How long (in milliseconds) to collect raw data after a triggering event initiates the collection. If it's not
    specified, 0 is used. Default: 0"""

    diagnostics_mode: Optional[DiagnosticsModeOrStr] = Field(default=UNSET, alias="diagnosticsMode")
    """Option for a vehicle to send diagnostic trouble codes to Amazon Web Services IoT FleetWise. If you want to send
    diagnostic trouble codes, use SEND_ACTIVE_DTCS. If it's not specified, OFF is used. Default: OFF"""

    spooling_mode: Optional[SpoolingModeOrStr] = Field(default=UNSET, alias="spoolingMode")
    """Determines whether to store collected data after a vehicle lost a connection with the cloud. After a connection
    is re-established, the data is automatically forwarded to Amazon Web Services IoT FleetWise. If you want to store
    collected data when a vehicle loses connection with the cloud, use TO_DISK. If it's not specified, OFF is used.
    Default: OFF"""

    compression: Optional[CompressionOrStr] = UNSET
    """Determines whether to compress signals before transmitting data to Amazon Web Services IoT FleetWise. If you
    don't want to compress the signals, use OFF. If it's not specified, SNAPPY is used. Default: SNAPPY"""

    priority: Optional[int] = UNSET
    """A number indicating the priority of one campaign over another campaign for a certain vehicle or fleet. A campaign
    with the lowest value is deployed to vehicles before any other campaigns. If it's not specified, 0 is used. Default:
    0"""

    signals_to_collect: Optional[list[SignalInformation]] = Field(default=UNSET, alias="signalsToCollect")
    """A list of information about signals to collect. If you upload a signal as a condition in a data partition for a
    campaign, then those same signals must be included in signalsToCollect."""

    collection_scheme: CollectionScheme = Field(alias="collectionScheme")
    """Exactly one member is set."""

    data_extra_dimensions: Optional[list[str]] = Field(default=UNSET, alias="dataExtraDimensions")
    """A list of vehicle attributes to associate with a campaign. Enrich the data with specified vehicle attributes. For
    example, add make and model to the campaign, and Amazon Web Services IoT FleetWise will associate the data with
    those attributes as dimensions in Amazon Timestream. You can then query the data against make and model. Default: An
    empty array"""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the campaign."""

    data_destination_configs: Optional[list[DataDestinationConfig]] = Field(
        default=UNSET, alias="dataDestinationConfigs"
    )
    """The destination where the campaign sends data. You can send data to an MQTT topic, or store it in Amazon S3 or
    Amazon Timestream. MQTT is the publish/subscribe messaging protocol used by Amazon Web Services IoT to communicate
    with your devices. Amazon S3 optimizes the cost of data storage and provides additional mechanisms to use vehicle
    data, such as data lakes, centralized data storage, data processing pipelines, and analytics. Amazon Web Services
    IoT FleetWise supports at-least-once file delivery to S3. Your vehicle data is stored on multiple Amazon Web
    Services IoT FleetWise servers for re"""

    data_partitions: Optional[list[DataPartition]] = Field(default=UNSET, alias="dataPartitions")
    """The data partitions associated with the signals collected from the vehicle."""

    signals_to_fetch: Optional[list[SignalFetchInformation]] = Field(default=UNSET, alias="signalsToFetch")
    """A list of information about signals to fetch."""


class CreateCampaignRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    signal_catalog_arn: str
    target_arn: str
    start_time: NotRequired[RFC3339DateTime]
    expiry_time: NotRequired[RFC3339DateTime]
    post_trigger_collection_duration: NotRequired[int]
    diagnostics_mode: NotRequired[DiagnosticsModeOrStr]
    spooling_mode: NotRequired[SpoolingModeOrStr]
    compression: NotRequired[CompressionOrStr]
    priority: NotRequired[int]
    signals_to_collect: NotRequired[list[SignalInformationDict]]
    collection_scheme: CollectionSchemeDict
    data_extra_dimensions: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    data_destination_configs: NotRequired[list[DataDestinationConfigDict]]
    data_partitions: NotRequired[list[DataPartitionDict]]
    signals_to_fetch: NotRequired[list[SignalFetchInformationDict]]
