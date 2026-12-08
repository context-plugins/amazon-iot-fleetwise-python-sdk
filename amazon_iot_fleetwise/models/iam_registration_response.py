from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.registration_status_iam_registration_response import RegistrationStatusIamRegistrationResponseOrStr


class IamRegistrationResponse(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role to register."""

    registration_status: RegistrationStatusIamRegistrationResponseOrStr = Field(alias="registrationStatus")
    """The status of registering your IAM resource. The status can be one of REGISTRATION_SUCCESS, REGISTRATION_PENDING,
    REGISTRATION_FAILURE."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A message associated with a registration error."""


class IamRegistrationResponseDict(TypedDict):
    role_arn: str
    registration_status: RegistrationStatusIamRegistrationResponseOrStr
    error_message: NotRequired[str]
