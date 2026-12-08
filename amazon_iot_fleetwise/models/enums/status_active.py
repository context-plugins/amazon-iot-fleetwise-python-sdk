from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActive(str, Enum):
    """The state of the decoder manifest. If the status is ACTIVE, the decoder manifest can't be edited. If the status
    is marked DRAFT, you can edit the decoder manifest."""

    ACTIVE = "ACTIVE"
    DRAFT = "DRAFT"
    INVALID = "INVALID"
    VALIDATING = "VALIDATING"

    __str__ = str.__str__


StatusActiveOrStr: TypeAlias = Annotated[StatusActive | str, open_enum_validator(StatusActive)]
