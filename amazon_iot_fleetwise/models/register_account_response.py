from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.register_account_status import RegisterAccountStatusOrStr
from .iam_resources import IamResources, IamResourcesDict
from .timestream_resources import TimestreamResources, TimestreamResourcesDict


class RegisterAccountResponse(SdkBaseModel):
    register_account_status: RegisterAccountStatusOrStr = Field(alias="registerAccountStatus")
    """The status of registering your Amazon Web Services account, IAM role, and Timestream resources."""

    timestream_resources: Optional[TimestreamResources] = Field(default=UNSET, alias="timestreamResources")
    iam_resources: IamResources = Field(alias="iamResources")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the account was registered, in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: RFC3339DateTime = Field(alias="lastModificationTime")
    """The time this registration was last updated, in seconds since epoch (January 1, 1970 at midnight UTC time)."""


class RegisterAccountResponseDict(TypedDict):
    register_account_status: RegisterAccountStatusOrStr
    timestream_resources: NotRequired[TimestreamResourcesDict]
    iam_resources: IamResourcesDict
    creation_time: RFC3339DateTime
    last_modification_time: RFC3339DateTime
