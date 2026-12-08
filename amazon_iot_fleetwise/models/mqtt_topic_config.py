from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MqttTopicConfig(SdkBaseModel):
    mqtt_topic_arn: str = Field(alias="mqttTopicArn")
    """The ARN of the MQTT topic."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The ARN of the role that grants Amazon Web Services IoT FleetWise permission to access and act on messages sent
    to the MQTT topic."""


class MqttTopicConfigDict(TypedDict):
    mqtt_topic_arn: str
    execution_role_arn: str
