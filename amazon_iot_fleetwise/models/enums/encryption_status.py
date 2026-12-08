from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionStatus(str, Enum):
    """The encryption status."""

    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"

    __str__ = str.__str__


EncryptionStatusOrStr: TypeAlias = Annotated[EncryptionStatus | str, open_enum_validator(EncryptionStatus)]
