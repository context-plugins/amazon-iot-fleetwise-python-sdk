from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_status import EncryptionStatusOrStr
from .enums.encryption_type_put_encryption_configuration_response import (
    EncryptionTypePutEncryptionConfigurationResponseOrStr,
)


class PutEncryptionConfigurationResponse(SdkBaseModel):
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ID of the KMS key that is used for encryption."""

    encryption_status: EncryptionStatusOrStr = Field(alias="encryptionStatus")
    """The encryption status."""

    encryption_type: EncryptionTypePutEncryptionConfigurationResponseOrStr = Field(alias="encryptionType")
    """The type of encryption. Set to KMS_BASED_ENCRYPTION to use an KMS key that you own and manage. Set to
    FLEETWISE_DEFAULT_ENCRYPTION to use an Amazon Web Services managed key that is owned by the Amazon Web Services IoT
    FleetWise service account."""


class PutEncryptionConfigurationResponseDict(TypedDict):
    kms_key_id: NotRequired[str]
    encryption_status: EncryptionStatusOrStr
    encryption_type: EncryptionTypePutEncryptionConfigurationResponseOrStr
