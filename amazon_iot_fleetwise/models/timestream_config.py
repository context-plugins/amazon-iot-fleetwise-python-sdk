from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimestreamConfig(SdkBaseModel):
    timestream_table_arn: str = Field(alias="timestreamTableArn")
    """The Amazon Resource Name (ARN) of the Amazon Timestream table."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the task execution role that grants Amazon Web Services IoT FleetWise
    permission to deliver data to the Amazon Timestream table."""


class TimestreamConfigDict(TypedDict):
    timestream_table_arn: str
    execution_role_arn: str
