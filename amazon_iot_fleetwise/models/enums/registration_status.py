from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegistrationStatus(str, Enum):
    """The status of registering your Amazon Timestream resources. The status can be one of REGISTRATION_SUCCESS,
    REGISTRATION_PENDING, REGISTRATION_FAILURE."""

    REGISTRATION_PENDING = "REGISTRATION_PENDING"
    REGISTRATION_SUCCESS = "REGISTRATION_SUCCESS"
    REGISTRATION_FAILURE = "REGISTRATION_FAILURE"

    __str__ = str.__str__


RegistrationStatusOrStr: TypeAlias = Annotated[RegistrationStatus | str, open_enum_validator(RegistrationStatus)]
