from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IamResources(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM resource that allows Amazon Web Services IoT FleetWise to send data to
    Amazon Timestream. For example, arn:aws:iam::123456789012:role/SERVICE-ROLE-ARN."""


class IamResourcesDict(TypedDict):
    role_arn: str
