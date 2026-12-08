from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.registration_status import RegistrationStatusOrStr


class TimestreamRegistrationResponse(SdkBaseModel):
    timestream_database_name: str = Field(alias="timestreamDatabaseName")
    """The name of the Timestream database."""

    timestream_table_name: str = Field(alias="timestreamTableName")
    """The name of the Timestream database table."""

    timestream_database_arn: Optional[str] = Field(default=UNSET, alias="timestreamDatabaseArn")
    """The Amazon Resource Name (ARN) of the Timestream database."""

    timestream_table_arn: Optional[str] = Field(default=UNSET, alias="timestreamTableArn")
    """The ARN of the Timestream database table."""

    registration_status: RegistrationStatusOrStr = Field(alias="registrationStatus")
    """The status of registering your Amazon Timestream resources. The status can be one of REGISTRATION_SUCCESS,
    REGISTRATION_PENDING, REGISTRATION_FAILURE."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A message associated with a registration error."""


class TimestreamRegistrationResponseDict(TypedDict):
    timestream_database_name: str
    timestream_table_name: str
    timestream_database_arn: NotRequired[str]
    timestream_table_arn: NotRequired[str]
    registration_status: RegistrationStatusOrStr
    error_message: NotRequired[str]
