from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionTypePutEncryptionConfigurationRequest(str, Enum):
    """The type of encryption. Choose KMS_BASED_ENCRYPTION to use a KMS key or FLEETWISE_DEFAULT_ENCRYPTION to use an
    Amazon Web Services managed key."""

    KMS_BASED_ENCRYPTION = "KMS_BASED_ENCRYPTION"
    FLEETWISE_DEFAULT_ENCRYPTION = "FLEETWISE_DEFAULT_ENCRYPTION"

    __str__ = str.__str__


EncryptionTypePutEncryptionConfigurationRequestOrStr: TypeAlias = Annotated[
    EncryptionTypePutEncryptionConfigurationRequest | str,
    open_enum_validator(EncryptionTypePutEncryptionConfigurationRequest),
]
