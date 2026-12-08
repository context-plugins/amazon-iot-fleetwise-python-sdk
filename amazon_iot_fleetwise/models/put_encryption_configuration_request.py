from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_type_put_encryption_configuration_request import (
    EncryptionTypePutEncryptionConfigurationRequestOrStr,
)


class PutEncryptionConfigurationRequest(SdkBaseModel):
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ID of the KMS key that is used for encryption."""

    encryption_type: EncryptionTypePutEncryptionConfigurationRequestOrStr = Field(alias="encryptionType")
    """The type of encryption. Choose KMS_BASED_ENCRYPTION to use a KMS key or FLEETWISE_DEFAULT_ENCRYPTION to use an
    Amazon Web Services managed key."""


class PutEncryptionConfigurationRequestDict(TypedDict):
    kms_key_id: NotRequired[str]
    encryption_type: EncryptionTypePutEncryptionConfigurationRequestOrStr
