from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.account_status import AccountStatusOrStr
from .iam_registration_response import IamRegistrationResponse, IamRegistrationResponseDict
from .timestream_registration_response import TimestreamRegistrationResponse, TimestreamRegistrationResponseDict


class GetRegisterAccountStatusResponse(SdkBaseModel):
    customer_account_id: str = Field(alias="customerAccountId")
    """The unique ID of the Amazon Web Services account, provided at account creation."""

    account_status: AccountStatusOrStr = Field(alias="accountStatus")
    """The status of registering your account and resources. The status can be one of: REGISTRATION_SUCCESS - The Amazon
    Web Services resource is successfully registered. REGISTRATION_PENDING - Amazon Web Services IoT FleetWise is
    processing the registration request. This process takes approximately five minutes to complete. REGISTRATION_FAILURE
    - Amazon Web Services IoT FleetWise can't register the AWS resource. Try again later."""

    timestream_registration_response: Optional[TimestreamRegistrationResponse] = Field(
        default=UNSET, alias="timestreamRegistrationResponse"
    )
    iam_registration_response: IamRegistrationResponse = Field(alias="iamRegistrationResponse")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time the account was registered, in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: RFC3339DateTime = Field(alias="lastModificationTime")
    """The time this registration was last updated, in seconds since epoch (January 1, 1970 at midnight UTC time)."""


class GetRegisterAccountStatusResponseDict(TypedDict):
    customer_account_id: str
    account_status: AccountStatusOrStr
    timestream_registration_response: NotRequired[TimestreamRegistrationResponseDict]
    iam_registration_response: IamRegistrationResponseDict
    creation_time: RFC3339DateTime
    last_modification_time: RFC3339DateTime
