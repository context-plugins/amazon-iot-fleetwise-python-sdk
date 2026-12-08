from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mqtt_topic_config import MqttTopicConfig, MqttTopicConfigDict
from .s3_config import S3Config, S3ConfigDict
from .timestream_config import TimestreamConfig, TimestreamConfigDict


class DataDestinationConfig(SdkBaseModel):
    """Exactly one member is set."""

    s3_config: Optional[S3Config] = Field(default=UNSET, alias="s3Config")
    timestream_config: Optional[TimestreamConfig] = Field(default=UNSET, alias="timestreamConfig")
    mqtt_topic_config: Optional[MqttTopicConfig] = Field(default=UNSET, alias="mqttTopicConfig")


class DataDestinationConfigDict(TypedDict):
    s3_config: NotRequired[S3ConfigDict]
    timestream_config: NotRequired[TimestreamConfigDict]
    mqtt_topic_config: NotRequired[MqttTopicConfigDict]
