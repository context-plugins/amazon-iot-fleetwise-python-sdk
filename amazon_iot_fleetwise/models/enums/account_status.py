from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountStatus(str, Enum):
    """The status of registering your account and resources. The status can be one of: REGISTRATION_SUCCESS - The Amazon
    Web Services resource is successfully registered. REGISTRATION_PENDING - Amazon Web Services IoT FleetWise is
    processing the registration request. This process takes approximately five minutes to complete. REGISTRATION_FAILURE
    - Amazon Web Services IoT FleetWise can't register the AWS resource. Try again later."""

    REGISTRATION_PENDING = "REGISTRATION_PENDING"
    REGISTRATION_SUCCESS = "REGISTRATION_SUCCESS"
    REGISTRATION_FAILURE = "REGISTRATION_FAILURE"

    __str__ = str.__str__


AccountStatusOrStr: TypeAlias = Annotated[AccountStatus | str, open_enum_validator(AccountStatus)]
