from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.encryption_status import EncryptionStatusOrStr
from .enums.encryption_type import EncryptionTypeOrStr


class GetEncryptionConfigurationResponse(SdkBaseModel):
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ID of the KMS key that is used for encryption."""

    encryption_status: EncryptionStatusOrStr = Field(alias="encryptionStatus")
    """The encryption status."""

    encryption_type: EncryptionTypeOrStr = Field(alias="encryptionType")
    """The type of encryption. Set to KMS_BASED_ENCRYPTION to use a KMS key that you own and manage. Set to
    FLEETWISE_DEFAULT_ENCRYPTION to use an Amazon Web Services managed key that is owned by the Amazon Web Services IoT
    FleetWise service account."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message that describes why encryption settings couldn't be configured, if applicable."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time when encryption was configured in seconds since epoch (January 1, 1970 at midnight UTC time)."""

    last_modification_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModificationTime")
    """The time when encryption was last updated in seconds since epoch (January 1, 1970 at midnight UTC time)."""


class GetEncryptionConfigurationResponseDict(TypedDict):
    kms_key_id: NotRequired[str]
    encryption_status: EncryptionStatusOrStr
    encryption_type: EncryptionTypeOrStr
    error_message: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modification_time: NotRequired[RFC3339DateTime]
