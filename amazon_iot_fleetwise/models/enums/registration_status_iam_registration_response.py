from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegistrationStatusIamRegistrationResponse(str, Enum):
    """The status of registering your IAM resource. The status can be one of REGISTRATION_SUCCESS, REGISTRATION_PENDING,
    REGISTRATION_FAILURE."""

    REGISTRATION_PENDING = "REGISTRATION_PENDING"
    REGISTRATION_SUCCESS = "REGISTRATION_SUCCESS"
    REGISTRATION_FAILURE = "REGISTRATION_FAILURE"

    __str__ = str.__str__


RegistrationStatusIamRegistrationResponseOrStr: TypeAlias = Annotated[
    RegistrationStatusIamRegistrationResponse | str, open_enum_validator(RegistrationStatusIamRegistrationResponse)
]
