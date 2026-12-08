from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionTypePutEncryptionConfigurationResponse(str, Enum):
    """The type of encryption. Set to KMS_BASED_ENCRYPTION to use an KMS key that you own and manage. Set to
    FLEETWISE_DEFAULT_ENCRYPTION to use an Amazon Web Services managed key that is owned by the Amazon Web Services IoT
    FleetWise service account."""

    KMS_BASED_ENCRYPTION = "KMS_BASED_ENCRYPTION"
    FLEETWISE_DEFAULT_ENCRYPTION = "FLEETWISE_DEFAULT_ENCRYPTION"

    __str__ = str.__str__


EncryptionTypePutEncryptionConfigurationResponseOrStr: TypeAlias = Annotated[
    EncryptionTypePutEncryptionConfigurationResponse | str,
    open_enum_validator(EncryptionTypePutEncryptionConfigurationResponse),
]
