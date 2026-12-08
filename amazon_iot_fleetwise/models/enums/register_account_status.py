from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegisterAccountStatus(str, Enum):
    """The status of registering your Amazon Web Services account, IAM role, and Timestream resources."""

    REGISTRATION_PENDING = "REGISTRATION_PENDING"
    REGISTRATION_SUCCESS = "REGISTRATION_SUCCESS"
    REGISTRATION_FAILURE = "REGISTRATION_FAILURE"

    __str__ = str.__str__


RegisterAccountStatusOrStr: TypeAlias = Annotated[
    RegisterAccountStatus | str, open_enum_validator(RegisterAccountStatus)
]
