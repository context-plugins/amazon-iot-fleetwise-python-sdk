from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetModelManifestResponse(str, Enum):
    """The state of the vehicle model. If the status is ACTIVE, the vehicle model can't be edited. You can edit the
    vehicle model if the status is marked DRAFT."""

    ACTIVE = "ACTIVE"
    DRAFT = "DRAFT"
    INVALID = "INVALID"
    VALIDATING = "VALIDATING"

    __str__ = str.__str__


StatusGetModelManifestResponseOrStr: TypeAlias = Annotated[
    StatusGetModelManifestResponse | str, open_enum_validator(StatusGetModelManifestResponse)
]
